import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2
import time
import uuid
import datetime
from src.detection import detect_faces
from src.recognition import recognize_face
from src.attendance_logger import log_attendance_with_details
from src.database import Session, Attendance

CAPTURED_DIR = "captured_faces"
CAPTURED_BBOX_DIR = "captured_faces_bbox"

def get_today_folder():
    """Lấy tên folder theo ngày (YYYY-MM-DD)"""
    return datetime.datetime.now().strftime("%Y-%m-%d")

def get_current_time_str():
    """Lấy thời gian hiện tại dạng HH-MM-SS"""
    return datetime.datetime.now().strftime("%H-%M-%S")

cap = cv2.VideoCapture(0)

# ====================== SỬA NGƯỢC CAMERA ======================
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("🎥 Camera đang chạy (đã sửa ngược + tối ưu lag)... Nhấn Q để thoát.")

frame_count = 0
last_recognized = {}
captured_today = {}  # Track ảnh đã capture hôm nay để tránh lưu quá nhiều

def has_captured_today(name):
    """Kiểm tra xem employee đã được capture ảnh hôm nay chưa"""
    session = Session()
    today = datetime.date.today()
    existing = session.query(Attendance).filter(
        Attendance.employee_name == name,
        Attendance.timestamp >= datetime.datetime.combine(today, datetime.time.min),
        Attendance.face_image.isnot(None)
    ).first()
    session.close()
    return existing is not None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ====================== SỬA NGƯỢC Ở ĐÂY ======================
    frame = cv2.flip(frame, 1)        # 1 = lật ngang (flip horizontally)

    frame_count += 1
    if frame_count % 3 != 0:   # Giảm lag - chỉ xử lý 1/3 frame
        cv2.imshow("YOLO26 Face Attendance", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        continue

    faces = detect_faces(frame)
    for face_crop, bbox in faces:
        if face_crop.size == 0 or face_crop.shape[0] < 60:
            continue

        name, distance = recognize_face(face_crop)
        x1, y1, x2, y2 = bbox
        yolo_confidence = 0.85  # Giả sử YOLO có confidence 85% cho detection này
        
        if name:
            recognition_confidence = 1 - (distance if distance else 1.0)
            
            # Tránh ghi nhiều lần trong 8 giây
            if name not in last_recognized or (time.time() - last_recognized[name] > 8):
                
                # ✅ CHỈ CAPTURE ẢNH NẾU CHƯA CAPTURE HÔM NAY
                face_filename = None
                face_filename_with_bbox = None
                
                if not has_captured_today(name):
                    today_folder = get_today_folder()
                    time_str = get_current_time_str()
                    
                    # Tạo folder structure: captured_faces/YYYY-MM-DD/Person_Name/
                    person_folder = os.path.join(CAPTURED_DIR, today_folder, name.replace(" ", "_"))
                    person_bbox_folder = os.path.join(CAPTURED_BBOX_DIR, today_folder, name.replace(" ", "_"))
                    os.makedirs(person_folder, exist_ok=True)
                    os.makedirs(person_bbox_folder, exist_ok=True)
                    
                    # Lưu ảnh gốc: Person_Name_HH-MM-SS.jpg
                    face_filename = f"{name.replace(' ', '_')}_{time_str}.jpg"
                    face_path = os.path.join(person_folder, face_filename)
                    cv2.imwrite(face_path, face_crop)
                    
                    # 🟢 Tạo ảnh có bounding box
                    face_with_bbox = face_crop.copy()
                    h, w = face_with_bbox.shape[:2]
                    cv2.rectangle(face_with_bbox, (5, 5), (w-5, h-5), (0, 255, 0), 3)  # Green color BGR
                    cv2.putText(face_with_bbox, name, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                    
                    face_filename_with_bbox = f"{name.replace(' ', '_')}_bbox_{time_str}.jpg"
                    face_bbox_path = os.path.join(person_bbox_folder, face_filename_with_bbox)
                    cv2.imwrite(face_bbox_path, face_with_bbox)
                    
                    # Lưu relative path để lưu vào database
                    relative_path = os.path.join(today_folder, name.replace(" ", "_"), face_filename)
                    relative_path_bbox = os.path.join(today_folder, name.replace(" ", "_"), face_filename_with_bbox)
                    
                    print(f"📸 Lưu ảnh: {face_filename} + {face_filename_with_bbox}")
                else:
                    print(f"⏭️  {name} đã capture ảnh hôm nay rồi, không lưu ảnh mới")

                # Lưu attendance với đầy đủ thông tin detection
                bbox_str = f"{x1},{y1},{x2},{y2}"
                log_attendance_with_details(
                    name, 
                    recognition_confidence, 
                    relative_path if face_filename else None,
                    yolo_confidence,
                    bbox_str,
                    recognition_confidence,
                    relative_path_bbox if face_filename_with_bbox else None
                )
                last_recognized[name] = time.time()

                print(f"✅ Nhận diện: {name} | Rec Conf: {recognition_confidence:.4f} | YOLO: {yolo_confidence:.2f}")

            # Vẽ khung + tên + confidence
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
            cv2.putText(frame, f"{name} ({recognition_confidence:.3f})", (x1, y1 - 15),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 3)

    cv2.imshow("YOLO26 Face Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    time.sleep(0.01)

cap.release()
cv2.destroyAllWindows()