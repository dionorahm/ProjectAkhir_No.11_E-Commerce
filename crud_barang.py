import storage
barang = storage.barang

def tambah_barang():
    nama_barang = input("Masukkan nama barang: ")
    try:
        harga_barang = float(input("Masukkan harga barang: "))
        stok_barang = int(input("Masukkan stok barang: "))
    except ValueError:
        print("Harga dan stok harus berupa angka!")
        return
    deskripsi = input("Masukkan deskripsi barang: ")
    if nama_barang.strip() == "":
        print("Nama barang tidak boleh kosong.")
        return
    elif harga_barang <= 0:
        print("Harga barang harus lebih dari 0.")
        return
    elif stok_barang < 0:
        print("Stok tidak boleh negatif.")
        return
    elif deskripsi.strip() == "":
        print("Deskripsi tidak boleh kosong.")
        return
    kode_barang = len(barang) + 1
    barang[kode_barang] = {
        "nama_barang": nama_barang,
        "harga_barang": harga_barang,
        "stok_barang": stok_barang,
        "deskripsi": deskripsi,}
    storage.tambah_riwayat("barang ditambahkan: " + nama_barang)
    print("barang berhasil ditambahkan!")
if __name__ == "__main__":
    tambah_barang()

def tampil_barang():
    print('═══ Daftar barang ═══')
    if len(barang) == 0:
        print("Belum ada barang yang tersedia.")
        return
    for kode_barang, data in barang.items():
        print(f"{kode_barang} | {data['nama_barang']} | Harga: Rp{data['harga_barang']} | Stok: {data['stok_barang']} ekor | {data['deskripsi']}")
    print("Total barang:", len(barang))
if __name__ == "__main__":
    tampil_barang()

def lihat_barang():
    print("\n═══ DAFTAR DARANG GOATFARM.ID ═══")
    if len(barang) == 0:
        print("Belum ada barang yang tersedia.")
        return
    for kode_barang, data in barang.items():
        print(f"{kode_barang}. | {data['nama_barang']} | Harga: Rp{data['harga_barang']} | Stok: {data['stok_barang']} ekor | {data['deskripsi']}")
    print("Total barang:", len(barang))

    pilihan = input("\nIngin beli kambing? (y/n): ").strip().lower()
    if pilihan != "y":
        return
    kode_barang = int(input("Masukkan kode barang: ").strip().upper())
    if kode_barang not in barang:
        print("Produk tidak ditemukan!")
        return
    try:
        jumlah = int(input("Masukkan jumlah: "))
        if jumlah <= 0:
            print("Jumlah tidak valid.")
            return
    except ValueError:
        print("Jumlah harus berupa angka.")
        return
    if jumlah > barang[kode_barang]["stok_barang"]:
        print("Stok tidak mencukupi.")
        return
    
    username = storage.current_user
    jumlah_sekarang = storage.keranjang[username].get(kode_barang, 0)
    total_jumlah = jumlah_sekarang + jumlah
    if total_jumlah > storage.barang[kode_barang]["stok_barang"]:
        print("Stok tidak mencukupi.")
        return
    total_harga = barang[kode_barang]["harga_barang"] * jumlah
    
    promo = input("Masukkan Kode promo: ").strip().upper()
    if promo in storage.kode_promo:
        storage.promo_keranjang[username] = promo
    else:
        print("Kode promo tidak valid.")
    storage.keranjang[username][kode_barang] = total_jumlah
    print("Produk berhasil ditambahkan.")
if __name__ == "__main__":
    lihat_barang()

def hapus_barang():
    print("\n═══ HAPUS DATA BARANG ═══")
    if len(barang) == 0:
        print("Belum ada barang.")
        return
    for kode_barang, data in barang.items():
        print(kode_barang, "-", data["nama_barang"])
    try:
        kode_barang = int(input("\nMasukkan kode_barang barang: "))
    except ValueError:
        print("kode_barang harus berupa angka.")
        return
    if kode_barang not in barang:
        print("Barang tidak ditemukan.")
        return
    data = barang[kode_barang]
    print("\n═══ DATA BARANG ═══")
    print("nama_barang     :", data["nama_barang"])
    print("harga_barang    : Rp", data["harga_barang"])
    print("stok_barang     :", data["stok_barang"])
    print("deskripsi :", data["deskripsi"])
    konfirmasi = input("\nYakin ingin menghapus barang? (y/n): ")
    if konfirmasi.lower() == "y":
        nama_barang = data["nama_barang"]
        del barang[kode_barang]
        storage.tambah_riwayat("DELETE BARANG: " + nama_barang)
        print("Barang berhasil dihapus.")
    elif konfirmasi.lower() == "n":
        print("Penghapusan dibatalkan.")
    else:
        print("Pilihan tidak valid.")

if __name__ == "__main__":
    hapus_barang()

def edit_barang():
    print("\n═══ EDIT DATA BARANG ═══")
    if len(barang) == 0:
        print("Belum ada barang.")
        return

    for kode_barang, data in barang.items():
        print(kode_barang, "-", data["nama_barang"])
    try:
        kode_barang = int(input("\nMasukkan kode_barang barang: "))
    except ValueError:
        print("kode_barang harus berupa angka.")
        return
    if kode_barang not in barang:
        print("Barang tidak ditemukan.")
        return
    data = barang[kode_barang]

    print("\n═══ DATA BARANG LAMA ═══")
    print("nama_barang     :", data["nama_barang"])
    print("harga_barang    : Rp", data["harga_barang"])
    print("stok_barang     :", data["stok_barang"])
    print("deskripsi :", data["deskripsi"])

    nama_barang = input("\nnama barang baru     : ").strip()
    harga_barang = input("harga barang baru    : ")
    stok_barang = input("stok barang baru     : ")
    deskripsi = input("deskripsi baru : ").strip()

    if nama_barang == "" or deskripsi == "":
        print("nama_barang dan deskripsi tidak boleh kosong.")
        return
    try:
        harga_barang = int(harga_barang)
        stok_barang = int(stok_barang)
        if harga_barang <= 0 or stok_barang < 0:
            print("harga_barang harus lebih dari 0 dan stok_barang tidak boleh negatif.")
            return
    except ValueError:
        print("harga_barang dan stok_barang harus berupa angka.")
        return
    barang[kode_barang] = {
        "nama_barang": nama_barang,
        "harga_barang": harga_barang,
        "stok_barang": stok_barang,
        "deskripsi": deskripsi
    }
    storage.tambah_riwayat("EDIT BARANG: " + nama_barang)
    print("\nData barang berhasil diperbarui.")

if __name__ == "__main__":
    edit_barang()