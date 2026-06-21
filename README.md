# EAS YOLO - Deteksi blangket, p3k, susu whey

Project deteksi objek real-time untuk EAS Machine Vision (Teknik Otomasi PPNS).

## Setup (sekali saja)

1. Buka folder ini di VSCode.
2. (Opsional tapi disarankan) Buat virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate      # Windows
   ```
3. Install semua dependency:
   ```
   pip install -r requirements.txt
   ```

## Urutan Menjalankan

Jalankan berurutan dari nomor 1:

### 1. Download dataset dari Roboflow
```
python 1_download_dataset.py
```
Ini akan membuat folder baru seperti `eas_ubed_yolo-1/` berisi gambar + label.

### 2. Training model
```
python 2_train_yolo.py
```
Proses ini bisa lama (tergantung CPU/GPU, bisa puluhan menit - beberapa jam).
Hasil model tersimpan di:
```
runs/detect/eas_yolo_train/weights/best.pt
```

**Copy file `best.pt`** dari folder tersebut ke folder utama project ini (sejajar dengan file `.py`).

### 3. Live Detection dengan kamera
```
python 3_live_detection.py
```
Jendela kamera akan terbuka dan langsung mendeteksi 3 kelas objek. Tekan **q** untuk keluar.

## Catatan

- Kalau laptop tidak ada GPU, training tetap bisa jalan di CPU tapi lebih lambat. Kalau mau lebih cepat, bisa training di Google Colab (gratis ada GPU), lalu download `best.pt` dari Colab ke folder ini.
- Kalau kamera tidak terbuka, coba ubah `CAMERA_INDEX` di `3_live_detection.py` dari `0` ke `1`.
- **Jangan upload API key Roboflow ke repo publik** (GitHub dll). Kalau perlu publish, pindahkan API key ke environment variable.
