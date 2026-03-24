import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import Session, Attendance
import datetime

def log_attendance(name, confidence, face_image=None):
    session = Session()
    today = datetime.date.today()
    
    # Tránh chấm nhiều lần trong ngày
    existing = session.query(Attendance).filter(
        Attendance.employee_name == name,
        Attendance.timestamp >= datetime.datetime.combine(today, datetime.time.min)
    ).first()

    if not existing:
        session.add(Attendance(
            employee_name=name,
            confidence=confidence,
            face_image=face_image
        ))
        session.commit()
        print(f"📝 Ghi chấm công thành công: {name} | Ảnh: {face_image}")
    else:
        print(f"⏭️ {name} đã chấm công hôm nay rồi.")
    
    session.close()

def log_attendance_with_details(name, confidence, face_image=None, yolo_confidence=None, bbox_data=None, recognition_confidence=None, face_image_with_bbox=None):
    """Hàm ghi attendance với đầy đủ thông tin chi tiết detection"""
    session = Session()
    today = datetime.date.today()
    
    # Tránh chấm nhiều lần trong ngày
    existing = session.query(Attendance).filter(
        Attendance.employee_name == name,
        Attendance.timestamp >= datetime.datetime.combine(today, datetime.time.min)
    ).first()

    if not existing:
        session.add(Attendance(
            employee_name=name,
            confidence=confidence,
            face_image=face_image,
            face_image_with_bbox=face_image_with_bbox,
            yolo_confidence=yolo_confidence,
            bbox_data=bbox_data,
            recognition_confidence=recognition_confidence,
            detection_model="YOLO26n",
            recognition_model="ArcFace"
        ))
        session.commit()
        print(f"📝 Ghi chấm công chi tiết: {name}")
    else:
        print(f"⏭️ {name} đã chấm công hôm nay rồi.")
    
    session.close()