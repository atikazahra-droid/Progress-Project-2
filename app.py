import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# CONFIG
# --------------------------------------------------
st.set_page_config(page_title="Progress Report 2 – WebApp Premium", layout="wide")

# --------------------------------------------------
# CUSTOM CSS PREMIUM
# --------------------------------------------------
st.markdown("""
<style>
    .title-premium {
        font-size: 38px;
        font-weight: 800;
        color: #333;
    }
    .subtitle-premium {
        font-size: 22px;
        font-weight: 600;
        color: #555;
    }
    .premium-button {
        background-color: #ff5c5c;
        border-radius: 10px;
        padding: 14px;
        font-size: 18px;
        font-weight: bold;
        color: white;
        width: 100%;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PAGE: HOME
# --------------------------------------------------
def page_home():
    st.markdown('<div class="title-premium">📘 Aplikasi Web Kalkulus – PR2</div>',
                unsafe_allow_html=True)
    st.write("Aplikasi ini mencakup profil kelompok, turunan, plot fungsi, dan optimasi berbasis cerita.")


# --------------------------------------------------
# PAGE: PROFIL KELOMPOK
# --------------------------------------------------
def page_profil_kelompok():
    st.header("👥 Profil Kelompok")

    ketua = st.text_input("Nama Ketua Kelompok")

    st.subheader("Anggota Kelompok")
    jumlah = st.number_input(
        "Jumlah Anggota (termasuk ketua)",
        min_value=1, max_value=10, value=4
    )

    anggota_list = []
    for i in range(int(jumlah)):
        st.markdown(f"### Anggota {i+1}")
        nama = st.text_input(f"Nama Anggota {i+1}")
        kontribusi = st.text_area(f"Kontribusi Anggota {i+1}")
        foto = st.file_uploader(f"Upload Foto Anggota {i+1}", type=["jpg", "jpeg", "png"], key=f"foto{i}")

        anggota_list.append({"nama": nama, "kontribusi": kontribusi, "foto": foto})
        st.markdown("---")

    st.subheader("📌 Ringkasan")
    st.write(f"**Ketua Kelompok:** {ketua}")

    for anggota in anggota_list:
        if anggota["nama"].strip() != "":
            st.markdown(f"### {anggota['nama']}")
            st.write(f"- Kontribusi: {anggota['kontribusi']}")
            if anggota["foto"]:
                st.image(anggota["foto"], width=180)
            st.markdown("---")


# --------------------------------------------------
# PAGE: PLOT FUNGSI
# --------------------------------------------------
def page_plot():
    st.header("📈 Plot Fungsi")
    expr = st.text_input("Masukkan fungsi (contoh: x**2 + 3*x - 5)")
    x = sp.symbols('x')

    if expr:
        try:
            f = sp.sympify(expr)
            xs = np.linspace(-10, 10, 400)
            ys = [float(f.subs(x, val)) for val in xs]

            fig, ax = plt.subplots()
            ax.plot(xs, ys)
            ax.set_title(f"Plot dari f(x) = {expr}")
            st.pyplot(fig)
        except:
            st.error("Fungsi tidak valid!")


# --------------------------------------------------
# PAGE: TURUNAN
# --------------------------------------------------
def page_derivative():
    st.header("📐 Kalkulator Turunan")
    expr = st.text_input("Masukkan fungsi untuk diturunkan (contoh: x**3 + 2*x)")
    x = sp.symbols('x')

    if expr:
        try:
            f = sp.sympify(expr)
            f_prime = sp.diff(f, x)

            st.write("### Hasil Turunan:")
            st.latex(sp.latex(f_prime))

            xs = np.linspace(-10, 10, 400)
            ys = [float(f_prime.subs(x, val)) for val in xs]

            fig, ax = plt.subplots()
            ax.plot(xs, ys)
            ax.set_title("Plot Turunan f'(x)")
            st.pyplot(fig)
        except:
            st.error("Terjadi kesalahan dalam perhitungan.")


# --------------------------------------------------
# PAGE: OPTIMISASI PREMIUM
# --------------------------------------------------
def page_optimization():
    st.markdown('<div class="subtitle-premium">🎯 Solver Optimasi Dinamis Premium</div>',
                unsafe_allow_html=True)

    problem = st.text_area("Masukkan soal cerita optimasi:")
    st.markdown('<div class="premium-button">ANALISIS & SOLUSI PREMIUM</div>',
                unsafe_allow_html=True)

    if problem.strip() != "":
        st.write("🔍 Sistem sedang menganalisis soal...")
        st.info("⏳ Solver otomatis akan ditambahkan setelah UI final.")


# --------------------------------------------------
# PAGE: SOAL TERSIMPAN
# --------------------------------------------------
def page_soal():
    st.header("📦 Soal Tersimpan")
    st.write("Fitur database soal akan ditambahkan nanti.")


# --------------------------------------------------
# SIDEBAR NAVIGATION (GABUNGAN)
# --------------------------------------------------
menu = st.sidebar.selectbox(
    "📌 Navigasi",
    [
        "Home",
        "Profil Kelompok",
        "Plot Fungsi",
        "Turunan",
        "Optimasi Premium",
        "Soal Tersimpan"
    ]
)

pages = {
    "Home": page_home,
    "Profil Kelompok": page_profil_kelompok,
    "Plot Fungsi": page_plot,
    "Turunan": page_derivative,
    "Optimasi Premium": page_optimization,
    "Soal Tersimpan": page_soal,
}

pages[menu]()
