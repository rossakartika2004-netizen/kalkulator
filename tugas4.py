import math
from datetime import datetime

# Global history untuk menyimpan log khusus suhu
history_suhu = []

def tambah_log_suhu(log):
    """Menambahkan catatan ke riwayat suhu."""
    timestamp = datetime.now().strftime('%H:%M:%S')
    history_suhu.append(f"[{timestamp}] {log}")

def export_suhu():
    """Mengekspor riwayat suhu ke file txt tanpa menghapus data sebelumnya."""
    if not history_suhu:
        print("(!) Riwayat kosong, belum ada data untuk diekspor.")
        return
    
    try:
        # Gunakan mode 'a' (append) agar tidak menimpa file soal lain
        with open("hasil_suhu.txt", "a") as f:
            f.write(f"\n--- EKSPOR RIWAYAT SUHU ({datetime.now().strftime('%d-%m-%Y')}) ---\n")
            for item in history_suhu:
                f.write(item + "\n")
        print("(+) Berhasil! Data disimpan di 'hasil_suhu.txt'")
    except Exception as e:
        print(f"(!) Gagal ekspor: {e}")

def tampilkan_header(judul):
    print(f"\n{'='*40}")
    print(f"{judul.center(40)}")
    print(f"{'='*40}")

def klasifikasi_suhu(celsius):
    if celsius <= 0: return "Beku"
    elif 1 <= celsius <= 15: return "Dingin"
    elif 16 <= celsius <= 25: return "Normal"
    elif 26 <= celsius <= 35: return "Panas"
    else: return "Sangat Panas"

def konversi_satuan():
    tampilkan_header("KONVERSI SATUAN")
    skala_map = {'1': 'Celsius', '2': 'Fahrenheit', '3': 'Kelvin', '4': 'Reaumur'}
    simbol_map = {'1': 'C', '2': 'F', '3': 'K', '4': 'R'}
    
    print("Pilih Skala:\n1. Celsius  2. Fahrenheit  3. Kelvin  4. Reaumur")
    
    try:
        p_dari = input("Dari (1-4): ")
        p_ke = input("Ke (1-4): ")
        nilai = float(input(f"Nilai {skala_map[p_dari]}: "))
        
        # Rumus Pivot ke Celsius
        if p_dari == '1': c = nilai
        elif p_dari == '2': c = (nilai - 32) * 5/9
        elif p_dari == '3': c = nilai - 273.15
        elif p_dari == '4': c = nilai * 5/4

        # Rumus dari Celsius ke Tujuan
        if p_ke == '1': hasil = c
        elif p_ke == '2': hasil = (c * 9/5) + 32
        elif p_ke == '3': hasil = c + 273.15
        elif p_ke == '4': hasil = c * 4/5

        hasil_teks = f"{nilai:.1f}°{simbol_map[p_dari]} -> {hasil:.1f}°{simbol_map[p_ke]} ({klasifikasi_suhu(c)})"
        print(f"\nHasil: {hasil_teks}")
        tambah_log_suhu(hasil_teks) # Simpan ke riwayat
        
    except Exception as e:
        print(f"Error: {e}")

def tabel_konversi():
    tampilkan_header("TABEL KONVERSI (STEP 10°C)")
    header_tabel = f"{'Celsius':<8} | {'Fahr':<8} | {'Kelvin':<8} | {'Reau':<8} | {'Klasifikasi'}"
    print(header_tabel)
    print("-" * 60)
    
    for c in range(0, 101, 10):
        f, k, r = (c * 9/5) + 32, c + 273.15, c * 4/5
        status = klasifikasi_suhu(c)
        print(f"{c:<8} | {f:<8.1f} | {k:<8.1f} | {r:<8.1f} | {status}")

def main():
    while True:
        tampilkan_header("KALKULATOR SUHU")
        print("1. Konversi Satuan")
        print("2. Tabel Konversi (0°C - 100°C)")
        print("3. Export Riwayat ke .txt")
        print("4. Keluar")
        
        pilihan = input("\nPilih menu (1-4): ")
        
        if pilihan == '1': konversi_satuan()
        elif pilihan == '2': tabel_konversi()
        elif pilihan == '3': export_suhu()
        elif pilihan == '4':
            print("\nProgram Selesai.")
            print("Sayonara! Mata ashita!") 
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()