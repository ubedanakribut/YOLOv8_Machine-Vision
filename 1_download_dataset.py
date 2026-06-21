"""
1_download_dataset.py
Download dataset 'eas_ubed_yolo' dari Roboflow.

Jalankan file ini PERTAMA KALI saja, sekali, untuk menarik dataset
ke folder lokal sebelum training.
"""

from roboflow import Roboflow

API_KEY = os.environ.get("ROBOFLOW_API_KEY", "MASUKKAN_API_KEY_DISINI")
WORKSPACE = "ubedanakributs-workspace"
PROJECT = "eas_ubed_yolo"
VERSION = 1

rf = Roboflow(api_key=API_KEY)
project = rf.workspace(WORKSPACE).project(PROJECT)
version = project.version(VERSION)
dataset = version.download("yolov8")

print(f"\nDataset berhasil didownload ke folder: {dataset.location}")
print("Lanjut jalankan: python 2_train_yolo.py")
