"""
2_train_yolo.py
Training model YOLOv8 menggunakan dataset yang sudah didownload.

Jalankan SETELAH 1_download_dataset.py selesai.
"""

import glob
from ultralytics import YOLO

# Cari otomatis folder dataset hasil download (misal: "eas_ubed_yolo-1")
dataset_folders = glob.glob("eas_ubed_yolo-*")
if not dataset_folders:
    raise FileNotFoundError(
        "Folder dataset tidak ditemukan. Jalankan dulu 1_download_dataset.py"
    )

DATA_YAML = f"{dataset_folders[0]}/data.yaml"
print(f"Menggunakan dataset: {DATA_YAML}")

# Mulai dari model pretrained nano (ringan, cepat, cocok untuk laptop/CPU)
model = YOLO("yolov8n.pt")

results = model.train(
    data=DATA_YAML,
    epochs=100,
    imgsz=640,
    batch=16,
    name="eas_yolo_train",
    patience=20,   # auto-stop jika tidak ada peningkatan selama 20 epoch
)

print("\nTraining selesai!")
print("Model terbaik tersimpan di: runs/detect/eas_yolo_train/weights/best.pt")
print("Copy file best.pt itu ke folder project ini, lalu jalankan 3_live_detection.py")
