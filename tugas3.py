import math
from datetime import datetime

# Penampung riwayat dalam bentuk list global
history_bilangan = []

def tambah_log_bilangan(log):
    """Menambahkan catatan transaksi ke dalam list history dengan timestamp."""
    timestamp = datetime.now().strftime('%H:%M:%S')
    history_bilangan.append(f"[{timestamp}] {log}")

def export_bilangan():
    """Proses menulis data dari memori (list) ke file fisik .txt."""
    if not history_bilangan:
        print("(!) Belum ada riwayat konversi untuk diekspor.")
        return
    try:
        # Mode 'a' (append) digunakan agar data baru tidak menghapus data lama di file
        with open("hasil_bilangan.txt", "a") as f:
            f.write(f"\n--- LOG KONVERSI BILANGAN ({datetime.now().strftime('%d-%m-%Y')}) ---\n")
            for baris in history_bilangan:
                f.write(baris + "\n")
        print("(+) Berhasil! Riwayat disimpan di 'hasil_bilangan.txt'")
    except Exception as e:
        print(f"(!) Gagal ekspor: {e}")

def desimal_ke_basis(n, basis):
    """Algoritma pembagian beruntun untuk mengubah desimal ke biner/oktal/heksa."""
    if n == 0: return "0"
    simbol = "0123456789ABCDEF"
    hasil = ""
    temp_n = n
    print(f"\nLangkah Konversi (Pembagian Beruntun ke Basis {basis}):")
    while temp_n > 0:
        sisa = temp_n % basis  # Mendapatkan sisa bagi
        digit_sisa = simbol[sisa] # Mencocokkan sisa dengan simbol (terutama untuk Heksa)
        print(f"{temp_n:>4} / {basis} = {temp_n // basis:>4} sisa {digit_sisa} ↑")
        hasil = digit_sisa + hasil # Menyusun sisa dari bawah ke atas
        temp_n //= basis # Melanjutkan pembagian hasil bagi
    return hasil

def basis_ke_desimal(teks, basis):
    """Algoritma ekspansi digit untuk memverifikasi kembali hasil ke Desimal."""
    simbol = "0123456789ABCDEF"
    teks = teks.upper()
    hasil_desimal = 0
    langkah = []
    n = len(teks)
    for i, digit in enumerate(teks):
        nilai_digit = simbol.index(digit)
        pangkat = n - 1 - i # Menentukan bobot pangkat berdasarkan posisi digit
        kontribusi = nilai_digit * (basis ** pangkat)
        hasil_desimal += kontribusi
        langkah.append(f"({nilai_digit}×{basis}^{pangkat})")
    return hasil_desimal, " + ".join(langkah)

def main():
    """Fungsi utama untuk mengatur alur antarmuka pengguna (Menu Utama)."""
    while True:
        print("\n=== KALKULATOR KONVERSI BILANGAN ===")
        print("1. Konversi Desimal ke Basis Lain")
        print("2. Export Riwayat ke .txt")
        print("3. Keluar")
        
        pilihan = input("\nPilih Menu: ")
        
        if pilihan == '1':
            try:
                des = int(input("Masukkan angka Desimal (Base 10): "))
                print("\nPilih Basis Tujuan: 2 (Biner), 8 (Oktal), 16 (Heksadesimal)")
                b_pilihan = input("Pilih Basis: ")
                
                # Validasi input basis yang didukung
                if b_pilihan not in ['2', '8', '16']:
                    print("Basis tidak didukung!")
                    continue
                
                basis_tujuan = int(b_pilihan)
                hasil_akhir = desimal_ke_basis(des, basis_tujuan)
                
                print(f"\nHasil Akhir: {hasil_akhir}")
                
                # Proses verifikasi otomatis (Soal 3 poin D)
                val_verif, teks_verif = basis_ke_desimal(hasil_akhir, basis_tujuan)
                print(f"Verifikasi: {teks_verif} = {val_verif} ✓")
                
                tambah_log_bilangan(f"Desimal {des} -> Basis {basis_tujuan}: {hasil_akhir}")
                
            except ValueError:
                print("Error: Harap masukkan angka bulat!")
                
        elif pilihan == '2':
            export_bilangan()
            
        elif pilihan == '3':
            print("\nTerima kasih!")
            print("Sayonara! Mata ashita!") # Pesan penutup sesuai preferensi Anda
            break

# Menjalankan program utama
if __name__ == "__main__":
    main()