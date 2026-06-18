import csv
import os

# ==========================================
# STRUKTUR DATA 1: STACK (TUMPUKAN LIFO)
# ==========================================
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def is_empty(self):
        return len(self.items) == 0

    def get_all_reversed(self):
        # Mengembalikan data dari yang paling atas/terbaru
        return self.items[::-1]


# ==========================================
# KELAS UTAMA: MANAJEMEN INVENTORY
# ==========================================
class InventoryToko:
    def __init__(self):
        # Mengunci lokasi file CSV agar 1 folder dengan script
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.file_name = os.path.join(BASE_DIR, 'inventory.csv')
        
        self.riwayat = Stack()
        # STRUKTUR DATA 2: HASH MAP (Dictionary)
        self.data_barang = {} 
        self.init_csv()
        self.load_data()

    def init_csv(self):
        if not os.path.exists(self.file_name):
            with open(self.file_name, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Kode', 'Nama', 'Kategori', 'Stok', 'Harga'])

    def load_data(self):
        self.data_barang.clear()
        with open(self.file_name, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                if row:
                    kode, nama, kategori, stok, harga = row
                    self.data_barang[kode] = {
                        'Nama': nama, 
                        'Kategori': kategori, 
                        'Stok': int(stok), 
                        'Harga': int(harga)
                    }

    def save_to_csv(self):
        with open(self.file_name, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Kode', 'Nama', 'Kategori', 'Stok', 'Harga'])
            for kode, detail in self.data_barang.items():
                writer.writerow([kode, detail['Nama'], detail['Kategori'], detail['Stok'], detail['Harga']])

    # --- CREATE ---
    def tambah_barang(self):
        print("\n--- Tambah Barang Baru ---")
        kode = input("Masukkan Kode Barang (misal: B001): ").upper()
        if kode in self.data_barang:
            print("Peringatan: Kode Barang sudah terdaftar!")
            return

        nama = input("Nama Barang: ")
        kategori = input("Kategori: ")
        stok = int(input("Jumlah Stok Awal: "))
        harga = int(input("Harga Satuan (Rp): "))

        self.data_barang[kode] = {'Nama': nama, 'Kategori': kategori, 'Stok': stok, 'Harga': harga}
        self.save_to_csv()
        
        # Masukkan log ke Stack
        self.riwayat.push(f"Ditambahkan: {nama} ({kode}) sebanyak {stok} unit.")
        print(f"Sukses: {nama} berhasil dimasukkan ke inventory!")

    # --- READ & SORTING ---
    def tampilkan_semua_barang(self):
        print("\n--- Data Inventory (Diurutkan Berdasarkan Nama) ---")
        if not self.data_barang:
            print("Gudang masih kosong.")
            return

        # Konversi Hash Map ke List untuk diurutkan
        daftar_barang = [[k, v['Nama'], v['Kategori'], v['Stok'], v['Harga']] for k, v in self.data_barang.items()]
        
        # ALGORITMA BUBBLE SORT
        n = len(daftar_barang)
        for i in range(n):
            for j in range(0, n-i-1):
                if daftar_barang[j][1].lower() > daftar_barang[j+1][1].lower():
                    daftar_barang[j], daftar_barang[j+1] = daftar_barang[j+1], daftar_barang[j]

        # F-strings untuk merapikan tabel
        print(f"{'KODE':<6} | {'NAMA BARANG':<20} | {'KATEGORI':<15} | {'STOK':<5} | {'HARGA':<10}")
        print("-" * 65)
        for b in daftar_barang:
            print(f"{b[0]:<6} | {b[1]:<20} | {b[2]:<15} | {b[3]:<5} | Rp {b[4]:<7}")

    # --- SEARCHING ---
    def cari_barang(self):
        print("\n--- Cari Barang ---")
        kode_cari = input("Masukkan Kode Barang: ").upper()
        if kode_cari in self.data_barang:
            b = self.data_barang[kode_cari]
            print("\nBarang Ditemukan:")
            print(f"Kode     : {kode_cari}")
            print(f"Nama     : {b['Nama']}")
            print(f"Kategori : {b['Kategori']}")
            print(f"Stok     : {b['Stok']} unit")
            print(f"Harga    : Rp {b['Harga']}")
        else:
            print("Peringatan: Barang tidak ditemukan di gudang.")

    # --- UPDATE ---
    def ubah_stok(self):
        print("\n--- Ubah Stok / Harga Barang ---")
        kode = input("Masukkan Kode Barang: ").upper()
        if kode not in self.data_barang:
            print("Peringatan: Kode Barang tidak ditemukan!")
            return

        print(f"Barang saat ini: {self.data_barang[kode]['Nama']} (Stok: {self.data_barang[kode]['Stok']})")
        print("Kosongkan dan tekan Enter jika tidak ingin mengubah data tersebut.")
        
        stok_baru = input("Masukkan Stok baru: ")
        harga_baru = input(f"Masukkan Harga baru (Rp {self.data_barang[kode]['Harga']}): ")

        if stok_baru:
            stok_lama = self.data_barang[kode]['Stok']
            self.data_barang[kode]['Stok'] = int(stok_baru)
            # Log ke Stack
            self.riwayat.push(f"Update Stok: {self.data_barang[kode]['Nama']} ({kode}) dari {stok_lama} menjadi {stok_baru}.")
            
        if harga_baru:
            self.data_barang[kode]['Harga'] = int(harga_baru)

        self.save_to_csv()
        print("Sukses: Data barang diperbarui!")

    # --- DELETE ---
    def hapus_barang(self):
        print("\n--- Hapus Barang ---")
        kode = input("Masukkan Kode Barang yang akan dihapus: ").upper()
        if kode in self.data_barang:
            nama = self.data_barang[kode]['Nama']
            del self.data_barang[kode]
            self.save_to_csv()
            self.riwayat.push(f"Dihapus: {nama} ({kode}) dikeluarkan dari sistem.")
            print(f"Sukses: Barang {nama} berhasil dihapus dari sistem!")
        else:
            print("Peringatan: Kode Barang tidak ditemukan!")

    # --- BACA STACK ---
    def tampilkan_riwayat(self):
        print("\n--- Riwayat Aktivitas Gudang (Terbaru di atas) ---")
        if self.riwayat.is_empty():
            print("Belum ada aktivitas di sesi ini.")
        else:
            log = self.riwayat.get_all_reversed()
            for i, aksi in enumerate(log, 1):
                print(f"{i}. {aksi}")

# ==========================================
# MAIN LOOP (CLI)
# ==========================================
def main():
    toko = InventoryToko()
    while True:
        print("\n" + "="*45)
        print("SISTEM MANAJEMEN INVENTORY TOKO")
        print("="*45)
        print("1. Tambah Barang Baru (Create)")
        print("2. Tampilkan Semua Barang (Read & Sort)")
        print("3. Cari Barang (Search / Hash Map)")
        print("4. Update Stok & Harga (Update)")
        print("5. Hapus Barang (Delete)")
        print("6. Lihat Riwayat Aktivitas (Stack)")
        print("0. Keluar")
        print("="*45)
        
        pilihan = input("Pilih menu (0-6): ")
        
        if pilihan == '1':
            toko.tambah_barang()
        elif pilihan == '2':
            toko.tampilkan_semua_barang()
        elif pilihan == '3':
            toko.cari_barang()
        elif pilihan == '4':
            toko.ubah_stok()
        elif pilihan == '5':
            toko.hapus_barang()
        elif pilihan == '6':
            toko.tampilkan_riwayat()
        elif pilihan == '0':
            print("Menutup sistem inventory. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()