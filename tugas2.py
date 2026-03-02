import math
import re
from datetime import datetime

# Inisialisasi Riwayat Terpisah
history = {
    "aritmatika": [],
    "suhu": [],
    "bilangan": []
}

def export_data(kategori):
    """Mengekspor riwayat spesifik ke file .txt masing-masing."""
    nama_file = f"hasil_{kategori}.txt"
    data = history.get(kategori, [])
    
    if not data:
        print(f" Gagal: Riwayat {kategori} masih kosong!")
        return

    try:
        # Gunakan mode 'a' (append) agar data baru ditambahkan di bawah, bukan menimpa
        with open(nama_file, "a") as f:
            f.write(f"\n--- LOG EKSPOR: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---\n")
            for item in data:
                f.write(item + "\n")
        print(f" Berhasil! Data {kategori} disimpan di {nama_file}")
    except Exception as e:
        print(f" Terjadi kesalahan file: {e}")

def tambah_riwayat(kategori, teks):
    """Menambah catatan ke kategori yang sesuai."""
    log = f"[{datetime.now().strftime('%H:%M:%S')}] {teks}"
    history[kategori].append(log)

def menu_suhu():
    print("\n--- KALKULATOR SUHU ---")
    try:
        c = float(input("Celsius: "))
        f = (c * 9/5) + 32
        hasil_txt = f"{c} C = {f} F"
        print(f"Hasil: {hasil_txt}")
        tambah_riwayat("suhu", hasil_txt)
    except: print("Input Error")

def menu_bilangan():
    print("\n--- KONVERSI BILANGAN ---")
    try:
        num = int(input("Desimal: "))
        biner = bin(num).replace("0b", "")
        hasil_txt = f"Desimal {num} -> Biner {biner}"
        print(f"Hasil: {hasil_txt}")
        tambah_riwayat("bilangan", hasil_txt)
    except: print("Input Error")

# --- MENU UTAMA INTEGRASI ---

def menu_utama():
    while True:
        print("\n=== SISTEM KALKULATOR MULTI-FUNGSI ===")
        print("1. Kalkulator Aritmatika")
        print("2. Kalkulator Suhu")
        print("3. Kalkulator Konversi Bilangan")
        print("4. Export Hasil (Pilih Kategori)")
        print("0. Keluar")
        
        pilihan = input("\nPilih Menu: ")
        
        if pilihan == '1':
            # Panggil fungsi aritmatika Anda di sini
            # Jangan lupa tambahkan: tambah_riwayat("aritmatika", hasil)
            print("Membuka Aritmatika...") 
            
        elif pilihan == '2':
            menu_suhu()
            
        elif pilihan == '3':
            menu_bilangan()
            
        elif pilihan == '4':
            print("\nPilih kategori yang ingin di-export:")
            print("a. Aritmatika | b. Suhu | c. Bilangan")
            kat = input("Pilihan (a/b/c): ").lower()
            if kat == 'a': export_data("aritmatika")
            elif kat == 'b': export_data("suhu")
            elif kat == 'c': export_data("bilangan")
            
        elif pilihan == '0':
            print("Sampai jumpa!")
            print("Sayonara! Mata ashita!")
            break

if __name__ == "__main__":
    menu_utama()