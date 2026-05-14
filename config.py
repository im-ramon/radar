from pathlib import Path
from pydantic import BaseModel

class Config(BaseModel):
    # Video Source
    # For RTSP: "rtsp://username:password@ip:554/stream"
    # For Local: "videos/teste.mp4"
    VIDEO_SOURCE: str = "A:/radar/teste.mp4"
    
    # Detection Settings
    MODEL_PATH: str = "yolov8n.pt"  # Will be downloaded automatically
    CONFIDENCE_THRESHOLD: float = 0.45
    IOU_THRESHOLD: float = 0.45
    
    # Classes to detect (YOLOv8 indices: 2=car, 3=motorcycle, 5=bus, 7=truck)
    TARGET_CLASSES: list[int] = [2, 3, 5, 7]
    
    # Speed Estimation Settings
    # Lines are defined by their Y coordinate (pixels)
    # Line A is the first line the vehicle crosses, Line B is the second.
    LINE_A_Y: int = 400
    LINE_B_Y: int = 600
    
    # Distance between Line A and Line B in meters
    REAL_DISTANCE_METERS: float = 20.0
    
    # Speed Limit in km/h
    SPEED_LIMIT: float = 60.0
    
    # Display Settings
    SHOW_WINDOW: bool = True
    WINDOW_NAME: str = "Vehicle Speed Detection MVP"
    
    # Logging
    LOG_DIR: Path = Path("logs")
    LOG_FILE_JSON: Path = LOG_DIR / "speed_alerts.json"
    
    # Processing
    FRAME_WIDTH: int = 1280
    FRAME_HEIGHT: int = 720

# Global config instance
config = Config()
