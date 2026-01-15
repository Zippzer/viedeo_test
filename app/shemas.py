from pydantic import BaseModel, validator
from datetime import datetime, timedelta
from typing import Literal


class VideoPost(BaseModel):
    video_path: str
    start_time: datetime
    duration: timedelta
    camera_number: int
    location: str
    status: Literal["new", "transcoded", "recognized"] = "new"

    @validator("video_path", "location")
    def chek_empty(cls, line):
        if len(line.strip()) == 0:
            raise ValueError("Поле не должно быть пустым")
        return line.strip()

    @validator("duration")
    def chek_duration(cls, dur):
        if dur.total_seconds() <= 0:
            raise ValueError("duration должен быть положительным")
        return dur

    @validator('camera_number')
    def positive_camera(cls, number):
        if number <= 0:
            raise ValueError('camera_number должен быть положительным')
        return number


class StatusUpdate(BaseModel):
    status: Literal["new", "transcoded", "recognized"]

