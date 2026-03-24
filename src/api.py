from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from src.database import Session, Attendance, Employee
import pandas as pd
import os
from datetime import datetime
import uuid
import shutil
import io

app = FastAPI(title="Hệ thống Chấm Công AI - YOLO26")

# Serve captured_faces folder với nested dates/people
if os.path.exists("captured_faces"):
    app.mount("/captured_faces", StaticFiles(directory="captured_faces"), name="captured_faces")

# Serve captured_faces_bbox folder
if os.path.exists("captured_faces_bbox"):
    app.mount("/captured_faces_bbox", StaticFiles(directory="captured_faces_bbox"), name="captured_faces_bbox")

@app.get("/")
def read_root():
    return {"message": "✅ API Hệ thống chấm công YOLO26 + DeepFace đang chạy!"}

@app.get("/attendance")
def get_attendance():
    session = Session()
    records = session.query(Attendance).all()
    session.close()
    
    data = []
    for r in records:
        name = r.employee_name
        if "\\" in name or "/" in name:
            name = os.path.basename(name).replace(".jpg", "").replace(".png", "")
        
        # Thời gian đẹp: giờ:phút:giây
        time_str = r.timestamp.strftime("%H:%M:%S") if r.timestamp else ""
        date_str = r.timestamp.strftime("%d/%m/%Y") if r.timestamp else ""
        
        face_image_url = None
        if r.face_image:
            face_image_url = f"http://127.0.0.1:8000/captured_faces/{r.face_image}"
        
        face_image_bbox_url = None
        if r.face_image_with_bbox:
            face_image_bbox_url = f"http://127.0.0.1:8000/captured_faces_bbox/{r.face_image_with_bbox}"
        
        data.append({
            "id": r.id,
            "employee_name": name,
            "date": date_str,
            "time": time_str,
            "timestamp": r.timestamp.isoformat() if r.timestamp else None,
            "confidence": round(float(r.confidence), 4),
            "face_image": face_image_url,
            "face_image_with_bbox": face_image_bbox_url,
            "yolo_confidence": round(float(r.yolo_confidence), 4) if r.yolo_confidence else None,
            "bbox_data": r.bbox_data,
            "recognition_confidence": round(float(r.recognition_confidence), 4) if r.recognition_confidence else None,
            "detection_model": r.detection_model,
            "recognition_model": r.recognition_model
        })
    return data

@app.get("/employees")
def get_employees():
    session = Session()
    emps = session.query(Employee).all()
    session.close()
    return [{"id": e.id, "name": e.name} for e in emps]

@app.get("/stats")
def get_stats():
    session = Session()
    records = session.query(Attendance).all()
    session.close()
    df = pd.DataFrame([{"name": r.employee_name, "conf": r.confidence} for r in records])
    return {
        "total_today": len(df),
        "unique_employees": df['name'].nunique() if not df.empty else 0,
        "avg_confidence": round(float(df['conf'].mean()), 4) if not df.empty else 0
    }

@app.get("/detection-analytics")
def get_detection_analytics():
    """API để lấy thông tin chi tiết về YOLO detection"""
    session = Session()
    records = session.query(Attendance).all()
    session.close()
    
    data = []
    for r in records:
        if r.yolo_confidence or r.recognition_confidence:
            face_bbox_url = None
            if r.face_image_with_bbox:
                face_bbox_url = f"http://127.0.0.1:8000/captured_faces_bbox/{r.face_image_with_bbox}"
            
            data.append({
                "id": r.id,
                "employee_name": r.employee_name,
                "timestamp": r.timestamp.isoformat() if r.timestamp else None,
                "yolo_confidence": round(float(r.yolo_confidence), 4) if r.yolo_confidence else 0,
                "recognition_confidence": round(float(r.recognition_confidence), 4) if r.recognition_confidence else 0,
                "bbox": r.bbox_data,  # Format: x1,y1,x2,y2
                "detection_model": r.detection_model,
                "recognition_model": r.recognition_model,
                "face_image": f"http://127.0.0.1:8000/captured_faces/{r.face_image}" if r.face_image else None,
                "face_image_with_bbox": face_bbox_url
            })
    
    return {
        "total_detections": len(data),
        "avg_yolo_confidence": round(sum(d['yolo_confidence'] for d in data) / len(data), 4) if data else 0,
        "avg_recognition_confidence": round(sum(d['recognition_confidence'] for d in data) / len(data), 4) if data else 0,
        "detections": data
    }

# ====================== QUẢN LÝ NHÂN VIÊN ENDPOINTS ======================

@app.post("/api/employees")
def create_employee(name: str, email: str = None, department: str = None, position: str = None, phone: str = None):
    """Thêm nhân viên mới"""
    session = Session()
    try:
        # Check if employee already exists
        existing = session.query(Employee).filter(Employee.name == name).first()
        if existing:
            session.close()
            raise HTTPException(status_code=400, detail=f"Nhân viên '{name}' đã tồn tại")
        
        # Create employee folder in known_faces
        known_faces_dir = os.path.join("known_faces", name)
        os.makedirs(known_faces_dir, exist_ok=True)
        
        # Add to database
        emp = Employee(
            name=name,
            email=email,
            department=department,
            position=position,
            phone=phone,
            status="active"
        )
        session.add(emp)
        session.commit()
        session.refresh(emp)
        result = {"id": emp.id, "name": emp.name, "message": "✅ Thêm nhân viên thành công"}
        session.close()
        return result
    except Exception as e:
        session.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/employees-list")
def get_employees_list():
    """Lấy danh sách tất cả nhân viên"""
    session = Session()
    emps = session.query(Employee).filter(Employee.status == "active").all()
    session.close()
    
    data = []
    for e in emps:
        # Count images in known_faces folder
        emp_folder = os.path.join("known_faces", e.name)
        image_count = 0
        if os.path.exists(emp_folder):
            image_count = len([f for f in os.listdir(emp_folder) if f.lower().endswith(('.jpg', '.png', '.jpeg'))])
        
        data.append({
            "id": e.id,
            "name": e.name,
            "email": e.email,
            "department": e.department,
            "position": e.position,
            "phone": e.phone,
            "image_count": image_count,
            "created_date": e.created_date.strftime("%d/%m/%Y") if e.created_date else None
        })
    
    return {"total": len(data), "employees": data}

@app.post("/api/employees/{employee_id}/upload-image")
async def upload_employee_image(employee_id: int, file: UploadFile = File(...)):
    """Upload ảnh training cho nhân viên"""
    session = Session()
    try:
        emp = session.query(Employee).filter(Employee.id == employee_id).first()
        if not emp:
            raise HTTPException(status_code=404, detail="Nhân viên không tồn tại")
        
        # Create employee folder
        emp_folder = os.path.join("known_faces", emp.name)
        os.makedirs(emp_folder, exist_ok=True)
        
        # Save file
        if not file.filename:
            raise HTTPException(status_code=400, detail="Tên file không hợp lệ")
        
        # Generate unique filename
        file_ext = os.path.splitext(file.filename)[1]
        unique_name = f"{emp.name}_{uuid.uuid4().hex[:8]}{file_ext}"
        file_path = os.path.join(emp_folder, unique_name)
        
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Update employee image count
        emp.profile_image_count = emp.profile_image_count + 1
        session.commit()
        
        session.close()
        return {
            "status": "✅ Upload thành công",
            "employee": emp.name,
            "filename": unique_name,
            "total_images": emp.profile_image_count
        }
    except Exception as e:
        session.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/employees/{employee_id}")
def delete_employee(employee_id: int):
    """Xóa nhân viên và tất cả ảnh của họ"""
    session = Session()
    try:
        emp = session.query(Employee).filter(Employee.id == employee_id).first()
        if not emp:
            raise HTTPException(status_code=404, detail="Nhân viên không tồn tại")
        
        emp_name = emp.name
        
        # Delete employee folder and images
        emp_folder = os.path.join("known_faces", emp_name)
        if os.path.exists(emp_folder):
            shutil.rmtree(emp_folder)
        
        # Mark as inactive in database (soft delete)
        emp.status = "inactive"
        session.commit()
        session.close()
        
        return {"status": "✅ Xóa nhân viên thành công", "employee": emp_name}
    except Exception as e:
        session.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/employees/import-csv")
async def import_employees_csv(file: UploadFile = File(...)):
    """Import danh sách nhân viên từ CSV file"""
    session = Session()
    try:
        if not file.filename.endswith('.csv'):
            raise HTTPException(status_code=400, detail="Vui lòng upload file CSV")
        
        # Read CSV
        content = await file.read()
        df = pd.read_csv(io.BytesIO(content), encoding='utf-8')
        
        # Validate columns
        required_columns = ['name']
        if not all(col in df.columns for col in required_columns):
            raise HTTPException(status_code=400, detail=f"CSV phải có cột: {required_columns}")
        
        # Import employees
        success_count = 0
        error_count = 0
        errors = []
        
        for idx, row in df.iterrows():
            try:
                name = str(row['name']).strip()
                if not name or name == 'nan':
                    continue
                
                # Check if already exists
                existing = session.query(Employee).filter(Employee.name == name).first()
                if existing:
                    error_count += 1
                    errors.append(f"Dòng {idx+2}: '{name}' đã tồn tại")
                    continue
                
                # Create employee folder
                emp_folder = os.path.join("known_faces", name)
                os.makedirs(emp_folder, exist_ok=True)
                
                # Get optional fields
                email = str(row.get('email', '')).strip() if 'email' in row else None
                department = str(row.get('department', '')).strip() if 'department' in row else None
                position = str(row.get('position', '')).strip() if 'position' in row else None
                phone = str(row.get('phone', '')).strip() if 'phone' in row else None
                
                # Replace 'nan' with None
                email = None if email == 'nan' or not email else email
                department = None if department == 'nan' or not department else department
                position = None if position == 'nan' or not position else position
                phone = None if phone == 'nan' or not phone else phone
                
                # Add employee
                emp = Employee(
                    name=name,
                    email=email,
                    department=department,
                    position=position,
                    phone=phone,
                    status="active"
                )
                session.add(emp)
                session.commit()
                success_count += 1
            except Exception as row_error:
                error_count += 1
                errors.append(f"Dòng {idx+2}: {str(row_error)[:50]}")
        
        session.close()
        
        return {
            "status": "✅ Import hoàn tất" if success_count > 0 else "⚠️ Không có nhân viên nào được thêm",
            "success": success_count,
            "error": error_count,
            "errors": errors[:10]
        }
    except pd.errors.ParserError:
        session.close()
        raise HTTPException(status_code=400, detail="Lỗi đọc file CSV. Vui lòng kiểm tra định dạng")
    except Exception as e:
        session.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/employees/template-csv")
def get_csv_template():
    """Lấy template CSV"""
    template_data = {
        'name': ['Nguyễn Văn A', 'Trần Thị B', 'Lê Văn C'],
        'email': ['nguyen.a@company.com', 'tran.b@company.com', 'le.c@company.com'],
        'department': ['IT', 'HR', 'Sales'],
        'position': ['Developer', 'Manager', 'Executive'],
        'phone': ['0123456789', '0987654321', '0912345678']
    }
    df = pd.DataFrame(template_data)
    csv_bytes = df.to_csv(index=False, encoding='utf-8').encode()
    return {"template": csv_bytes.decode('utf-8')}

print("🚀 FastAPI routes đã được load!")
