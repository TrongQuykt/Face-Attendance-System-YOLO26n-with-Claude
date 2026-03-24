# 🎯 Face Attendance System - YOLO26n + ArcFace + DeepFace

**Enterprise-grade nhận diện khuôn mặt tự động & chấm công thông minh**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-green)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.20%2B-red)](https://streamlit.io/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-YOLO26n-yellow)](https://github.com/ultralytics/ultralytics)

---

## 📋 Mục Lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Yêu cầu hệ thống](#-yêu-cầu-hệ-thống)
- [Cài đặt](#-cài-đặt)
- [Cấu hình](#-cấu-hình)
- [Cách chạy](#-cách-chạy)
- [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
- [API Documentation](#-api-documentation)
- [Troubleshooting](#-troubleshooting)

---

## 🎬 Giới thiệu

Hệ thống **Face Attendance (Chấm Công Khuôn Mặt)** là giải pháp toàn diện cho quản lý nhân sự hiện đại:

- **Nhận diện khuôn mặt real-time** với YOLO26n (nhanh & chính xác)
- **Verifikasi khuôn mặt** bằng ArcFace + DeepFace  
- **Dashboard Streamlit** trực quan & dễ sử dụng
- **REST API** (FastAPI) cho tích hợp bên thứ 3
- **Quản lý nhân viên** toàn bộ (thêm, xoá, upload ảnh)
- **Import CSV** hàng loạt > 1000 nhân viên
- **Analytics chi tiết** với YOLO detection metrics
- **SQLite Database** lưu trữ attendance & employee info

---

## ✨ Tính năng

### 🎥 **Nhận diện & Chấm công**
- ✅ Real-time face detection từ webcam
- ✅ Automatic attendance logging
- ✅ Chỉ capture 1 ảnh/person/day (tối ưu bộ nhớ)
- ✅ Hiển thị bounding box xanh lá cây trên ảnh detect
- ✅ Confidence score (YOLO + Face Recognition)

### 📊 **Dashboard & Analytics**
- ✅ KPI real-time (tổng chấm công, tỷ lệ nhận diện)
- ✅ Bảng dữ liệu interactive (sort, filter)
- ✅ Charts: Bar, Histogram, Line, Scatter
- ✅ YOLO Detection Visualization & metrics
- ✅ Export CSV attendance

### 👥 **Quản lý Nhân viên**
- ✅ Thêm nhân viên lẻ (UI form)
- ✅ Import CSV hàng loạt (template có sẵn)
- ✅ Upload multiple faces/person (5-10 ảnh)
- ✅ Auto tạo known_faces folder
- ✅ Xóa nhân viên (soft delete)
- ✅ Status badge (🟢 Đủ ảnh, 🟡 Thiếu, 🔴 Chưa có)

### 🔧 **Technical**
- ✅ REST API endpoints (FastAPI)
- ✅ Static file serving (ảnh capture)
- ✅ CORS enabled
- ✅ SQLite + SQLAlchemy ORM
- ✅ Folder structure: `YYYY-MM-DD/Person_Name/Person_Name_HH-MM-SS.jpg`

---

## 🖥️ Yêu cầu hệ thống

### **Hardware**
- **CPU**: Intel i5+ / AMD Ryzen 5+ (hoặc tương đương)
- **RAM**: Tối thiểu 8GB (khuyến nghị 16GB)
- **Webcam**: USB camera hoặc built-in
- **Storage**: 50GB+ (phụ thuộc số lượng ảnh)

### **Software**
- **Windows 10/11, macOS, hoặc Linux**
- **Python 3.8+** (khuyến nghị 3.9+)
- **pip** (Python package manager)

### **Optional**
- **GPU** (NVIDIA CUDA): Tự động fallback CPU nếu không có
- **Git**: Để clone repository

---

## 📦 Cài đặt

### **Bước 1: Clone Repository**

```bash
# Dùng Git
git clone https://github.com/yourusername/attendance_system.git
cd attendance_system

# Hoặc download ZIP file trực tiếp
```

### **Bước 2: Tạo Virtual Environment**

**Windows:**
```bash
# Tạo venv
python -m venv venv

# Activate venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
# Tạo venv
python3 -m venv venv

# Activate venv
source venv/bin/activate
```

### **Bước 3: Cài đặt Dependencies**

```bash
# Upgrade pip
pip install --upgrade pip

# Install từ requirements.txt
pip install -r requirements.txt
```

**Nếu cần install thủ công:**
```bash
# Core libraries
pip install fastapi==0.104.1
pip install uvicorn==0.24.0
pip install streamlit==1.28.1
pip install pandas==2.1.1
pip install plotly==5.17.0
pip install requests==2.31.0

# AI/ML libraries
pip install opencv-python==4.8.1.78
pip install ultralytics==8.0.189
pip install torch==2.1.0
pip install torchvision==0.16.0
pip install deepface==0.0.75
pip install pillow==10.1.0

# Database
pip install sqlalchemy==2.0.23
pip install sqlite3

# Utilities
pip install python-multipart==0.0.6
pip install pydantic==2.5.0
```

### **Bước 4: Download YOLO Model** (Tự động, lần đầu chạy)

```bash
# Model sẽ download tự động khi chạy lần đầu
# File: yolo26n.pt (~6.3 MB)
# Nếu muốn download trước:
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

---

## ⚙️ Cấu hình

### **1. cấu hình Cơ bản** (`src/config.py`)

```python
# Database
DB_PATH = "database/attendance.db"

# YOLO Model
YOLO_MODEL = "yolo26n.pt"  # Hoặc yolov8s.pt, yolov8m.pt

# Face Recognition
KNOWN_FACES_DIR = "known_faces"
THRESHOLD = 0.65  # Face similarity threshold (0-1)

# Camera
CAMERA_PORT = 0  # 0 = default webcam, 1 = external camera
FRAME_SKIP = 3   # Process 1 in 3 frames (giảm lag)

# API
API_HOST = "127.0.0.1"  # hoặc "0.0.0.0" để access từ network khác
API_PORT = 8000
```

### **2. Folder Structure**

Tạo các folder sau:
```bash
mkdir -p known_faces
mkdir -p captured_faces
mkdir -p captured_faces_bbox
mkdir -p database
mkdir -p models
```

### **3. Database Setup** (Tự động)

SQLite database tạo tự động khi chạy lần đầu:
```
database/
└── attendance.db
```

Các bảng:
- `employees`: Danh sách nhân viên
- `attendance`: Lịch sử chấm công

---

## 🚀 Cách Chạy

### **Option 1: Run All-in-One** (Khuyến nghị)

```bash
# Windows
run_all.bat

# Linux/macOS
bash run_all.sh
```

### **Option 2: Run Từng Component Riêng**

**Terminal 1: Activate venv + Run API**
```bash
# Windows
venv\Scripts\activate
python -m uvicorn src.api:app --reload --port 8000

# Linux/macOS
source venv/bin/activate
python -m uvicorn src.api:app --reload --port 8000
```

✅ API chạy tại `http://127.0.0.1:8000`

**Terminal 2: Activate venv + Run Dashboard**
```bash
# Windows
venv\Scripts\activate
streamlit run dashboard.py

# Linux/macOS
source venv/bin/activate
streamlit run dashboard.py
```

✅ Dashboard chạy tại `http://localhost:8501`

**Terminal 3: Activate venv + Run Realtime Detection**
```bash
# Windows
venv\Scripts\activate
python src/realtime.py

# Linux/macOS
source venv/bin/activate
python src/realtime.py
```

✅ Webcam window hiển thị, nhấn `Q` để thoát

### **Option 3: Docker** (Optional)

```bash
# Build image
docker build -t attendance_system .

# Run container
docker run -p 8000:8000 -p 8501:8501 --gpus all attendance_system
```

---

## 📁 Cấu trúc Thư mục

```
attendance_system/
├── README.md                          # Này file
├── requirements.txt                   # Python dependencies
├── run_all.bat                        # Run all services (Windows)
├── dashboard.py                       # Streamlit dashboard
│
├── src/
│   ├── api.py                        # FastAPI endpoints
│   ├── realtime.py                   # Real-time webcam detection
│   ├── detection.py                  # YOLO face detection
│   ├── recognition.py                # DeepFace recognition
│   ├── attendance_logger.py           # Log attendance to database
│   ├── database.py                   # SQLAlchemy models
│   ├── config.py                     # Configuration
│   └── __pycache__/                  # Cache files
│
├── database/
│   └── attendance.db                 # SQLite database (auto-created)
│
├── known_faces/                      # Employee face database
│   ├── Nguyen_Van_A/
│   │   ├── Nguyen_Van_A_001.jpg
│   │   └── Nguyen_Van_A_002.jpg
│   └── Tran_Thi_B/
│       └── Tran_Thi_B_001.jpg
│
├── captured_faces/                   # Daily captured faces
│   └── 2026-03-24/
│       ├── Nguyen_Van_A/
│       │   ├── Nguyen_Van_A_14-30-45.jpg
│       │   └── Nguyen_Van_A_14-31-20.jpg
│       └── Tran_Thi_B/
│           └── Tran_Thi_B_14-32-00.jpg
│
├── captured_faces_bbox/              # Faces with bounding boxes
│   └── 2026-03-24/
│       ├── Nguyen_Van_A/
│       │   └── Nguyen_Van_A_bbox_14-30-45.jpg
│       └── Tran_Thi_B/
│           └── Tran_Thi_B_bbox_14-32-00.jpg
│
├── models/                           # AI models
│   ├── yolo26n.pt                   # YOLO26n model
│   └── ...
│
└── .gitignore                        # Git ignore file
```

---

## 📡 API Documentation

### **Base URL**
```
http://127.0.0.1:8000
```

### **Endpoints**

#### **1. Attendance**

**GET** `/attendance`
- Lấy danh sách attendance hôm nay
- Response: Array of attendance records

```bash
curl http://127.0.0.1:8000/attendance
```

#### **2. Employees**

**GET** `/employees`
- Lấy danh sách nhân viên
- Response: Array of employees

```bash
curl http://127.0.0.1:8000/employees
```

**POST** `/api/employees`
- Thêm nhân viên mới
- Params: `name`, `email`, `department`, `position`, `phone`

```bash
curl -X POST "http://127.0.0.1:8000/api/employees?name=Nguyen%20Van%20A&email=a@company.com"
```

**POST** `/api/employees/{employee_id}/upload-image`
- Upload ảnh training
- Body: multipart form-data (file)

```bash
curl -X POST "http://127.0.0.1:8000/api/employees/1/upload-image" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@face.jpg"
```

**DELETE** `/api/employees/{employee_id}`
- Xóa nhân viên

```bash
curl -X DELETE "http://127.0.0.1:8000/api/employees/1"
```

#### **3. Import CSV**

**POST** `/api/employees/import-csv`
- Import danh sách nhân viên từ CSV
- Body: multipart form-data (file)

```bash
curl -X POST "http://127.0.0.1:8000/api/employees/import-csv" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@employees.csv"
```

**GET** `/api/employees/template-csv`
- Download template CSV

```bash
curl http://127.0.0.1:8000/api/employees/template-csv > template.csv
```

#### **4. Detection Analytics**

**GET** `/detection-analytics`
- Lấy thông tin chi tiết YOLO detection
- Response: YOLO confidence, face recognition confidence, detection count

```bash
curl http://127.0.0.1:8000/detection-analytics
```

#### **5. Statistics**

**GET** `/stats`
- Lấy thống kê hôm nay

```bash
curl http://127.0.0.1:8000/stats
```

#### **6. Employees List**

**GET** `/api/employees-list`
- Danh sách chi tiết nhân viên (với số ảnh training)

```bash
curl http://127.0.0.1:8000/api/employees-list
```

---

## 🎯 Quy trình Sử dụng

### **1. Khởi tạo Hệ thống**

```bash
# Terminal 1: API
python -m uvicorn src.api:app --reload --port 8000

# Terminal 2: Dashboard
streamlit run dashboard.py

# Terminal 3: Realtime
python src/realtime.py
```

### **2. Lần đầu: Import Nhân viên**

**Cách A: UI (Thêm lẻ)**
1. Dashboard → Tab "Quản lý nhân viên"
2. "➕ Thêm Lẻ" → Nhập tên, email, vị trí
3. Click "✅ Thêm Nhân viên"

**Cách B: CSV Import (Hàng loạt)**
1. Dashboard → "📥 Import CSV"
2. Click "📋 Tải Template CSV"
3. Mở file CSV, điền dữ liệu
4. Upload → Click "📤 Import CSV"

### **3. Upload Ảnh Training**

1. Dashboard → "👥 Quản lý nhân viên"
2. Tab "🖼️ Upload Ảnh"
3. Chọn nhân viên → Upload 5-10 ảnh
4. Status: 🟢 ≥5 ảnh, 🟡 1-4 ảnh, 🔴 0 ảnh

### **4. Chạy Real-time Detection**

1. Terminal: `python src/realtime.py`
2. Webcam window hiển thị
3. Nhân vật đứng trước camera → Tự động detect & log
4. Nhấn `Q` để thoát

### **5. Xem Kết quả**

**Tab "📊 Dashboard"**
- KPI metrics, bảng attendance, export CSV

**Tab "📈 Thống kê"**
- Charts (bar, histogram, line)

**Tab "🤖 Model Analytics"**
- YOLO detection metrics, ảnh with bounding box

---

## 🐛 Troubleshooting

### **Problema 1: "ModuleNotFoundError: No module named 'cv2'"**

**Solution:**
```bash
# Venv chưa active hoặc dependencies chưa install
pip install opencv-python
```

### **Problem 2: "CUDA is not available, using CPU"**

**Solution:**
- Bình thường, không cần fix
- GPU optional, CPU cũng chạy được (chậm hơn)

### **Problem 3: Webcam không hoạt động**

**Solution:**
```python
# src/config.py
CAMERA_PORT = 0  # Thử 1, 2, 3... nếu có nhiều camera
```

### **Problem 4: "Address already in use" Port 8000**

**Solution:**
```bash
# Tìm process sử dụng port 8000
# Windows
netstat -ano | findstr :8000

# Kill process
taskkill /PID <PID> /F

# Hoặc dùng port khác
python -m uvicorn src.api:app --port 8001
```

### **Problem 5: Streamilit "Your password/token is not valid"**

**Solution:**
```bash
# Run dashboard without authentication
streamlit run dashboard.py --logger.level=debug
```

### **Problem 6: YOLO model download error**

**Solution:**
```bash
# Download manual
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"

# Copy model file
cp /path/to/yolo26n.pt ./models/
```

### **Problem 7: "Connection refused" API**

**Solution:**
- Kiểm tra API đã start: `python -m uvicorn src.api:app --reload`
- Kiểm tra port 8000 có mở không
- Chờ 5 giây cho API start xong

### **Problem 8: Ảnh không hiển thị trên Dashboard**

**Solution:**
- Xóa database cũ: `rm database/attendance.db`
- Chạy lại realtime.py cho ảnh mới
- Refresh dashboard (F5)

### **Problem 9: Nhận diện khuôn mặt không chính xác**

**Solution:**
- Upload 10 ảnh/person (hiện tại là 5-10)
- Ảnh phải clear, full face visible
- Tối ưu hóa YOLO model (config.py)

```python
# src/config.py
THRESHOLD = 0.60  # Giảm từ 0.65 → 0.60 (dễ match hơn)
```

---

## 📊 CSV Import Format

**Template file:**
```csv
name,email,department,position,phone
Nguyễn Văn A,nguyen.a@company.com,IT,Developer,0123456789
Trần Thị B,tran.b@company.com,HR,Manager,0987654321
Lê Văn C,le.c@company.com,Sales,Executive,0912345678
```

**Yêu cầu:**
- Cột `name` bắt buộc
- Các cột khác tùy chọn
- Encoding: UTF-8
- Max rows: 1000+

---

## 🔐 Security

- ✅ API: CORS enabled (adjust nếu production)
- ✅ Database: SQLite (local only)
- ⚠️ **TODO**: Thêm authentication (JWT)
- ⚠️ **TODO**: Thêm SSL/HTTPS

---

## 🚀 Production Deployment

**Điều chỉnh cho production:**

```bash
# 1. API
python -m uvicorn src.api:app --host 0.0.0.0 --port 8000

# 2. Dashboard (Streamlit Cloud hoặc VPS)
streamlit run dashboard.py \
  --server.port=8501 \
  --server.address=0.0.0.0 \
  --logger.level=info

# 3. Realtime (chạy trên server với monitor)
# Dùng systemd hoặc supervisor
```

---

## 📚 References

- **YOLO**: https://docs.ultralytics.com/
- **DeepFace**: https://github.com/serengalp/deepface
- **FastAPI**: https://fastapi.tiangolo.com/
- **Streamlit**: https://docs.streamlit.io/
- **SQLAlchemy**: https://docs.sqlalchemy.org/

---

## 📝 License

MIT License - Tự do sử dụng cho mục đích cá nhân & thương mại

---

## 👨‍💻 Contributing

Contributions welcome! 🎉

```bash
# 1. Fork repository
# 2. Create feature branch
git checkout -b feature/amazing-feature

# 3. Commit changes
git commit -m 'Add amazing feature'

# 4. Push to branch
git push origin feature/amazing-feature

# 5. Open Pull Request
```

---

## ⭐ Support

Nếu hữu ích, vui lòng ⭐ star repository này!

---

## 📧 Contact

- Email: your.email@company.com
- GitHub Issues: https://github.com/yourusername/attendance_system/issues

---

**Happy Face Recognition! 🎉👊**
