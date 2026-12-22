import threading
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import requests

# Daftar kode wilayah (adm4) Kelurahan di Kecamatan Rungkut, Kota Surabaya
KELURAHAN_RUNGKUT = {
    "Kali Rungkut": "35.78.03.1001",
    "Rungkut Kidul": "35.78.03.1002",
    "Medokan Ayu": "35.78.03.1003",
    "Wonorejo": "35.78.03.1004",
    "Penjaringan Sari": "35.78.03.1005",
    "Kedung Baruk": "35.78.03.1006",
}

# Pemetaan arah angin ke Bahasa Indonesia
WIND_DIR_MAP = {
    "N": "Utara",
    "NE": "Timur Laut",
    "E": "Timur",
    "SE": "Tenggara",
    "S": "Selatan",
    "SW": "Barat Daya",
    "W": "Barat",
    "NW": "Barat Laut",
    "VARIABLE": "Berubah-ubah",
}


class BMKGWeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Prakiraan Cuaca BMKG - Kec. Rungkut, Surabaya")
        self.root.geometry("820x560")
        self.root.minsize(700, 480)
        self.root.configure(bg="#0f172a")

        self.selected_kelurahan = tk.StringVar(value="Kali Rungkut")
        self.status_var = tk.StringVar(value="Siap memuat data...")

        self._setup_styles()
        self._build_ui()

        # Muat data pertama kali secara otomatis
        self.load_weather_async()

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1e293b",
            foreground="#f8fafc",
            fieldbackground="#1e293b",
            rowheight=28,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#0284c7",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map("Treeview", background=[("selected", "#0369a1")])

        style.configure(
            "Primary.TButton",
            background="#0ea5e9",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
        )
        style.map("Primary.TButton", background=[("active", "#0284c7")])

    def _build_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#0284c7", padx=20, pady=14)
        header_frame.pack(fill="x")

        title_box = tk.Frame(header_frame, bg="#0284c7")
        title_box.pack(side="left")

        tk.Label(
            title_box,
            text="Prakiraan Cuaca Kecamatan Rungkut",
            font=("Segoe UI", 16, "bold"),
            bg="#0284c7",
            fg="white",
        ).pack(anchor="w")

        tk.Label(
            title_box,
            text="Kota Surabaya, Jawa Timur • Sumber: Web Service Resmi BMKG",
            font=("Segoe UI", 9),
            bg="#0284c7",
            fg="#e0f2fe",
        ).pack(anchor="w")

        # Kontrol Pemilihan Kelurahan & Refresh
        control_frame = tk.Frame(header_frame, bg="#0284c7")
        control_frame.pack(side="right")

        tk.Label(
            control_frame,
            text="Kelurahan:",
            font=("Segoe UI", 10, "bold"),
            bg="#0284c7",
            fg="white",
        ).pack(side="left", padx=(0, 6))

        self.combo_kelurahan = ttk.Combobox(
            control_frame,
            textvariable=self.selected_kelurahan,
            values=list(KELURAHAN_RUNGKUT.keys()),
            state="readonly",
            width=18,
            font=("Segoe UI", 10),
        )
        self.combo_kelurahan.pack(side="left", padx=(0, 10))
        self.combo_kelurahan.bind("<<ComboboxSelected>>", lambda e: self.load_weather_async())

        self.btn_refresh = ttk.Button(
            control_frame,
            text="Muat Ulang",
            style="Primary.TButton",
            command=self.load_weather_async,
        )
        self.btn_refresh.pack(side="left")

        # Kartu Kondisi Terdekat
        card_frame = tk.Frame(self.root, bg="#1e293b", padx=20, pady=16, bd=1, relief="solid")
        card_frame.pack(fill="x", padx=18, pady=(16, 10))

        left_card = tk.Frame(card_frame, bg="#1e293b")
        left_card.pack(side="left", fill="y")

        self.lbl_lokasi = tk.Label(
            left_card,
            text="-",
            font=("Segoe UI", 13, "bold"),
            bg="#1e293b",
            fg="#f8fafc",
        )
        self.lbl_lokasi.pack(anchor="w")

        self.lbl_deskripsi = tk.Label(
            left_card,
            text="Memuat kondisi cuaca...",
            font=("Segoe UI", 11),
            bg="#1e293b",
            fg="#7dd3fc",
        )
        self.lbl_deskripsi.pack(anchor="w", pady=(2, 6))

        self.lbl_suhu = tk.Label(
            left_card,
            text="--°C",
            font=("Segoe UI", 32, "bold"),
            bg="#1e293b",
            fg="#38bdf8",
        )
        self.lbl_suhu.pack(anchor="w")

        right_card = tk.Frame(card_frame, bg="#1e293b")
        right_card.pack(side="right", anchor="center")

        self.lbl_lembap = tk.Label(
            right_card,
            text="Kelembapan: --%",
            font=("Segoe UI", 11),
            bg="#1e293b",
            fg="#e2e8f0",
        )
        self.lbl_lembap.pack(anchor="e", pady=2)

        self.lbl_angin = tk.Label(
            right_card,
            text="Angin: -- km/j (-)",
            font=("Segoe UI", 11),
            bg="#1e293b",
            fg="#e2e8f0",
        )
        self.lbl_angin.pack(anchor="e", pady=2)

        self.lbl_waktu = tk.Label(
            right_card,
            text="Waktu Prakiraan: -",
            font=("Segoe UI", 10),
            bg="#1e293b",
            fg="#94a3b8",
        )
        self.lbl_waktu.pack(anchor="e", pady=(6, 0))

        # Label Judul Tabel
        table_title = tk.Label(
            self.root,
            text="Jadwal Prakiraan Cuaca Per 3 Jam",
            font=("Segoe UI", 11, "bold"),
            bg="#0f172a",
            fg="#f8fafc",
        )
        table_title.pack(anchor="w", padx=20, pady=(4, 4))

        # Tabel Prakiraan Cuaca
        table_frame = tk.Frame(self.root, bg="#0f172a")
        table_frame.pack(fill="both", expand=True, padx=18, pady=(0, 8))

        columns = ("waktu", "cuaca", "suhu", "lembap", "angin", "arah")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")

        self.tree.heading("waktu", text="Waktu Lokal (WIB)")
        self.tree.heading("cuaca", text="Kondisi Cuaca")
        self.tree.heading("suhu", text="Suhu")
        self.tree.heading("lembap", text="Kelembapan")
        self.tree.heading("angin", text="Kec. Angin")
        self.tree.heading("arah", text="Arah Angin")

        self.tree.column("waktu", width=165, anchor="center")
        self.tree.column("cuaca", width=170, anchor="w")
        self.tree.column("suhu", width=75, anchor="center")
        self.tree.column("lembap", width=95, anchor="center")
        self.tree.column("angin", width=100, anchor="center")
        self.tree.column("arah", width=110, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Status Bar
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            bg="#020617",
            fg="#94a3b8",
            anchor="w",
            padx=14,
            pady=5,
        )
        status_bar.pack(fill="x", side="bottom")

    def load_weather_async(self):
        """Menjalankan pengambilan data API BMKG di thread terpisah agar GUI tidak freeze."""
        kelurahan = self.selected_kelurahan.get()
        adm4_code = KELURAHAN_RUNGKUT.get(kelurahan, "35.78.03.1001")

        self.btn_refresh.config(state="disabled")
        self.status_var.set(f"Mengambil data BMKG untuk Kel. {kelurahan} ({adm4_code})...")

        thread = threading.Thread(target=self._fetch_weather_worker, args=(kelurahan, adm4_code), daemon=True)
        thread.start()

    def _fetch_weather_worker(self, kelurahan, adm4_code):
        url = f"https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4={adm4_code}"
        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; BMKGWeatherGUI/1.0)",
            "Accept": "application/json",
        }

        try:
            response = requests.get(url, headers=headers, timeout=12)
            response.raise_for_status()
            json_data = response.json()
            self.root.after(0, self._update_ui_success, json_data, kelurahan)
        except requests.exceptions.RequestException as e:
            self.root.after(0, self._update_ui_error, str(e))
        except Exception as e:
            self.root.after(0, self._update_ui_error, f"Kesalahan memproses data: {e}")

    def _update_ui_success(self, json_data, kelurahan):
        self.btn_refresh.config(state="normal")
        try:
            entry = json_data["data"][0]
            lokasi = entry["lokasi"]
            cuaca_list = [item for hari in entry["cuaca"] for item in hari]

            if not cuaca_list:
                raise ValueError("Data prakiraan cuaca kosong.")

            # Cari jadwal terdekat dari waktu sekarang
            now = datetime.now()
            closest = cuaca_list[0]
            min_diff = float("inf")
            for item in cuaca_list:
                dt_str = item.get("local_datetime", "")
                try:
                    dt_obj = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
                    diff = abs((dt_obj - now).total_seconds())
                    if diff < min_diff:
                        min_diff = diff
                        closest = item
                except ValueError:
                    continue

            # Update Kartu Kondisi Terdekat
            desa = lokasi.get("desa", kelurahan)
            kec = lokasi.get("kecamatan", "Rungkut")
            kotkab = lokasi.get("kotkab", "Surabaya")
            arah_id = WIND_DIR_MAP.get(str(closest.get("wd", "")).upper(), closest.get("wd", "-"))

            self.lbl_lokasi.config(text=f"{desa}, Kec. {kec}, {kotkab}")
            self.lbl_deskripsi.config(text=closest.get("weather_desc", "-"))
            self.lbl_suhu.config(text=f"{closest.get('t', '--')}°C")
            self.lbl_lembap.config(text=f"Kelembapan: {closest.get('hu', '--')}%")
            self.lbl_angin.config(text=f"Angin: {closest.get('ws', '--')} km/j ({arah_id})")
            self.lbl_waktu.config(text=f"Waktu Prakiraan: {closest.get('local_datetime', '-')} WIB")

            # Kosongkan dan isi ulang tabel
            for row in self.tree.get_children():
                self.tree.delete(row)

            for item in cuaca_list:
                wd_code = str(item.get("wd", "")).upper()
                wd_name = WIND_DIR_MAP.get(wd_code, item.get("wd", "-"))
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        item.get("local_datetime", "-"),
                        item.get("weather_desc", "-"),
                        f"{item.get('t', '-')}°C",
                        f"{item.get('hu', '-')}%",
                        f"{item.get('ws', '-')} km/j",
                        wd_name,
                    ),
                )

            waktu_ambil = datetime.now().strftime("%H:%M:%S")
            self.status_var.set(f"Data berhasil diperbarui pada {waktu_ambil} WIB • Total {len(cuaca_list)} jadwal prakiraan.")
        except Exception as e:
            self._update_ui_error(str(e))

    def _update_ui_error(self, error_msg):
        self.btn_refresh.config(state="normal")
        self.status_var.set("Gagal memuat data dari API BMKG.")
        messagebox.showerror("Gagal Mengambil Data", f"Tidak dapat menghubungi Web Service BMKG:\n{error_msg}")


if __name__ == "__main__":
    # Pastikan library requests sudah terinstal: pip install requests
    root = tk.Tk()
    app = BMKGWeatherApp(root)
    root.mainloop()