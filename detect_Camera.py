from ultralytics import YOLO
import cv2
import time

model1 = YOLO('runs/detect/Model1Fix/weights/best.pt')
model2 = YOLO('runs/detect/Model2Fix/weights/best.pt')
model3 = YOLO('runs/detect/Model3/weights/best.pt')

models = [model1, model2, model3]


def detectCamera(camera_index=0):

    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        print("ไม่สามารถเปิดกล้องได้")
        return

    prev_frame_time = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        start_time = time.time()

        best_conf = 0
        best_box = None
        best_label = ""

        for model in models:

            results = model.predict(frame, conf=0.9, device=0, verbose=False)
            result = results[0]

            if result.boxes is None:
                continue

            boxes = result.boxes.xyxy.cpu()
            class_ids = result.boxes.cls.cpu().tolist()
            confs = result.boxes.conf.cpu().tolist()
            names = model.names

            for box, cls_id, conf in zip(boxes, class_ids, confs):

                if conf > best_conf:
                    best_conf = conf
                    best_box = box
                    best_label = f"{names[int(cls_id)]} {conf:.2f}"

        if best_box is not None:
            x1, y1, x2, y2 = map(int, best_box)

            cv2.rectangle(frame, (x1, y1), (x2, y2),
                          (0, 255, 0), 3)

            cv2.putText(frame, best_label,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 255),
                        2)

        # ===== FPS =====
        new_frame_time = time.time()
        fps = 1 / (new_frame_time - prev_frame_time) if prev_frame_time else 0
        prev_frame_time = new_frame_time

        latency = (time.time() - start_time) * 1000

        cv2.putText(frame, f"FPS: {int(fps)}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        cv2.putText(frame, f"Latency: {latency:.2f} ms", (20, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        cv2.imshow("ตรวจจับผ่านกล้อง", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()