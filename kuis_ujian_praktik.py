import streamlit as st
import random

# Judul halaman
st.set_page_config(page_title="Kuis Kesiapan Ujian Praktik", page_icon="🧠", layout="centered")

# Header
st.title("🎓 Kuis Strategi Menghadapi Ujian Praktik")
st.markdown("Jawab pertanyaan berikut untuk mengukur seberapa siap kamu menghadapi ujian praktik! 💪")

# Data pertanyaan
pertanyaan_list = [
    {
        "soal": "Apa hal pertama yang harus dilakukan sebelum ujian praktik dimulai?",
        "opsi": ["Menyiapkan alat dan bahan yang diperlukan", "Bermain dulu agar tidak tegang", "Menunggu guru memanggil"],
        "benar": "Menyiapkan alat dan bahan yang diperlukan"
    },
    {
        "soal": "Mengapa penting membaca petunjuk ujian praktik terlebih dahulu?",
        "opsi": ["Agar tahu langkah-langkah dan aturan ujian", "Supaya terlihat sibuk", "Karena disuruh teman"],
        "benar": "Agar tahu langkah-langkah dan aturan ujian"
    },
    {
        "soal": "Sikap apa yang harus ditunjukkan saat mempersiapkan ujian praktik?",
        "opsi": ["Santai saja tanpa latihan", "Serius dan penuh tanggung jawab", "Menunda-nunda persiapan"],
        "benar": "Serius dan penuh tanggung jawab"
    },
    {
        "soal": "Mengapa menjaga kebersihan alat sebelum ujian penting?",
        "opsi": ["Agar hasil ujian lebih rapi dan higienis", "Agar alat terlihat baru", "Agar guru senang saja"],
        "benar": "Agar hasil ujian lebih rapi dan higienis"
    },
    {
        "soal": "Apa manfaat berlatih lebih dulu sebelum ujian praktik?",
        "opsi": ["Meningkatkan keterampilan dan percaya diri", "Membuang waktu", "Membuat lelah"],
        "benar": "Meningkatkan keterampilan dan percaya diri"
    },
    {
        "soal": "Bagaimana cara mengatur waktu agar ujian praktik berjalan lancar?",
        "opsi": ["Mengerjakan sesuai langkah dan waktu yang ditentukan", "Melakukan semua langkah sekaligus", "Mengabaikan petunjuk waktu"],
        "benar": "Mengerjakan sesuai langkah dan waktu yang ditentukan"
    },
    {
        "soal": "Apa yang sebaiknya dilakukan jika alat ujianmu rusak?",
        "opsi": ["Segera melapor pada guru pengawas", "Meninggalkan ujian", "Meminjam tanpa izin"],
        "benar": "Segera melapor pada guru pengawas"
    },
    {
        "soal": "Mengapa kerja sama dengan teman penting dalam ujian praktik kelompok?",
        "opsi": ["Agar tugas cepat selesai dan hasil lebih baik", "Agar bisa bersantai", "Supaya orang lain bekerja sendiri"],
        "benar": "Agar tugas cepat selesai dan hasil lebih baik"
    },
    {
        "soal": "Bagaimana cara menenangkan diri sebelum ujian praktik?",
        "opsi": ["Bernapas dalam-dalam dan fokus pada persiapan", "Bermain HP sampai mulai", "Mengobrol keras dengan teman"],
        "benar": "Bernapas dalam-dalam dan fokus pada persiapan"
    },
    {
        "soal": "Apa yang harus dilakukan setelah ujian praktik selesai?",
        "opsi": ["Membersihkan area kerja dan merapikan alat", "Langsung keluar tanpa membereskan", "Meninggalkan alat di meja"],
        "benar": "Membersihkan area kerja dan merapikan alat"
    }
]

# Acak urutan soal
random.shuffle(pertanyaan_list)

# Skor awal
if "skor" not in st.session_state:
    st.session_state.skor = 0
if "soal_index" not in st.session_state:
    st.session_state.soal_index = 0

# Fungsi tampilkan soal
def tampilkan_soal():
    soal_data = pertanyaan_list[st.session_state.soal_index]
    st.subheader(f"Soal {st.session_state.soal_index + 1}")
    st.write(soal_data["soal"])
    opsi = soal_data["opsi"].copy()
    random.shuffle(opsi)
    jawaban = st.radio("Pilih jawaban:", opsi, key=f"soal_{st.session_state.soal_index}")

    if st.button("✅ Jawab", key=f"btn_{st.session_state.soal_index}"):
        if jawaban == soal_data["benar"]:
            st.success("Benar! 🎉 Kamu siap menghadapi ujian praktik!")
            st.session_state.skor += 1
        else:
            st.error(f"Salah ❌. Jawaban yang benar: **{soal_data['benar']}**")

        # Lanjut ke soal berikutnya
        st.session_state.soal_index += 1
        st.experimental_rerun()

# Menampilkan soal
if st.session_state.soal_index < len(pertanyaan_list):
    tampilkan_soal()
else:
    st.balloons()
    st.success(f"🎯 Kuis selesai! Skor kamu: {st.session_state.skor} dari {len(pertanyaan_list)}")
    if st.session_state.skor == len(pertanyaan_list):
        st.balloons()
        st.markdown("🌟 **Sempurna! Kamu benar-benar siap untuk ujian praktik!** 🌟")
    elif st.session_state.skor >= 7:
        st.markdown("💪 **Bagus! Kamu sudah cukup siap, tinggal latihan sedikit lagi.**")
    else:
        st.markdown("📘 **Jangan khawatir, terus berlatih agar lebih siap ya!**")

    if st.button("🔁 Ulangi Kuis"):
        st.session_state.skor = 0
        st.session_state.soal_index = 0
        st.experimental_rerun()
