"""
YOLODetector.py

YOLO11x object detection module for traffic participants in video streams.
Provides real-time object detection with bounding box visualization.

Author: RAT Enhancement Team
Date: September 18, 2025
"""

import os
from typing import Any, Dict, List, Optional, Tuple

import cv2
import numpy as np
from loguru import logger

from Helper.Helper import Helper

try:
    from ultralytics import YOLO

    YOLO_AVAILABLE = True
except ImportError:
    YOLO_AVAILABLE = False
    Helper.log_once(logger.warning,
                    "ultralytics not available. YOLO detection will be disabled."
                    )


class YOLODetector:
    """
    YOLO11x object detector for traffic participants.

    Supports detection of:
    - Vehicles (car, truck, bus, motorcycle)
    - Pedestrians (person)
    - Bicycles
    - Traffic signs and lights
    """

    # COCO class names that are relevant for traffic
    TRAFFIC_CLASSES = {
        0: "person",
        1: "bicycle",
        2: "car",
        3: "motorcycle",
        5: "bus",
        7: "truck",
        9: "traffic light",
        11: "stop sign",
    }

    # Colors for different classes (BGR format for OpenCV)
    CLASS_COLORS = {
        0: (0, 255, 0),  # person - green
        1: (255, 255, 0),  # bicycle - cyan
        2: (0, 0, 255),  # car - red
        3: (255, 0, 255),  # motorcycle - magenta
        5: (0, 255, 255),  # bus - yellow
        7: (255, 165, 0),  # truck - orange
        9: (0, 128, 255),  # traffic light - orange-red
        11: (128, 0, 128),  # stop sign - purple
    }

    def __init__(
        self, model_name: str = "yolo11x.pt", confidence_threshold: float = 0.5
    ):
        """
        Initialize YOLO detector.

        Args:
            model_name: YOLO model to use (yolo11n.pt, yolo11s.pt, yolo11m.pt, yolo11l.pt, yolo11x.pt)
            confidence_threshold: Minimum confidence for detections
        """
        self.model = None
        self.confidence_threshold = confidence_threshold
        self.enabled = False
        self.model_name = model_name

        if YOLO_AVAILABLE:
            self._load_model()
        else:
            logger.error(
                "Cannot initialize YOLO detector: ultralytics package not available"
            )

    def _load_model(self) -> bool:
        """Load YOLO model."""
        try:
            logger.info(f"Loading YOLO model: {self.model_name}")
            self.model = YOLO(self.model_name)
            self.enabled = True
            logger.info(f"YOLO model {self.model_name} loaded successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to load YOLO model: {e}")
            self.enabled = False
            return False

    def set_confidence_threshold(self, threshold: float) -> None:
        """Set detection confidence threshold."""
        self.confidence_threshold = max(0.0, min(1.0, threshold))
        logger.debug(f"YOLO confidence threshold set to {self.confidence_threshold}")

    def is_available(self) -> bool:
        """Check if YOLO detection is available."""
        return YOLO_AVAILABLE and self.enabled and self.model is not None

    def detect(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """
        Perform object detection on image.

        Args:
            image: Input image as numpy array (BGR format)

        Returns:
            List of detection dictionaries with keys:
            - class_id: COCO class ID
            - class_name: Human readable class name
            - confidence: Detection confidence (0-1)
            - bbox: Bounding box coordinates (x1, y1, x2, y2)
        """
        if not self.is_available():
            return []

        try:
            # Run inference
            results = self.model(image, conf=self.confidence_threshold, verbose=False)

            detections = []
            for result in results:
                if result.boxes is not None:
                    for box in result.boxes:
                        class_id = int(box.cls.cpu().numpy())
                        confidence = float(box.conf.cpu().numpy())

                        # Only include traffic-relevant classes
                        if class_id in self.TRAFFIC_CLASSES:
                            # Get bounding box coordinates
                            x1, y1, x2, y2 = box.xyxy.cpu().numpy().flatten()

                            detections.append(
                                {
                                    "class_id": class_id,
                                    "class_name": self.TRAFFIC_CLASSES[class_id],
                                    "confidence": confidence,
                                    "bbox": (int(x1), int(y1), int(x2), int(y2)),
                                }
                            )

            return detections

        except Exception as e:
            logger.error(f"YOLO detection failed: {e}")
            return []

    def draw_detections(
        self, image: np.ndarray, detections: List[Dict[str, Any]]
    ) -> np.ndarray:
        """
        Draw bounding boxes and labels on image.

        Args:
            image: Input image
            detections: List of detection dictionaries

        Returns:
            Image with bounding boxes drawn
        """
        if not detections:
            return image

        # Create a copy to avoid modifying original
        result_image = image.copy()

        for detection in detections:
            class_id = detection["class_id"]
            class_name = detection["class_name"]
            confidence = detection["confidence"]
            x1, y1, x2, y2 = detection["bbox"]

            # Get color for this class
            color = self.CLASS_COLORS.get(class_id, (255, 255, 255))

            # Draw bounding box
            cv2.rectangle(result_image, (x1, y1), (x2, y2), color, 2)

            # Prepare label text
            label = f"{class_name}: {confidence:.2f}"

            # Get text size for background rectangle
            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = 0.5
            thickness = 1
            (text_width, text_height), baseline = cv2.getTextSize(
                label, font, font_scale, thickness
            )

            # Draw background rectangle for text
            cv2.rectangle(
                result_image,
                (x1, y1 - text_height - baseline - 5),
                (x1 + text_width, y1),
                color,
                -1,
            )

            # Draw text
            cv2.putText(
                result_image,
                label,
                (x1, y1 - baseline - 2),
                font,
                font_scale,
                (0, 0, 0),
                thickness,
            )

        return result_image

    def get_detection_summary(self, detections: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Get summary count of detected objects by class.

        Args:
            detections: List of detection dictionaries

        Returns:
            Dictionary with class names as keys and counts as values
        """
        summary = {}
        for detection in detections:
            class_name = detection["class_name"]
            summary[class_name] = summary.get(class_name, 0) + 1
        return summary


class YOLODetectorConfig:
    """Configuration class for YOLO detector settings."""

    def __init__(self):
        self.enabled = False
        self.model_name = "yolo11x.pt"  # Default to most accurate model
        self.confidence_threshold = 0.5
        self.show_labels = True
        self.show_confidence = True
        self.filter_classes = list(
            YOLODetector.TRAFFIC_CLASSES.keys()
        )  # All traffic classes by default

    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary."""
        return {
            "enabled": self.enabled,
            "model_name": self.model_name,
            "confidence_threshold": self.confidence_threshold,
            "show_labels": self.show_labels,
            "show_confidence": self.show_confidence,
            "filter_classes": self.filter_classes,
        }

    def from_dict(self, config_dict: Dict[str, Any]) -> None:
        """Load config from dictionary."""
        self.enabled = config_dict.get("enabled", False)
        self.model_name = config_dict.get("model_name", "yolo11x.pt")
        self.confidence_threshold = config_dict.get("confidence_threshold", 0.5)
        self.show_labels = config_dict.get("show_labels", True)
        self.show_confidence = config_dict.get("show_confidence", True)
        self.filter_classes = config_dict.get(
            "filter_classes", list(YOLODetector.TRAFFIC_CLASSES.keys())
        )
