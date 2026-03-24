from ultralytics import YOLO
import cv2
from src.config import YOLO_MODEL

model = YOLO(YOLO_MODEL)

def detect_faces(frame):
    results = model(frame, classes=[0], conf=0.5, verbose=False)  # person
    faces = []
    
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            w = x2 - x1
            h = y2 - y1
            
            # Crop vùng mặt tốt hơn: lấy 60% chiều cao từ trên xuống, mở rộng ngang 10%
            y_start = max(0, y1 + int(h * 0.25))   # Bắt đầu từ 25% chiều cao
            y_end   = min(frame.shape[0], y1 + int(h * 0.85))
            x_start = max(0, x1 - int(w * 0.1))
            x_end   = min(frame.shape[1], x2 + int(w * 0.1))
            
            face_crop = frame[y_start:y_end, x_start:x_end]
            
            if face_crop.size > 0 and face_crop.shape[0] > 50 and face_crop.shape[1] > 50:
                faces.append((face_crop, (x1, y1, x2, y2)))
    
    return faces