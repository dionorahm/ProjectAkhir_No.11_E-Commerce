users = {
<<<<<<< HEAD
    "admin": {
        "password": "admin123",
        "nama": "Administrator",
        "role": "admin"
    }
}
current_user = None
barang = {}
keranjang = {}
promo_keranjang = {}
transaksi = []
kode_promo = ("THEGOAT7", "10THEGOAT")
payment_methods = (
    "Transfer Bank",
    "COD",
    "E-Wallet"
)
transaksi_status = (
    "completed",
    "cancelled"
)   
riwayat = []
=======
    "admin": ("admin123", "Administrator"),
}

riwayat = []

>>>>>>> 76ae5d5fcd8e22e4aa7ecad19a86295e186bdcaa
def tambah_riwayat(aktivitas):
    riwayat.append(aktivitas)

def tampilkan_data():
<<<<<<< HEAD
    print("\n══════ DATA PENGGUNA ══════")
    for username, data in users.items():
        print(f"{username} | {data['nama']} | {data['role']}")
    print("Total pengguna:", len(users))
    print("\n══════ DATA BARANG ══════")
    if len(barang) == 0:
        print("Belum ada barang.")
    else:
        for kode, data in barang.items():
            print(
                f"{kode} | {data['nama_barang']} | "
                f"Rp{data['harga_barang']} | "
                f"Stok: {data['stok_barang']}"
            )
    print("Total barang:", len(barang))
    print("\n══════ DATA KERANJANG ══════")
    if len(keranjang) == 0:
        print("Belum ada keranjang.")
    else:
        for username, data in keranjang.items():
            print(f"\nUsername: {username}")
            if len(data) == 0:
                print("  Keranjang kosong.")
            else:
                for kode, jumlah in data.items():
                    print(f"  Kode barang: {kode} | Jumlah: {jumlah}")
    print("\n══════ DATA TRANSAKSI ══════")
    if len(transaksi) == 0:
        print("Belum ada transaksi.")
    else:
        for data in transaksi:
            print(f"\nID       : {data['id_transaksi']}")
            print(f"Customer : {data['username']}")
            print(f"Total    : Rp{data['total']}")
            print(f"Bayar    : {data['pembayaran']}")
            print(f"Status   : {data['status']}")
            print("Barang   :")
            for item in data["barang"]:
                print(
                    f"  {item['nama']} | "
                    f"{item['jumlah']} ekor | "
                    f"Rp{item['subtotal']}"
                )
    print("\n════════════════════════════")
if __name__ == "__main__":
    tampilkan_data()
=======
    print("=== DATA USER ===")
    nomor = 1
    for username in users:
        password, nama = users[username]  # membuka isi tuple
        print(nomor, ".", username, "|", password, "|", nama)
        nomor += 1
    print("Total user:", len(users))

    print()
    print("=== RIWAYAT ===")
    if len(riwayat) == 0:
        print("(kosong)")
    else:
        for item in riwayat:
            print("-", item)

if __name__ == "__main__":
    tampilkan_data()
>>>>>>> 76ae5d5fcd8e22e4aa7ecad19a86295e186bdcaa
