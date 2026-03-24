# 🚀 Quick Start Guide

## 5 Phút Để Chạy Hệ Thống

### **Bước 1: Setup Python Environment** (1 phút)

```bash
# Tạo virtual environment
python -m venv venv

# Activate (chọn theo OS)
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### **Bước 2: Install Dependencies** (2 phút)

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### **Bước 3: Run All Services** (2 phút)

**Option A: Run All-in-One (Windows)**
```bash
run_all.bat
```

**Option B: Run Từng Terminal Riêng**

**Terminal 1 - API Server:**
```bash
python -m uvicorn src.api:app --reload --port 8000
```
✅ API tại: http://127.0.0.1:8000

**Terminal 2 - Dashboard:**
```bash
streamlit run dashboard.py
```
✅ Dashboard tại: http://localhost:8501

**Terminal 3 - Realtime Detection:**
```bash
python src/realtime.py
```
✅ Webcam window hiển thị

---

## Lần Đầu Sử Dụng

### **1️⃣ Thêm Nhân viên**

**Dashboard → Tab "👥 Quản lý nhân viên"**

- **Thêm lẻ**: Form "➕ Thêm Lẻ" → Click "✅ Thêm Nhân viên"
- **Import CSV**: Tab "📥 Import CSV" → Tải template → Upload

### **2️⃣ Upload Ảnh Training**

**Dashboard → Tab "👥 Quản lý nhân viên" → "📸 Upload Ảnh"**

- Chọn nhân viên
- Upload 5-10 ảnh khuôn mặt clear
- Status: 🟢 ≥5 ảnh = Ready

### **3️⃣ Chạy Real-time Detection**

```bash
python src/realtime.py
```

- Webcam window hiển thị
- Đứng trước camera → Tự động detect & log attendance
- Nhấn `Q` để thoát

### **4️⃣ Xem Kết quả**

**Dashboard:**
- Tab "📊 Dashboard": KPI + Bảng attendance + Export CSV
- Tab "📈 Thống kê": Charts & analytics
- Tab "🤖 Model Analytics": YOLO metrics + ảnh detect

---

## Troubleshooting Nhanh

| Vấn đề | Giải pháp |
|--------|----------|
| `ModuleNotFoundError` | `pip install -r requirements.txt` |
| Port 8000 đã sử dụng | `python -m uvicorn src.api:app --port 8001` |
| Webcam không hoạt động | `src/config.py` → Change `CAMERA_PORT = 0` → 1,2,3... |
| Ảnh không hiển thị | Xóa `database/attendance.db` rồi capture ảnh mới |
| YOLO download lỗi | `python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"` |

---

## Cấu Trúc Folder Sẽ Tạo

```
attendance_system/
├── venv/                        # Virtual environment
├── database/
│   └── attendance.db            # SQLite database
├── known_faces/                 # Employee face database
│   └── Person_Name/
│       ├── face_1.jpg
│       └── face_2.jpg
├── captured_faces/              # Daily captured faces
│   └── 2026-03-24/
│       └── Person_Name/
│           └── Person_Name_14-30-45.jpg
├── captured_faces_bbox/         # Faces with boxes
│   └── 2026-03-24/
│       └── Person_Name/
│           └── Person_Name_bbox_14-30-45.jpg
└── ...
```

---

## API Endpoints Chính

```bash
# Get attendance today
curl http://127.0.0.1:8000/attendance

# Get employees
curl http://127.0.0.1:8000/employees

# Import CSV
curl -X POST http://127.0.0.1:8000/api/employees/import-csv \
  -F "file=@employees.csv"

# Get detection analytics
curl http://127.0.0.1:8000/detection-analytics
```

---

## Next Steps

1. ✅ Chạy thành công
2. 📖 Xem [README.md](README.md) cho chi tiết đầy đủ
3. 🔧 Customize `src/config.py`
4. 🚀 Deploy lên server/cloud

---

**Happy Face Recognition! 🎉**
