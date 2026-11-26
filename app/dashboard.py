import streamlit as st
import pandas as pd
import requests
from pathlib import Path

# Menentukan folder utama proyek secara fleksibel
BASE_DIR = Path(__file__).resolve().parent.parent

# Lokasi dataset
DATA_PATH = BASE_DIR / "data" / "processed" / "03_feature_engineering.csv"

# Alamat API
API_URL = "http://127.0.0.1:8000/predict"

# Fitur yang digunakan model
FEATURE_COLUMNS = [
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "wind_speed_10m",
    "cloud_cover",
    "surface_pressure",
    "hour",
    "day_of_week",
    "month",
    "temperature_lag_1h",
    "temp_delta_from_lag",
    "temp_rolling_mean_3h",
    "humidity_wind_interaction",
    "hour_sin",
    "hour_cos",
    "is_night",
    "is_wet_hour",
    "humidity_category"
]

# Pengaturan halaman
st.set_page_config(
    page_title="Prediksi Suhu Balige",
    page_icon="🌡️",
    layout="wide"
)

# Judul dashboard
st.title("🌡️ Prediksi Suhu Balige")
st.write(
    "Dashboard untuk memprediksi suhu satu jam berikutnya "
    "menggunakan model Random Forest."
)

st.markdown("---")

# Membaca dataset
def load_data():
    data = pd.read_csv(DATA_PATH, sep=None, engine="python")
    data["time"] = pd.to_datetime(data["time"], errors="coerce")
    data = data.dropna(subset=["time"])
    return data

try:
    df = load_data()

    # Memilih tanggal
    daftar_tanggal = sorted(df["time"].dt.date.unique())

    st.subheader("Pilih Waktu Pengamatan")

    tanggal_pilihan = st.selectbox(
        "Tanggal",
        daftar_tanggal
    )

    # Mengambil data sesuai tanggal
    data_tanggal = df[df["time"].dt.date == tanggal_pilihan]

    daftar_jam = sorted(
        data_tanggal["time"].dt.strftime("%H:%M").unique()
    )

    jam_pilihan = st.selectbox(
        "Jam Pengamatan",
        daftar_jam
    )

    # Mengambil satu baris data sesuai tanggal dan jam
    baris = data_tanggal[
        data_tanggal["time"].dt.strftime("%H:%M") == jam_pilihan
    ].iloc[0]

    st.markdown("---")

    # Menampilkan informasi cuaca
    st.subheader("Informasi Cuaca")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Suhu Saat Ini",
        f"{baris['temperature_2m']:.2f} °C"
    )

    col2.metric(
        "Kelembapan",
        f"{baris['relative_humidity_2m']:.2f} %"
    )

    col3.metric(
        "Kecepatan Angin",
        f"{baris['wind_speed_10m']:.2f} km/jam"
    )

    st.write(
        f"**Waktu pengamatan:** "
        f"{baris['time'].strftime('%d-%m-%Y %H:%M')}"
    )

    st.markdown("---")

    # Tombol prediksi
    st.subheader("Hasil Prediksi")

    if st.button("Prediksi Suhu 1 Jam Berikutnya", type="primary"):

        # Menyiapkan 18 fitur untuk API
        input_data = baris[FEATURE_COLUMNS].to_dict()

        # Mengubah nilai agar dapat dikirim sebagai JSON
        payload = {}

        for kolom, nilai in input_data.items():
            if kolom == "humidity_category":
                payload[kolom] = str(nilai)
            else:
                payload[kolom] = float(nilai)

        try:
            response = requests.post(
                API_URL,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            hasil = response.json()

            suhu_prediksi = hasil["predicted_temperature"]

            # Menampilkan waktu prediksi
            waktu_prediksi = baris["time"] + pd.Timedelta(hours=1)

            col1, col2 = st.columns(2)

            col1.metric(
                "Prediksi Suhu",
                f"{suhu_prediksi:.2f} °C"
            )

            col2.metric(
                "Waktu Prediksi",
                waktu_prediksi.strftime("%d-%m-%Y %H:%M")
            )

            # Membandingkan dengan suhu aktual
            suhu_aktual = baris["target_temperature_next_1h"]

            if pd.notna(suhu_aktual):
                st.write("### Perbandingan dengan Suhu Aktual")

                col3, col4 = st.columns(2)

                col3.metric(
                    "Suhu Aktual",
                    f"{suhu_aktual:.2f} °C"
                )

                selisih = abs(suhu_prediksi - float(suhu_aktual))

                col4.metric(
                    "Selisih Prediksi",
                    f"{selisih:.2f} °C"
                )

            st.success("Prediksi berhasil dilakukan!")

        except requests.exceptions.ConnectionError:
            st.error(
                "Tidak dapat terhubung ke API. "
                "Pastikan FastAPI sudah berjalan di port 8000."
            )

        except requests.exceptions.RequestException as error:
            st.error(f"Terjadi kesalahan saat meminta prediksi: {error}")

except Exception as error:
    st.error(f"Dashboard gagal memuat data: {error}")
