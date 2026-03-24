import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from deepface import DeepFace
from src.config import KNOWN_FACES_DIR, THRESHOLD

def recognize_face(face_crop):
    try:
        dfs = DeepFace.find(
            img_path=face_crop,
            db_path=KNOWN_FACES_DIR,
            model_name="ArcFace",
            detector_backend="opencv",      # nhẹ nhất
            enforce_detection=False,
            silent=True,
            anti_spoofing=False             # ← TẮT TẠM để giảm lag & tránh false spoof
        )
        
        if len(dfs) > 0 and not dfs[0].empty:
            best = dfs[0].iloc[0]
            distance = best["distance"]
            similarity = 1 - distance
            
            if similarity > THRESHOLD:      # THRESHOLD = 0.65 trong config
                identity = os.path.basename(best["identity"]).replace(".jpg", "").replace(".png", "")
                return identity, distance
    except Exception as e:
        print(f"Lỗi nhận diện: {str(e)[:100]}...")
    
    return None, None