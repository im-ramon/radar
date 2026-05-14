from ultralytics import YOLO
import numpy as np
from config import config

class VehicleDetector:
    def __init__(self, model_path: str):
        self.model = YOLO(model_path)
        self.classes = config.TARGET_CLASSES
        self.conf = config.CONFIDENCE_THRESHOLD
        self.iou = config.IOU_THRESHOLD

    def detect_and_track(self, frame):
        # We use YOLO's built-in tracker (ByteTrack)
        # persist=True ensures IDs are maintained across frames
        results = self.model.track(
            source=frame,
            conf=self.conf,
            iou=self.iou,
            classes=self.classes,
            persist=True,
            tracker="bytetrack.yaml",
            verbose=False
        )
        return results[0]
