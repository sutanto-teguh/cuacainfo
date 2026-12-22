import requests

def get_cuaca_bmkg(adm4_code="35.78.03.1001"):
    """
    Mengambil data prakiraan cuaca langsung dari API resmi BMKG.
    Tidak terkena pembatasan CORS karena dijalankan melalui Python.
    Kode default: 35.78.03.1001 (Kel. Kali Rungkut, Kec. Rungkut, Surabaya)
    """
    url = f"https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4={adm4_code}"
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; BMKGWeatherClient/1.0)",
        "Accept": "application/json"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        json_data = response.json()

        entry = json_data["data"][0]
        lokasi = entry["lokasi"]
        print(f"=== Prakiraan Cuaca BMKG ===")
        print(f"Lokasi: {lokasi['desa']}, Kec. {lokasi['kecamatan']}, {lokasi['kotkab']}\n")

        # Menampilkan 5 jadwal prakiraan terdekat (per 3 jam)
        cuaca_list = [item for hari in entry["cuaca"] for item in hari]
        for item in cuaca_list[:5]:
            waktu = item.get("local_datetime", "-")
            suhu = item.get("t", "-")
            lembap = item.get("hu", "-")
            deskripsi = item.get("weather_desc", "-")
            angin = item.get("ws", "-")
            arah = item.get("wd", "-")
            print(f"[{waktu}] {deskripsi} | Suhu: {suhu}°C | Kelembapan: {lembap}% | Angin: {angin} km/j ({arah})")

    except requests.exceptions.RequestException as e:
        print(f"Gagal mengambil data dari BMKG: {e}")

if __name__ == "__main__":
    # Pastikan sudah install requests: pip install requests
    get_cuaca_bmkg("35.78.03.1001")
