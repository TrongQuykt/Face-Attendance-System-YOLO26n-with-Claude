import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from src.config import DB_PATH

Base = declarative_base()

engine = create_engine(f"sqlite:///{DB_PATH}")
Session = sessionmaker(bind=engine)

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    email = Column(String, nullable=True)
    department = Column(String, nullable=True)
    position = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    profile_image_count = Column(Integer, default=0)  # Số ảnh training
    created_date = Column(DateTime, default=datetime.datetime.now)
    status = Column(String, default="active")  # active/inactive

class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True)
    employee_name = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.now)
    confidence = Column(Float)
    face_image = Column(String, nullable=True)
    face_image_with_bbox = Column(String, nullable=True)  # Ảnh crop face có bounding box
    yolo_confidence = Column(Float, nullable=True)  # YOLO detection confidence
    bbox_data = Column(Text, nullable=True)  # Bounding box: x1,y1,x2,y2
    recognition_confidence = Column(Float, nullable=True)  # Face recognition confidence
    detection_model = Column(String, default="YOLO26n")
    recognition_model = Column(String, default="ArcFace")

Base.metadata.create_all(engine)
print(f"✅ Database sẵn sàng tại: {DB_PATH}")