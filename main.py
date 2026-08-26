import cv2
import numpy as np
from collections import defaultdict, deque
from ultralytics import YOLO
import supervision as sv

VIDEO_SOURCE = "data/input_video.mp4"
VIDEO_TARGET = "data/output_bev.mp4"

# مختصات کالیبراسیون ثبت شده
SOURCE_POLYGON = np.array([
    [1203, 832],
    [1440, 624],
    [1528, 658],
    [1506, 828]
], dtype=np.float32)

REAL_WIDTH = 10.0
REAL_HEIGHT = 40.0

TARGET_POLYGON = np.array([
    [0, REAL_HEIGHT],
    [0, 0],
    [REAL_WIDTH, 0],
    [REAL_WIDTH, REAL_HEIGHT]
], dtype=np.float32)

class ViewTransformer:
    def __init__(self, source: np.ndarray, target: np.ndarray):
        self.m = cv2.getPerspectiveTransform(source, target)

    def transform_points(self, points: np.ndarray) -> np.ndarray:
        if points.size == 0:
            return points
        reshaped = points.reshape(-1, 1, 2).astype(np.float32)
        transformed = cv2.perspectiveTransform(reshaped, self.m)
        return transformed.reshape(-1, 2)

model = YOLO("yolov8n.pt")
view_transformer = ViewTransformer(SOURCE_POLYGON, TARGET_POLYGON)

byte_track = sv.ByteTrack(frame_rate=30)
box_annotator = sv.BoxAnnotator(thickness=2)
label_annotator = sv.LabelAnnotator(text_scale=0.5, text_thickness=1)
trace_annotator = sv.TraceAnnotator(thickness=2, trace_length=30)

coordinates_history = defaultdict(lambda: deque(maxlen=30))
VEHICLE_CLASSES = [2, 3, 5, 7]

video_info = sv.VideoInfo.from_video_path(VIDEO_SOURCE)
BEV_WIDTH = 400
BEV_HEIGHT = video_info.height

# ابعاد فریم ترکیبی
target_video_info = sv.VideoInfo(
    width=video_info.width + BEV_WIDTH,
    height=video_info.height,
    fps=video_info.fps,
    total_frames=video_info.total_frames
)

frame_generator = sv.get_video_frames_generator(VIDEO_SOURCE)

print("پردازش ویدیو و تولید خروجی استاندارد...")

with sv.VideoSink(target_path=VIDEO_TARGET, video_info=target_video_info) as sink:
    for frame in frame_generator:
        results = model(frame, classes=VEHICLE_CLASSES, verbose=False)[0]
        detections = sv.Detections.from_ultralytics(results)
        detections = byte_track.update_with_detections(detections)

        bottom_center_points = detections.get_anchors_coordinates(sv.Position.BOTTOM_CENTER)
        transformed_points = view_transformer.transform_points(bottom_center_points)

        labels = []
        bev_canvas = np.zeros((BEV_HEIGHT, BEV_WIDTH, 3), dtype=np.uint8)

        # گرید پس‌زمینه
        for y in range(0, BEV_HEIGHT, 80):
            cv2.line(bev_canvas, (0, y), (BEV_WIDTH, y), (40, 40, 40), 1)
        for x in range(0, BEV_WIDTH, 80):
            cv2.line(bev_canvas, (x, 0), (x, BEV_HEIGHT), (40, 40, 40), 1)

        for tracker_id, [real_x, real_y] in zip(detections.tracker_id, transformed_points):
            coordinates_history[tracker_id].append((real_x, real_y))

            if len(coordinates_history[tracker_id]) >= 10:
                hist = coordinates_history[tracker_id]
                dist_meters = np.linalg.norm(np.array(hist[-1]) - np.array(hist[0]))
                time_seconds = len(hist) / video_info.fps
                speed_kmh = (dist_meters / time_seconds) * 3.6
                labels.append(f"#{tracker_id} | {int(speed_kmh)} km/h")
            else:
                labels.append(f"#{tracker_id} | Calculating...")

            bev_x = int(np.clip((real_x / REAL_WIDTH) * (BEV_WIDTH - 60) + 30, 0, BEV_WIDTH - 1))
            bev_y = int(np.clip((real_y / REAL_HEIGHT) * (BEV_HEIGHT - 100) + 50, 0, BEV_HEIGHT - 1))
            cv2.circle(bev_canvas, (bev_x, bev_y), 7, (0, 255, 255), -1)
            cv2.putText(bev_canvas, f"ID:{tracker_id}", (bev_x + 10, bev_y), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)

        annotated_frame = frame.copy()
        annotated_frame = trace_annotator.annotate(scene=annotated_frame, detections=detections)
        annotated_frame = box_annotator.annotate(scene=annotated_frame, detections=detections)
        annotated_frame = label_annotator.annotate(scene=annotated_frame, detections=detections, labels=labels)

        cv2.putText(bev_canvas, "Bird's-Eye View (Top-Down)", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        split_screen = np.hstack((annotated_frame, bev_canvas))

        sink.write_frame(split_screen)

print(f"\nذخیره نهایی با موفقیت انجام شد: {VIDEO_TARGET}")