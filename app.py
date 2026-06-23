import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Buku Induk Siswa SMKN 1 Rahong Utara", layout="wide")

st.title("📖 Buku Induk Siswa")
st.subheader("SMKN 1 Rahong Utara")
st.markdown("---")

if 'data_siswa' not in st.session_state:
    st.session_state.data_siswa = pd.DataFrame(columns=['NISN','NIS','Nama_Lengkap','Jenis_Kelamin','Kelas','Jurusan','Tempat_Lahir','Tanggal_Lahir','Alamat','Nama_Ayah','Nama_Ibu','No_HP'])

df = st.session_state.data_siswa

menu = st.sidebar.selectbox("Pilih Menu", ["Dashboard", "Data Siswa", "Tambah Siswa"])

if menu == "Dashboard":
    st.header("📊 Dashboard")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Siswa", len(df))
    col2.metric("Laki-laki", len(df[df['Jenis_Kelamin']=='Laki-laki']) if not df.empty else 0)
    col3.metric("Perempuan", len(df[df['Jenis_Kelamin']=='Perempuan']) if not df.empty else 0)

elif menu == "Data Siswa":
    st.header("📋 Data Siswa")
    st.dataframe(df, use_container_width=True)

elif menu == "Tambah Siswa":
    st.header("➕ Tambah Siswa Baru")
    with st.form("form"):
        nisn = st.text_input("NISN *")
        nama = st.text_input("Nama Lengkap *")
        jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
        kelas = st.selectbox("Kelas", ["X", "XI", "XII"])
        jurusan = st.selectbox("Jurusan", ["Teknik Kendaraan Ringan", "Agribisnis Tanaman", "Agribisnis Ternak", "TKJ"])
        tempat = st.text_input("Tempat Lahir")
        tgl = st.date_input("Tanggal Lahir")
        alamat = st.text_area("Alamat")
        ayah = st.text_input("Nama Ayah")
        ibu = st.text_input("Nama Ibu")
        hp = st.text_input("No HP Orang Tua")
        
        if st.form_submit_button("Simpan"):
            if nisn and nama:
                new_row = pd.DataFrame([[nisn, "", nama, jk, kelas, jurusan, tempat, str(tgl), alamat, ayah, ibu, hp]], 
                                     columns=df.columns)
                st.session_state.data_siswa = pd.concat([df, new_row], ignore_index=True)
                st.success("Data berhasil disimpan!")
            else:
                st.error("NISN dan Nama wajib diisi!")

st.sidebar.info("💾 Data disimpan otomatis di sesi ini")