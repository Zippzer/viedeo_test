from sqlalchemy import Column, Integer, String, DateTime, Interval,Enum
from datetime import datetime
from app.database import Base


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    video_path = Column(String, nullable=False)
    start_time = Column(DateTime, nullable=False)
    duration = Column(Interval, nullable=False)
    camera_number = Column(Integer, nullable=False)
    location = Column(String, nullable=False)
    status = Column(Enum("new", "transcoded", "recognized", name="video_status"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)