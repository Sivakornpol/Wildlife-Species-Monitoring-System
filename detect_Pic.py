from ultralytics import YOLO
import cv2
from tkinter import filedialog

model1 = YOLO('runs/detect/Model1Fix/weights/best.pt')
model2 = YOLO('runs/detect/Model2Fix/weights/best.pt')
model3 = YOLO('runs/detect/Model3/weights/best.pt')

models = [model1, model2, model3]


def detectPic():

    file_paths = filedialog.askopenfilenames(
        title="เลือกไฟล์ภาพ",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if not file_paths:
        return

    for file_path in file_paths:

        frame = cv2.imread(file_path)

        detected_labels = []

        for model in models:

            results = model.predict(frame, conf=0.50, device=0, verbose=False)
            result = results[0]

            if result.boxes is None:
                continue

            boxes = result.boxes.xyxy.cpu()
            class_ids = result.boxes.cls.cpu().tolist()
            confs = result.boxes.conf.cpu().tolist()
            names = model.names

            for box, cls_id, conf in zip(boxes, class_ids, confs):

                label = f"{names[int(cls_id)]} {conf:.2f}"
                detected_labels.append(label)

                x1, y1, x2, y2 = map(int, box)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

        h, w = frame.shape[:2]

        corners = [
            (20, 40),
            (w - 300, 40),
            (20, h - 20),
            (w - 300, h - 20)
        ]

        for i, label in enumerate(detected_labels[:4]):
            x, y = corners[i]

            cv2.putText(frame,
                        label,
                        (x, y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 255),
                        2)

        # -------------------
        # Resize เป็น 1024x720
        # -------------------
        frame_resized = cv2.resize(frame, (1024, 720))

        cv2.imshow("ตรวจจับผ่านภาพ", frame_resized)
        cv2.waitKey(0)

    cv2.destroyAllWindows()
