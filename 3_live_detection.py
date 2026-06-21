"""
3_live_detection.py
Deteksi real-time 3 objek (blangket, p3k, susu whey) menggunakan kamera laptop.

Jalankan SETELAH training selesai dan best.pt sudah ada di folder ini.
Tekan 'q' untuk keluar dari jendela kamera.
"""

import os
import cv2
from ultralytics import YOLO

# ====== KONFIGURASI ======
MODEL_PATH = "runs\\detect\\yolo_3objek-4\\weights\\best.pt"     # pastikan file ini ada di folder yang sama
CAMERA_INDEX = 2           
CONFIDENCE_THRESHOLD = 0.5  # ambang batas keyakinan deteksi (0.0 - 1.0)
DISPLAY_WIDTH = 1920   # lebar jendela tampilan (px), bisa diubah sesukamu
DISPLAY_HEIGHT = 1080   # tinggi jendela tampilan (px)

def main():
    if not os.path.exists(MODEL_PATH):
        print(f"Error: '{MODEL_PATH}' tidak ditemukan di folder ini.")
        print("Copy dulu file best.pt hasil training (runs/detect/eas_yolo_train/weights/best.pt) ke sini.")
        return

    model = YOLO(MODEL_PATH)
    print("Model berhasil dimuat. Kelas yang dideteksi:", model.names)

    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("Error: Kamera tidak dapat diakses. Coba ganti CAMERA_INDEX (misal jadi 1).")
        return

    print("Kamera aktif. Tekan 'q' untuk keluar.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Gagal membaca frame dari kamera.")
            break

        results = model.predict(
            source=frame,
            conf=CONFIDENCE_THRESHOLD,
            verbose=False
        )

        annotated_frame = results[0].plot()

        # Tampilkan jumlah objek terdeteksi per kelas
        detected = results[0].boxes
        if detected is not None and len(detected) > 0:
            counts = {}
            for cls_id in detected.cls.tolist():
                name = model.names[int(cls_id)]
                counts[name] = counts.get(name, 0) + 1
            text = " | ".join([f"{k}: {v}" for k, v in counts.items()])
            cv2.putText(
                annotated_frame, text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2
            )

        annotated_frame = cv2.resize(annotated_frame, (DISPLAY_WIDTH, DISPLAY_HEIGHT))
        cv2.imshow("Deteksi Objek - EAS Machine Vision", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
