import json
import datetime
from pathlib import Path
from config import config
from loguru import logger

class AlertManager:
    def __init__(self):
        self.speed_limit = config.SPEED_LIMIT
        self.log_file = config.LOG_FILE_JSON
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

    def check_and_alert(self, vehicle_id: int, speed: float, vehicle_type: str):
        if speed > self.speed_limit:
            timestamp = datetime.datetime.now().isoformat()
            
            # Console Alert
            print("\n" + "!" * 40)
            print("⚠ ALERTA DE EXCESSO DE VELOCIDADE")
            print(f"Veículo ID: {vehicle_id} ({vehicle_type})")
            print(f"Velocidade: {speed:.1f} km/h")
            print(f"Limite: {self.speed_limit} km/h")
            print(f"Timestamp: {timestamp}")
            print("!" * 40 + "\n")
            
            # Log to File
            alert_data = {
                "vehicle_id": vehicle_id,
                "vehicle_type": vehicle_type,
                "speed_kmh": round(speed, 2),
                "speed_limit": self.speed_limit,
                "timestamp": timestamp
            }
            
            self._save_log(alert_data)

    def _save_log(self, data: dict):
        logs = []
        if self.log_file.exists():
            try:
                with open(self.log_file, "r") as f:
                    logs = json.load(f)
            except json.JSONDecodeError:
                logs = []
        
        logs.append(data)
        
        with open(self.log_file, "w") as f:
            json.dump(logs, f, indent=2)
