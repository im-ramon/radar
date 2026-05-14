import time
from typing import Dict, Optional, Tuple
from config import config
from loguru import logger

class SpeedEstimator:
    def __init__(self):
        self.line_a_y = config.LINE_A_Y
        self.line_b_y = config.LINE_B_Y
        self.distance = config.REAL_DISTANCE_METERS
        
        # vehicle_id -> timestamp at line A
        self.entry_times: Dict[int, float] = {}
        # vehicle_id -> speed (to avoid recalculating or for display)
        self.speeds: Dict[int, float] = {}
        # vehicle_id -> last known Y (to detect crossing)
        self.last_y: Dict[int, float] = {}

    def update(self, vehicle_id: int, center_y: float) -> Optional[float]:
        """
        Updates the position of a vehicle and returns its speed if it just crossed Line B.
        Assumes movement from Line A to Line B (usually top to bottom).
        """
        prev_y = self.last_y.get(vehicle_id)
        self.last_y[vehicle_id] = center_y
        
        if prev_y is None:
            return None

        # Detect crossing Line A (Top-down)
        if prev_y <= self.line_a_y and center_y > self.line_a_y:
            self.entry_times[vehicle_id] = time.time()
            logger.debug(f"Vehicle {vehicle_id} crossed Line A")

        # Detect crossing Line B (Top-down)
        elif prev_y <= self.line_b_y and center_y > self.line_b_y:
            if vehicle_id in self.entry_times:
                entry_time = self.entry_times[vehicle_id]
                exit_time = time.time()
                duration = exit_time - entry_time
                
                if duration > 0:
                    # v = d/t (m/s)
                    speed_ms = self.distance / duration
                    # km/h = m/s * 3.6
                    speed_kmh = speed_ms * 3.6
                    
                    self.speeds[vehicle_id] = speed_kmh
                    logger.success(f"Vehicle {vehicle_id} speed: {speed_kmh:.2f} km/h")
                    
                    # Clean up entry time to avoid double calculation
                    del self.entry_times[vehicle_id]
                    return speed_kmh

        return self.speeds.get(vehicle_id)

    def get_speed(self, vehicle_id: int) -> Optional[float]:
        return self.speeds.get(vehicle_id)
