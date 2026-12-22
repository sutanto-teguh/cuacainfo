# 🌤️ Prakiraan Cuaca BMKG - Kecamatan Rungkut, Surabaya

Aplikasi **GUI Desktop berbasis Python (Tkinter)** yang menampilkan data prakiraan cuaca resmi secara *real-time* dari **Web Service Publik BMKG** untuk seluruh kelurahan di **Kecamatan Rungkut, Kota Surabaya, Jawa Timur**.

Dibuat oleh **Tantosu Teguh**.

---

## ✨ Fitur Utama

- **Data Resmi BMKG**: Mengambil data langsung dari endpoint JSON resmi `api.bmkg.go.id` tanpa kendala CORS.
- **Dukungan 6 Kelurahan di Kec. Rungkut**:
  - Kali Rungkut (`35.78.03.1001`)
  - Rungkut Kidul (`35.78.03.1002`)
  - Medokan Ayu (`35.78.03.1003`)
  - Wonorejo (`35.78.03.1004`)
  - Penjaringan Sari (`35.78.03.1005`)
  - Kedung Baruk (`35.78.03.1006`)
- **Tampilan Kondisi Terdekat**: Menampilkan lokasi, kondisi cuaca, suhu ($^\circ\text{C}$), kelembapan (%), kecepatan & arah angin dalam Bahasa Indonesia, serta waktu prakiraan.
- **Tabel Prakiraan Per 3 Jam**: Daftar lengkap jadwal prakiraan cuaca yang mudah dibaca.
- **Antarmuka Responsif (*Multi-threading*)**: Pengambilan data berjalan di *background thread* sehingga jendela aplikasi tidak *freeze* saat memuat data.
- **Siap Dikemas ke `.exe`**: Dilengkapi skrip otomatis (`build_exe.bat`) untuk membuat file executable Windows tanpa perlu instalasi Python di komputer pengguna.
<img width="825" height="590" alt="cuacarungkut" src="https://github.com/user-attachments/assets/3a81f25a-1193-440b-bab8-66af575613db" />

---

## 📁 Struktur Proyek

```text
.
├── src/cuacagui.py   # Source code utama aplikasi GUI Python
├── buatexe.bat             # Skrip otomatis build EXE untuk Windows
└── README.md                 # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan (Python)

### 1. Prasyarat
- Python 3.8 atau lebih baru
- Koneksi internet aktif

### 2. Instalasi Dependensi
Pastikan pustaka `requests` sudah terinstal:
```bash
pip install requests
```
*(Pustaka `tkinter`, `threading`, dan `datetime` sudah menjadi bawaan standar Python.)*

### 3. Jalankan Aplikasi
```bash
python prakiraan_cuaca_bmkg.py
```

---

## 📦 Cara Membuat File `.exe` (Windows)

Agar aplikasi dapat dijalankan langsung dengan klik dua kali di Microsoft Windows tanpa membuka terminal:

1. Pastikan file `cuaca.py` dan `build_exe.bat` berada dalam **satu folder yang sama**.
2. Klik dua kali file **`build_exe.bat`**.
3. Tunggu proses instalasi *PyInstaller* dan kompilasi selesai.
4. File **`PrakiraanCuacaRungkut.exe`** akan tersedia di dalam folder `dist/`.

---

## 🌐 Sumber Data

Data prakiraan cuaca bersumber dari **Badan Meteorologi, Klimatologi, dan Geofisika (BMKG)** melalui [API Publik Data BMKG](https://data.bmkg.go.id/).

---

## 👨‍💻 Author

**Tantosu Teguh**
*Dosen | Digital Product Creator | Coding 4 Kids Trainer*

* **Threads**: [@kiai.teknologi](https://www.threads.com/@kiai.teknologi)
* **Toko Digital**:
  * [utas.me/teguhsutanto](https://utas.me/teguhsutanto)
  * [lynk.id/alima](https://lynk.id/alima)


---

## 📄 Lisensi

Proyek ini bebas digunakan untuk keperluan belajar dan pengembangan pribadi dengan tetap mencantumkan atribusi kepada **BMKG** sebagai sumber data.
