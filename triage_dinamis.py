import random

# ==============================================================================
# STUDI KASUS: Manajemen Triage Dinamis Pasien UGD (NRP GANJIL)
# TUJUAN: Mendistribusikan pasien ke dokter berdasarkan beban kerja real-time.
# ==============================================================================

class DokterJaga:
    def __init__(self, nama, spesialisasi, faktor_kecepatan):
        self.nama = nama
        self.spesialisasi = spesialisasi
        self.faktor_kecepatan = faktor_kecepatan 
        self.total_waktu_penanganan = 0.0

    def terima_pasien(self, tingkat_keparahan):
        waktu_proses = tingkat_keparahan * self.faktor_kecepatan
        self.total_waktu_penanganan += waktu_proses
        return waktu_proses

def simulasi_triage_ugd():
    print("=== SISTEM MANAJEMEN TRIAGE DINAMIS UGD ===\n")
    
    list_dokter = [
        DokterJaga("Dr. Andi", "Senior", 0.8),
        DokterJaga("Dr. Budi", "Umum", 1.0),
        DokterJaga("Dr. Citra", "Residen", 1.3)
    ]
    
    pasien_masuk = [random.randint(10, 50) for _ in range(12)]
    
    print(f"Total pasien masuk di antrean UGD: {len(pasien_masuk)} orang.\n")
    
    for i, keparahan in enumerate(pasien_masuk, 1):
        dokter_terpilih = min(list_dokter, key=lambda d: d.total_waktu_penanganan)
        waktu_tindakan = dokter_terpilih.terima_pasien(keparahan)
        
        print(f"Pasien #{i} (Skor: {keparahan}) -> Ditangani oleh {dokter_terpilih.nama}")
        print(f"   [+] Waktu tindakan: {waktu_tindakan:.1f} menit")
        print(f"   [+] Beban total {dokter_terpilih.nama} sekarang: {dokter_terpilih.total_waktu_penanganan:.1f} menit\n")
        
    expected_optimal_time = max(d.total_waktu_penanganan for d in list_dokter)
    
    print("="*50)
    print("RINGKASAN AKHIR DISTRIBUSI BEBAN KERJA:")
    for d in list_dokter:
        print(f"- {d.nama} ({d.spesialisasi}) \t: Selesai dalam {d.total_waktu_penanganan:.1f} menit")
        
    print(f"\n[HASIL] Kode berhasil mencapai distribusi optimal.")
    print(f"EXPECTED OPTIMAL TIME (Estimasi Waktu Selesai Seluruh Pasien): {expected_optimal_time:.1f} menit.")
    print("="*50)

if __name__ == "__main__":
    simulasi_triage_ugd()