import storage
def menu_keranjang():
    username = storage.current_user
    while True:
        keranjang = storage.keranjang[username]
        print("\n═══ KERANJANG BELANJA ═══")
        if len(keranjang) == 0:
            print("Keranjang masih kosong.")
            return
        total = 0
        for kode, jumlah in keranjang.items():
            if kode not in storage.barang:
                continue
            data = storage.barang[kode]
            subtotal = data["harga_barang"] * jumlah
            total += subtotal
            print("-------------------------")
            print("Kode     :", kode)
            print("Nama     :", data["nama_barang"])
            print("Harga    : Rp", data["harga_barang"])
            print("Jumlah   :", jumlah)
            print("Subtotal : Rp", subtotal)
        print("-------------------------")
        print("Total belanja: Rp", total)
        print("\n1. Ubah jumlah barang")
        print("2. Hapus barang")
        print("0. Kembali")
        pilihan = int(input("Pilih: ").strip())
        if pilihan == 1:
            kode = int(input("Kode barang: ").strip().upper())
            if kode not in keranjang:
                print("barang tidak ada di keranjang.")
                continue
            try:
                jumlah = int(input("Jumlah baru: "))
                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0.")
                    continue
                if kode not in storage.barang:
                    print("barang sudah tidak tersedia.")
                    continue
                stok = storage.barang[kode]["stok_barang"]
                if jumlah > stok:
                    print("Stok tidak mencukupi.")
                    continue
                keranjang[kode] = jumlah
                print("Jumlah berhasil diperbarui.")
            except ValueError:
                print("Masukkan angka yang valid.")
        elif pilihan == 2:
            kode = int(input("Kode barang: ").strip().upper())
            if kode in keranjang:
                del keranjang[kode]
                print("barang berhasil dihapus.")
            else:
                print("barang tidak ditemukan.")
        elif pilihan == 0:
            break
        else:
            print("Pilihan tidak tersedia.")

def checkout():
    username = storage.current_user
    keranjang = storage.keranjang[username]
    print("\n══════ CHECKOUT GOATFARM.ID ══════")
    if len(keranjang) == 0:
        print("Keranjang masih kosong.")
        return
    total = 0
    detail_barang = []
    for kode, jumlah in keranjang.items():
        if kode not in storage.barang:
            print("Barang tidak ditemukan.")
            return
        data = storage.barang[kode]
        if jumlah > data["stok_barang"]:
            print("Stok barang tidak mencukupi.")
            return
        subtotal = data["harga_barang"] * jumlah
        total += subtotal
        detail_barang.append({
            "kode": kode,
            "nama": data["nama_barang"],
            "harga": data["harga_barang"],
            "jumlah": jumlah,
            "subtotal": subtotal
        })
    promo = storage.promo_keranjang.get(username, "")
    total_setelah_diskon = total
    if promo == "THEGOAT7":
        total_setelah_diskon = total * 0.7
    elif promo == "10THEGOAT":
        total_setelah_diskon = total * 0.9
    print("\nSubtotal         : Rp", total)
    print("Kode Promo       :", promo if promo else "Tidak digunakan")
    print("Total Pembayaran : Rp", total_setelah_diskon)
    print("\n=== METODE PEMBAYARAN ===")
    for nomor, metode in enumerate(storage.payment_methods, start=1):
        print(f"{nomor}. {metode}")
    try:
        pilihan = int(input("Pilih pembayaran: "))
        if pilihan < 1 or pilihan > len(storage.payment_methods):
            print("Pilihan tidak valid.")
            return

    except ValueError:
        print("Masukkan angka.")
        return
    pembayaran = storage.payment_methods[pilihan - 1]
    konfirmasi = input("\nKonfirmasi checkout? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Checkout dibatalkan.")
        return
    for item in detail_barang:
        kode = item["kode"]
        jumlah = item["jumlah"]
        storage.barang[kode]["stok_barang"] -= jumlah
    id_transaksi = (f"TRX{len(storage.transaksi) + 1:03d}")

    data_transaksi = {
        "id_transaksi": id_transaksi,
        "username": username,
        "barang": detail_barang,
        "subtotal": total,
        "promo": promo,
        "total": total_setelah_diskon,
        "pembayaran": pembayaran,
        "status": "completed"
    }
    storage.transaksi.append(data_transaksi)
    storage.keranjang[username] = {}
    storage.promo_keranjang[username] = ""
    storage.tambah_riwayat("CHECKOUT BERHASIL: " + id_transaksi)
    print("\nCheckout berhasil!")
    print("ID Transaksi :", id_transaksi)
    print("Total Bayar  : Rp", total_setelah_diskon)

def tampil_riwayat():
    username = storage.current_user
    print("\n═══ RIWAYAT TRANSAKSI ═══")
    ditemukan = False
    for data in storage.transaksi:
        if data["username"] == username:
            ditemukan = True
            print("\n-------------------------")
            print("ID Transaksi :", data["id_transaksi"])
            print("Total        : Rp", data["total"])
            print("Pembayaran   :", data["pembayaran"])
            print("Status       :", data["status"])
            print("\nDetail barang:")
            for item in data["barang"]:
                print(
                    item["nama"],
                    "| Jumlah:", item["jumlah"],
                    "| Subtotal: Rp", item["subtotal"]
                )
    if ditemukan == False:
        print("Belum ada riwayat transaksi.")