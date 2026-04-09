from ultralytics import YOLO
import cv2
from tkinter import filedialog

model1 = YOLO('runs/detect/Model1Fix/weights/best.pt')
model2 = YOLO('runs/detect/Model2Fix/weights/best.pt')
model3 = YOLO('runs/detect/Model3/weights/best.pt')

models = [model1, model2, model3]

def detectVDO():

    file_path = filedialog.askopenfilename(
        title="เลือกไฟล์วิดีโอ",
        filetypes=[("Video Files", "*.mp4 *.avi *.mov")]
    )

    if not file_path:
        return

    cap = cv2.VideoCapture(file_path)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results_all = []
        for model in [model1, model2, model3]:
            r = model.predict(frame, conf=0.9, device=0, verbose=False)
            results_all.append((model.names, r[0]))

        best_conf = 0
        best_box = None
        best_label = ""

        for names, result in results_all:

            if result.boxes is None:
                continue

            boxes = result.boxes.xyxy.cpu()
            class_ids = result.boxes.cls.cpu().tolist()
            confs = result.boxes.conf.cpu().tolist()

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

        cv2.imshow("ตรวจจับผ่านวิดีโอ", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()