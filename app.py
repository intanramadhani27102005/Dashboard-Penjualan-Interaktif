import streamlit as st
import pandas as pd
import altair as alt

# =======================
#        CUSTOM CSS PREMIUM
# =======================
css = """
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;800&display=swap');

body {
    background: linear-gradient(135deg, #0d0d0f, #1a1a1d, #232326);
    color: #ffffff;
    font-family: 'Poppins', sans-serif;
}

/* MAIN CONTAINER */
.main-container {
    padding: 20px !important;
}

/* HEADER TITLE */
h1 {
    text-align: center;
    font-size: 42px !important;
    font-weight: 800;
    color: #FFD86F;
    letter-spacing: 1px;
    text-shadow: 0px 0px 10px rgba(255, 216, 111, 0.7);
    margin-bottom: 5px;
}

/* SUBHEADERS */
h2, h3, h4 {
    color: #FFEF9F;
    font-weight: 600;
    margin-top: 20px !important;
}

/* CARD EFFECT */
.stDataFrame, .css-1d391kg, .css-12oz5g7 {
    background: rgba(255, 255, 255, 0.06) !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
    backdrop-filter: blur(14px) !important;
    border-radius: 18px !important;
    padding: 20px !important;
    box-shadow: 0px 0px 25px rgba(255, 216, 111, 0.15) !important;
    transition: 0.3s ease;
}

.stDataFrame:hover, .css-1d391kg:hover, .css-12oz5g7:hover {
    box-shadow: 0px 0px 35px rgba(255, 216, 111, 0.3) !important;
}

/* BUTTON PREMIUM */
.stButton>button {
    background: linear-gradient(135deg, #FFD86F, #FFAE42);
    color: black;
    font-weight: 600;
    border-radius: 12px;
    padding: 12px 22px;
    border: none;
    transition: 0.2s;
}
.stButton>button:hover {
    transform: scale(1.07);
    box-shadow: 0px 0px 14px rgba(255, 200, 80, 0.8);
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.05) !important;
    backdrop-filter: blur(20px) !important;
    border-right: 1px solid rgba(255,255,255,0.1);
}

.sidebar-title {
    font-size: 24px;
    font-weight: 700;
    color: #FFD86F;
    text-align: center;
    margin-bottom: 10px;
}

/* FOOTER */
.footer-text {
    text-align: center;
    padding: 15px;
    margin-top: 40px;
    font-size: 14px;
    opacity: 0.7;
}

</style>
"""

st.markdown(css, unsafe_allow_html=True)

# =======================
#        SIDEBAR MENU
# =======================
st.sidebar.markdown("<div class='sidebar-title'>✨ MENU</div>", unsafe_allow_html=True)
st.sidebar.info("Unggah file CSV untuk melihat dashboard.")

# =======================
#        TITLE
# =======================
st.title("📊 Dashboard Penjualan Interaktif Premium")

st.write("""<p style='text-align:center;font-size:18px;opacity:0.8;'>
Aplikasi visual analisis penjualan dengan desain modern, interaktif, dan elegan.
</p>""", unsafe_allow_html=True)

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
    st.dataframe(df, use_container_width=True)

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
    st.subheader("📈 Grafik Penjualan Interaktif (Line Chart)")

    if numeric_cols and date_cols:
        line_chart = (
            alt.Chart(df)
            .mark_line(point=True)
            .encode(
                x=alt.X(date_col, title="Tanggal"),
                y=alt.Y(value_col, title="Nilai Penjualan"),
                tooltip=[date_col, value_col]
            )
            .interactive()
            .properties(width="container", height=380)
        )
        st.altair_chart(line_chart, use_container_width=True)

    # =======================
    #       BAR CHART
    # =======================
    st.subheader("📊 Grafik Bar Penjualan")

    bar_col = st.selectbox("Pilih Kolom Bar Chart", numeric_cols)

    bar_chart = (
        alt.Chart(df)
        .mark_bar()
        .encode(
            x=alt.X(date_col, title="Tanggal"),
            y=alt.Y(bar_col, title="Nilai"),
            tooltip=[date_col, bar_col],
            color=alt.value("#FFD86F")
        )
        .properties(width="container", height=380)
    )
    st.altair_chart(bar_chart, use_container_width=True)

    # =======================
    #       METRICS
    # =======================
    st.subheader("📌 Ringkasan Penjualan")

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Penjualan", f"{df[numeric_cols].sum()[0]:,.0f}")
    col2.metric("📉 Rata-rata", f"{df[numeric_cols].mean()[0]:,.0f}")
    col3.metric("📦 Jumlah Data", len(df))

else:
    st.info("Silakan upload file CSV untuk memulai dashboard.")

# =======================
#        FOOTER
# =======================
st.markdown(
    "<div class='footer-text'>✨ Dashboard by Intan x Streamlit • 2025</div>",
    unsafe_allow_html=True
)
