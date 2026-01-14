from fastapi import FastAPI, Depends, Query
from fastapi import status as http_status
from app.shemas import VideoPost,StatusUpdate
from sqlalchemy.orm import Session
from app.database import get_db, engine, Base
from app.models import Video
from typing import List, Optional
import datetime
from sqlalchemy import func
from fastapi import HTTPException


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/videos")
def create_video(video: VideoPost, db: Session = Depends(get_db)):
    new_video = Video(**video.dict())
    db.add(new_video)
    db.commit()
    db.refresh(new_video)
    return new_video


@app.get("/videos")
def get_videos(
    status: Optional[List[str]] = Query(None),
    camera_number: Optional[List[int]] = Query(None),
    location: Optional[List[str]] = Query(None),
    start_time_from: Optional[datetime.datetime] = None,
    start_time_to: Optional[datetime.datetime] = None,
    db: Session = Depends(get_db)):
    query = db.query(Video)

    if status:
        query = query.filter(Video.status.in_(status))

    if camera_number:
        query = query.filter(Video.camera_number.in_(camera_number))

    if location:
        query = query.filter(func.lower(Video.location).in_([loc.lower() for loc in location]))

    if start_time_from:
        query = query.filter(Video.start_time >= start_time_from)

    if start_time_to:
        query = query.filter(Video.start_time <= start_time_to)

    return query.all()


@app.get("/videos/{video_id}")
def get_video_id(video_id: int, db: Session = Depends(get_db)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Видео не найдено")
    return video


@app.patch("/videos/{video_id}/status")
def change_status(video_id: int,payload: StatusUpdate,db: Session = Depends(get_db)):
    video = db.query(Video).filter(Video.id == video_id).first()

    if not video:
        raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail="Видео не найдено"
        )

    video.status = payload.status
    db.commit()
    db.refresh(video)

    return video



