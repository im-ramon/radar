import cv2
import supervision as sv
from config import config
from core.video_source import VideoSource
from core.detector import VehicleDetector
from core.speed_estimator import SpeedEstimator
from core.alert_manager import AlertManager
from loguru import logger

def main():
    # Initialize components
    video = VideoSource(config.VIDEO_SOURCE)
    detector = VehicleDetector(config.MODEL_PATH)
    speed_estimator = SpeedEstimator()
    alert_manager = AlertManager()
    
    # Annotators for visualization
    box_annotator = sv.BoxAnnotator()
    label_annotator = sv.LabelAnnotator()
    line_zone_annotator = sv.LineZoneAnnotator(thickness=2, text_thickness=1, text_scale=0.5)
    
    # Lines for visualization (though logic is in speed_estimator)
    line_a_start = sv.Point(0, config.LINE_A_Y)
    line_a_end = sv.Point(video.width, config.LINE_A_Y)
    line_b_start = sv.Point(0, config.LINE_B_Y)
    line_b_end = sv.Point(video.width, config.LINE_B_Y)
    
    logger.info("Starting processing loop. Press 'q' to quit.")
    
    while True:
        ret, frame = video.read()
        if not ret:
            logger.info("End of video stream or error.")
            break
            
        # Detect and Track
        results = detector.detect_and_track(frame)
        
        # Convert YOLO results to supervision Detections
        detections = sv.Detections.from_ultralytics(results)
        
        # Ensure we have tracker IDs
        if detections.tracker_id is None:
            # If no IDs, just draw boxes and continue
            annotated_frame = box_annotator.annotate(scene=frame.copy(), detections=detections)
        else:
            annotated_frame = frame.copy()
            labels = []
            
            for i in range(len(detections)):
                box = detections.xyxy[i]
                tracker_id = int(detections.tracker_id[i])
                class_id = int(detections.class_id[i])
                class_name = detector.model.names[class_id]
                
                # Calculate center Y of the bounding box
                # box is [x1, y1, x2, y2]
                center_y = (box[1] + box[3]) / 2
                
                # Update speed estimation
                speed = speed_estimator.update(tracker_id, center_y)
                
                # Alert checking
                if speed is not None:
                    alert_manager.check_and_alert(tracker_id, speed, class_name)
                
                # Prepare label
                label = f"#{tracker_id} {class_name}"
                if speed:
                    label += f" {speed:.1f} km/h"
                
                # Color code: Red if speeding
                is_speeding = speed > config.SPEED_LIMIT if speed else False
                labels.append(label)
                
            # Annotate frame
            annotated_frame = box_annotator.annotate(scene=annotated_frame, detections=detections)
            annotated_frame = label_annotator.annotate(scene=annotated_frame, detections=detections, labels=labels)

        # Draw measurement lines
        cv2.line(annotated_frame, (0, config.LINE_A_Y), (video.width, config.LINE_A_Y), (0, 255, 255), 2)
        cv2.putText(annotated_frame, "LINHA A", (10, config.LINE_A_Y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        cv2.line(annotated_frame, (0, config.LINE_B_Y), (video.width, config.LINE_B_Y), (0, 255, 255), 2)
        cv2.putText(annotated_frame, "LINHA B", (10, config.LINE_B_Y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

        # Draw Speed Limit Info
        cv2.putText(annotated_frame, f"LIMITE: {config.SPEED_LIMIT} km/h", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        if config.SHOW_WINDOW:
            cv2.imshow(config.WINDOW_NAME, annotated_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    video.release()
    cv2.destroyAllWindows()
    logger.info("Processing finished.")

if __name__ == "__main__":
    main()
