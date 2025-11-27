import streamlit as st
import pandas as pd
import altair as alt

# =======================
#        CUSTOM CSS
# =======================
css = """
<style>
body {
    background: linear-gradient(135deg, #0f0f0f, #2c2c2c);
    color: #ffffff;
    font-family: 'Poppins', sans-serif;
}

.block-container {
    padding-top: 2rem;
}

.css-1d391kg, .css-12oz5g7, .stDataFrame {
    background: rgba(255, 255, 255, 0.06) !important;
    backdrop-filter: blur(12px) !important;
    border-radius: 18px !important;
    padding: 25px !important;
    box-shadow: 0px 4px 18px rgba(0, 0, 0, 0.4) !important;
}

h1 {
    color: #ffce56;
    font-weight: 800;
    text-shadow: 2px 2px 10px rgba(255, 206, 86, 0.5);
}

.stButton>button {
    background: linear-gradient(135deg, #ffce56, #ff9f1c);
    color: black;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 20px;
    border: none;
    transition: 0.2s;
}
.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0px 4px 14px rgba(255, 206, 86, 0.7);
}

.sidebar .sidebar-content {
    background-color: #161616 !important;
}

.dataframe {
    color: white !important;
}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

# =======================
#        TITLE
# =======================
st.title("📊 Dashboard Penjualan Interaktif (Mewah & Elegan)")

st.write("Upload dataset penjualan kamu dalam bentuk **CSV**, dan dashboard akan otomatis dibuat dengan visual interaktif & filter lengkap.")

# =======================
#       UPLOAD FILE
# =======================
uploaded_file = st.file_uploader("📁 Upload File CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Convert date columns automatically
    for col in df.columns:
        try:
            df[col] = pd.to_datetime(df[col])
        except:
            pass

    st.subheader("📄 Preview Data")
    st.dataframe(df)

    # =======================
    #       FILTER AREA
    # =======================
    st.subheader("🔎 Filter Data")

    numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns.tolist()
    date_cols = df.select_dtypes(include=["datetime64[ns]"]).columns.tolist()

    # Filter tanggal
    if date_cols:
        date_col = st.selectbox("Pilih Kolom Tanggal", date_cols)

        min_date = df[date_col].min()
        max_date = df[date_col].max()

        selected_date = st.date_input("Rentang Tanggal", [min_date, max_date])

        df = df[(df[date_col] >= pd.to_datetime(selected_date[0])) &
                (df[date_col] <= pd.to_datetime(selected_date[1]))]

    # Filter kolom angka
    if numeric_cols:
        value_col = st.selectbox("Pilih Kolom Nilai Penjualan", numeric_cols)

    # =======================
    #     VISUALIZATION
    # =======================
    st.subheader("📈 Grafik Penjualan Interaktif")

    if numeric_cols and date_cols:
        # --- Line Chart ---
        line_chart = (
            alt.Chart(df)
            .mark_line(point=True)
            .encode(
                x=alt.X(date_col, title="Tanggal"),
                y=alt.Y(value_col, title="Nilai Penjualan"),
                tooltip=[date_col, value_col]
            )
            .interactive()
            .properties(width="container", height=400)
        )
        st.altair_chart(line_chart, use_container_width=True)

    # --- Bar Chart ---
    st.subheader("📊 Grafik Bar Penjualan")

    bar_col = st.selectbox("Pilih Kolom untuk Bar Chart", numeric_cols)

    bar_chart = (
        alt.Chart(df)
        .mark_bar()
        .encode(
            x=alt.X(date_col, title="Tanggal"),
            y=alt.Y(bar_col, title="Nilai"),
            tooltip=[date_col, bar_col],
            color=alt.value("#ffce56")
        )
        .properties(width="container", height=400)
    )
    st.altair_chart(bar_chart, use_container_width=True)

    # =======================
    #       METRICS
    # =======================
    st.subheader("📌 Ringkasan Penjualan")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Penjualan", f"{df[numeric_cols].sum()[0]:,.0f}")
    col2.metric("Rata-rata", f"{df[numeric_cols].mean()[0]:,.0f}")
    col3.metric("Jumlah Data", len(df))

else:
    st.info("Silakan upload file CSV terlebih dahulu untuk memulai dashboard.")
