import streamlit as st
import pandas as pd
import altair as alt

# Judul aplikasi
st.title("Dashboard Penjualan Interaktif")

# Upload data
uploaded_file = st.file_uploader("Upload file CSV penjualan", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Preview Data")
    st.dataframe(df)

    # Pilih kolom tanggal dan angka
    kolom_tanggal = st.selectbox("Pilih kolom tanggal", df.columns)
    kolom_nilai = st.selectbox("Pilih kolom nilai penjualan", df.columns)

    # Konversi tanggal
    df[kolom_tanggal] = pd.to_datetime(df[kolom_tanggal], errors='coerce')
    df = df.dropna(subset=[kolom_tanggal])

    # Grafik garis
    st.subheader("Grafik Penjualan")
    chart = alt.Chart(df).mark_line().encode(
        x=kolom_tanggal,
        y=kolom_nilai,
        tooltip=list(df.columns)
    ).interactive()
    st.altair_chart(chart, use_container_width=True)

    # Statistik sederhana
    st.subheader("Statistik Penjualan")
    st.write("Total Penjualan:", df[kolom_nilai].sum())
    st.write("Rata-rata Penjualan:", df[kolom_nilai].mean())
    st.write("Penjualan Tertinggi:", df[kolom_nilai].max())
    st.write("Penjualan Terendah:", df[kolom_nilai].min())