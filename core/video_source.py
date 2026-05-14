import cv2
from loguru import logger

class VideoSource:
    def __init__(self, source: str):
        self.source = source
        self.cap = cv2.VideoCapture(source)
        
        if not self.cap.isOpened():
            logger.error(f"Failed to open video source: {source}")
            raise ValueError(f"Could not open video source: {source}")
        
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        
        logger.info(f"Video source initialized: {source} ({self.width}x{self.height} @ {self.fps} FPS)")

    def read(self):
        ret, frame = self.cap.read()
        return ret, frame

    def release(self):
        self.cap.release()

    def get_fps(self):
        return self.fps
