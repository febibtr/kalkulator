import streamlit as st

# Judul Aplikasi
st.title("Aplikasi Serbaguna: Kalkulator, Konversi Suhu, dan Fibonacci")

# Menu navigasi
menu = st.sidebar.selectbox("Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Fibonacci"])

# ===============================
# 1. Fitur Kalkulator
# ===============================
if menu == "Kalkulator":
    st.header("Kalkulator Sederhana")
    a = st.number_input("Masukkan angka pertama", value=0.0)
    b = st.number_input("Masukkan angka kedua", value=0.0)
    operasi = st.selectbox("Pilih Operasi", ["Tambah", "Kurang", "Kali", "Bagi"])
    
    if st.button("Hitung"):
        if operasi == "Tambah":
            hasil = a + b
        elif operasi == "Kurang":
            hasil = a - b
        elif operasi == "Kali":
            hasil = a * b
        elif operasi == "Bagi":
            hasil = a / b if b != 0 else "Error: Pembagian dengan nol"
        st.success(f"Hasil: {hasil}")

# ===============================
# 2. Fitur Konversi Suhu
# ===============================
elif menu == "Konversi Suhu":
    st.header("Konversi Suhu")
    nilai = st.number_input("Masukkan nilai suhu", value=0.0)
    satuan = st.selectbox("Dari Satuan", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Ke Satuan", ["Celcius", "Reamur", "Fahrenheit"])
    
    def konversi_suhu(nilai, dari, ke):
        if dari == "Celcius":
            if ke == "Reamur":
                return (4/5) * nilai
            elif ke == "Fahrenheit":
                return (9/5) * nilai + 32
            else:
                return nilai
        elif dari == "Reamur":
            if ke == "Celcius":
                return (5/4) * nilai
            elif ke == "Fahrenheit":
                return (9/4) * nilai + 32
            else:
                return nilai
        elif dari == "Fahrenheit":
            if ke == "Celcius":
                return (5/9) * (nilai - 32)
            elif ke == "Reamur":
                return (4/9) * (nilai - 32)
            else:
                return nilai
    
    if st.button("Konversi"):
        hasil = konversi_suhu(nilai, satuan, tujuan)
        st.success(f"Hasil: {hasil} {tujuan}")

# ===============================
# 3. Fitur Deret Fibonacci
# ===============================
elif menu == "Fibonacci":
    st.header("Deret Fibonacci")
    n = st.number_input("Masukkan jumlah bilangan Fibonacci", min_value=1, step=1)
    
    def fibonacci(n):
        deret = [0, 1]
        while len(deret) < n:
            deret.append(deret[-1] + deret[-2])
        return deret[:n]
    
    if st.button("Generate"):
        hasil = fibonacci(int(n))
        st.success(f"Deret Fibonacci: {hasil}")
