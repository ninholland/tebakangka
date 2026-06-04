import random
import time
import os

def bersihkan_layar():
    # Berfungsi untuk me-refresh layar seperti yang Kasih inginkan
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    while True:
        bersihkan_layar()
        print("Tebak Angka\n")
        
        input("Tekan Enter untuk 'Tentukan angka sekarang!'...")
        angka_rahasia = random.randint(1, 100)
        
        bersihkan_layar()
        print("Sukses >> Angka misterius ditentukan!\n")
        
        kesempatan = 10
        
        for tebakan_ke in range(kesempatan):
            print("Tebak Angka-ku!")
            
            # Mulai menghitung waktu mundur 5 detik
            waktu_mulai = time.time()
            
            try:
                tebakan = int(input("[Masukkan tebakan]: "))
            except ValueError:
                bersihkan_layar()
                print("Itu bukan angka! Coba lagi.\n")
                continue
                
            waktu_akhir = time.time()
            durasi = waktu_akhir - waktu_mulai
            
            bersihkan_layar()
            
            # Cek apakah durasi melebihi 5 detik
            if durasi > 5:
                print("Yaah waktunya habis!\nGame over 😂")
                break
                
            # Evaluasi tebakan
            if tebakan == angka_rahasia:
                print("Yey keren! Kasih berhasil!!! 😎")
                break
            else:
                if tebakan_ke == kesempatan - 1:
                    print("Kesempatan habis!\nGame over 😂")
                else:
                    print("kurang tepat nih :(")
                    if tebakan < angka_rahasia:
                        print("Petunjuk : Angkanya lebih besar dari tebakan sebelumnya.\n")
                    else:
                        print("Petunjuk : Angkanya lebih kecil dari tebakan sebelumnya.\n")
                        
        print("\n---")
        print("1. Coba lagi")
        print("2. Nyerah aja deh")
        
        pilihan = input("Pilih (1/2): ")
        if pilihan != '1':
            break

if __name__ == "__main__":
    main()
