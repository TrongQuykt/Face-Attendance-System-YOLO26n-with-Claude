import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KNOWN_FACES_DIR = os.path.join(BASE_DIR, "known_faces")
os.makedirs(KNOWN_FACES_DIR, exist_ok=True)

DB_PATH = os.path.join(BASE_DIR, "database", "attendance.db")
os.makedirs(os.path.join(BASE_DIR, "database"), exist_ok=True)

YOLO_MODEL = "yolo26n.pt"
THRESHOLD = 0.60   # Giảm nhẹ để dễ nhận diện hơn