"""
test_camera_index.py
Script untuk mengetes kamera index berapa yang terhubung ke iVCam.

Jalankan: python test_camera_index.py
Akan muncul beberapa jendela kamera (satu per index yang aktif).
Lihat preview-nya, kamera mana yang menampilkan gambar dari HP (iVCam),
catat nomor index yang ditampilkan di judul jendelanya.
Tekan 'q' di tiap jendela untuk lanjut ke index berikutnya.
"""

import cv2

print("Mencari kamera yang tersedia (index 0 - 4)...\n")

for index in range(5):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        print(f"Index {index}: tidak tersedia")
        cap.release()
        continue

    ret, frame = cap.read()
    if not ret:
        print(f"Index {index}: terdeteksi tapi gagal membaca frame")
        cap.release()
        continue

    print(f"Index {index}: AKTIF - menampilkan preview, tekan 'q' untuk lanjut")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow(f"Kamera Index {index} - tekan q untuk lanjut", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

print("\nSelesai. Catat index mana yang menampilkan gambar dari HP (iVCam).")
