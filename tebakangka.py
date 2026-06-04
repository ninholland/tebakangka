import streamlit as st
import random
import time

# 1. Inisialisasi Memori Game (Session State)
if 'tahap' not in st.session_state:
    st.session_state.tahap = 'awal'
if 'angka_rahasia' not in st.session_state:
    st.session_state.angka_rahasia = 0
if 'tebakan_ke' not in st.session_state:
    st.session_state.tebakan_ke = 0
if 'petunjuk' not in st.session_state:
    st.session_state.petunjuk = ""
if 'waktu_mulai' not in st.session_state:
    st.session_state.waktu_mulai = 0.0
if 'pesan_salah' not in st.session_state:
    st.session_state.pesan_salah = ""

def reset_game():
    st.session_state.tahap = 'awal'
    st.session_state.angka_rahasia = 0
    st.session_state.tebakan_ke = 0
    st.session_state.petunjuk = ""
    st.session_state.waktu_mulai = 0.0
    st.session_state.pesan_salah = ""

# Layout Tengah
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.title("Tebak Angka")

    # TAHAP 1: MULAI
    if st.session_state.tahap == 'awal':
        if st.button("Tentukan angka sekarang!", use_container_width=True):
            st.session_state.angka_rahasia = random.randint(1, 100)
            st.session_state.tahap = 'main'
            st.session_state.tebakan_ke = 0
            st.session_state.waktu_mulai = time.time()
            st.rerun()

    # TAHAP 2: BERMAIN
    elif st.session_state.tahap == 'main':
        st.success("Sukses >> Angka misterius ditentukan!")
        st.subheader("Tebak Angka-ku!")
        
        # Area Petunjuk
        if st.session_state.pesan_salah:
            st.warning(st.session_state.pesan_salah)
            st.info(f"Petunjuk : {st.session_state.petunjuk}")

        # Input Tebakan
        with st.form(key='form_tebak', clear_on_submit=True):
            tebakan = st.number_input("Masukkan tebakan (1-100)", min_value=1, max_value=100, step=1)
            tombol_tebak = st.form_submit_button(label='Tebak!', use_container_width=True)

        # Logika Evaluasi
        if tombol_tebak:
            waktu_sekarang = time.time()
            selisih_waktu = waktu_sekarang - st.session_state.waktu_mulai

            if selisih_waktu > 10:
                st.session_state.tahap = 'kalah_waktu'
                st.rerun()
            else:
                st.session_state.tebakan_ke += 1
                
                if tebakan == st.session_state.angka_rahasia:
                    st.session_state.tahap = 'menang'
                    st.rerun()
                elif st.session_state.tebakan_ke >= 10:
                    st.session_state.tahap = 'kalah_kesempatan'
                    st.rerun()
                else:
                    st.session_state.pesan_salah = "kurang tepat nih :("
                    # Logika Petunjuk Otomatis
                    if tebakan < st.session_state.angka_rahasia:
                        st.session_state.petunjuk = "Angka rahasiaku lebih BESAR dari tebakanmu barusan."
                    else:
                        st.session_state.petunjuk = "Angka rahasiaku lebih KECIL dari tebakanmu barusan."
                    
                    st.session_state.waktu_mulai = time.time() # Reset timer
                    st.rerun()

    # TAHAP 3: HASIL AKHIR
    elif st.session_state.tahap == 'kalah_waktu':
        st.error("Yaah waktunya habis! Game over 😂")
        if st.button("Coba lagi", use_container_width=True):
            reset_game()
            st.rerun()

    elif st.session_state.tahap == 'kalah_kesempatan':
        st.error("Kesempatan habis! Game over 😂")
        if st.button("Coba lagi", use_container_width=True):
            reset_game()
            st.rerun()

    elif st.session_state.tahap == 'menang':
        st.success("Yey keren! Kamu berhasil!!! 😎")
        st.balloons()
        if st.button("Main Lagi", use_container_width=True):
            reset_game()
            st.rerun()
