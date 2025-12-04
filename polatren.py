import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd



st.write("Kelompok 19")
st.markdown("""
-   Muhammad Saputra Adi Firmansyah - 0110222105
-   Muhammad Daffa Shafwan - 0110222275
-   Dewi Nuraini - 0110122122
""")
# -------------------------------
# Data jumlah mahasiswa per jurusan selama 5 tahun
# -------------------------------
data = {
    'Tahun': ['2019', '2020', '2021', '2022', '2023'],
    'Ilmu Komputer': [100, 110, 120, 130, 140],
    'Sistem Informasi': [120, 125, 135, 145, 160],
    'Teknik Informatika': [95, 98, 105, 108, 150],
    'Data Science': [70, 75, 80, 85, 90]
}

# Membuat DataFrame
df = pd.DataFrame(data)

# -------------------------------
# Streamlit App
# -------------------------------
st.title("Visualisasi Tren Jumlah Mahasiswa Memilih Jurusan Komputer (5 Tahun Terakhir)")

# Filter tahun
filter_tahun = st.multiselect("Pilih Tahun:", df['Tahun'], default=df['Tahun'])

# Filter jurusan
jurusan_list = ['Ilmu Komputer', 'Sistem Informasi', 'Teknik Informatika', 'Data Science']
filter_jurusan = st.multiselect("Pilih Jurusan:", jurusan_list, default=jurusan_list)

# -------------------------------
# Filter DataFrame berdasarkan input pengguna
# -------------------------------
filtered_data = df[df['Tahun'].isin(filter_tahun)][['Tahun'] + filter_jurusan]

# Tampilkan tabel data
st.subheader("Data Jumlah Mahasiswa")
st.dataframe(filtered_data)

# -------------------------------
# Membuat Bar Chart
# -------------------------------
st.subheader("Bar Chart dengan Filter")

fig, ax = plt.subplots(figsize=(10, 6))

x = range(len(filtered_data['Tahun']))
width = 0.2

# Render bar untuk setiap jurusan
for i, jur in enumerate(filter_jurusan):
    ax.bar([p + i * width for p in x], filtered_data[jur], width, label=jur)

# Pengaturan chart
ax.set_title("Jumlah Mahasiswa per Jurusan (Berdasarkan Filter)")
ax.set_xlabel("Tahun")
ax.set_ylabel("Jumlah Mahasiswa")
ax.set_xticks([p + width * (len(filter_jurusan) / 2) for p in x])
ax.set_xticklabels(filtered_data['Tahun'])
ax.legend()

# Tampilkan di Streamlit
st.pyplot(fig)
