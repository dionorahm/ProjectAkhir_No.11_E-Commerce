import login
import storage
<<<<<<< HEAD
import crud_barang
import customer

def menu_daftar():
    print("\n══════ DAFTAR USER BARU ══════")
    username = input("Username baru   : ")
    nama = input("Nama lengkap    : ")
    password = input("Password        : ")
    konfirmasi = input("Ulangi password : ")
    if password != konfirmasi:
        print("Password tidak sama.")
        return
    pesan = login.daftar(username, password, nama)
    print(pesan)

def menu_login():
    print("\n══════ LOGIN ══════")
    username = input("Username : ")
    password = input("Password : ")
    pesan= login.login(username, password)
    print(pesan)
    if storage.current_user is not None:
        username = username.strip().lower()
        role = storage.users[username]["role"]
        if role == "admin":
            dashboard_admin()
        elif role == "customer":
            dashboard_customer()

def whoami():
    print("\n══════ INFORMASI LOGIN ══════")
    if storage.current_user is None:
        print("Status : Belum login.")
        print("Role   : Tidak ada role.")
        print(type(storage.current_user))
    else:
        username = storage.current_user
        user = storage.users[username]
        print("Status   : Sudah login.")
        print("Username :", username)
        print("Nama     :", user["nama"])
        print("Role     :", user["role"])

def dashboard_admin():
    while True:
        print("\n══════ DASHBOARD ADMIN ══════")
        print("1. Kelola Barang")
        print("2. Lihat Transaksi")
        print("3. Laporan Penjualan")
        print("4. Lihat Data Storage")
        print("0. Logout")
        pilihan = input("Pilih: ").strip()
        if pilihan.lower() == "whoami":
            whoami()
            continue
        elif pilihan == "1":
            menu_kelola_barang()
        elif pilihan == "2":
            lihat_transaksi()
        elif pilihan == "3":
            laporan_penjualan()
        elif pilihan == "4":
            storage.tampilkan_data()
        elif pilihan == "0":
            storage.current_user = None
            print("Berhasil logout.")
            break
        else:
            print("Pilihan tidak tersedia.")

def dashboard_customer():
    while True:
        print("\n══════ DASHBOARD CUSTOMER ══════")
        print("1. Lihat barang")
        print("2. Keranjang Belanja")
        print("3. Checkout")
        print("4. Riwayat Transaksi")
        print("0. Logout")
        pilihan = input("Pilih: ").strip()
        if pilihan.lower() == "whoami":
            whoami()
            continue
        elif pilihan == "1":
            crud_barang.lihat_barang()
        elif pilihan == "2":
            customer.menu_keranjang()
        elif pilihan == "3":
            customer.checkout()
        elif pilihan == "4":
            customer.tampil_riwayat()
        elif pilihan == "0":
            storage.current_user = None
            break
        else:
            print("Masukkan input yang valid!")

def main():
    while True:
        print("\n══════ GOATFARM.ID ══════")
        print("══════ | 🐐 🐏 🐐 🐏 | ══════")
        print("1. Daftar")
        print("2. Login")
        print("0. Keluar")
        pilihan = input("Pilih: ").strip()
        if pilihan.lower() == "whoami":
            whoami()
            continue
        try:
            pilihan = int(pilihan)
        except ValueError:
            print("Masukkan angka!")
            continue
        if pilihan == 1:
            menu_daftar()
        elif pilihan == 2:
            menu_login()
        elif pilihan == 0:
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak tersedia.")

def menu_kelola_barang():
    while True:
        print("\n══════ KELOLA BARANG ══════")
        print("1. Tambah Barang")
        print("2. Tampil Barang")
        print("3. Edit Barang")
        print("4. Hapus Barang")
        print("0. Kembali")
        pilihan = input("Pilih: ").strip()
        if pilihan == "1":
            crud_barang.tambah_barang()
        elif pilihan == "2":
            crud_barang.tampil_barang()
        elif pilihan == "3":
            crud_barang.edit_barang()
        elif pilihan == "4":
            crud_barang.hapus_barang()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak tersedia.")

def lihat_transaksi():
    transaksi = storage.transaksi
    print("\n══════ DAFTAR TRANSAKSI ══════")
    if len(transaksi) == 0:
        print("Belum ada transaksi.")
        return
    for data in transaksi:
        try:
            print("════════════════════════════════════")
            print("ID Transaksi :", data["id_transaksi"])
            print("Username     :", data["username"])
            print("Total        : Rp", data["total"])
            print("Pembayaran   :", data["pembayaran"])
            print("Status       :", data["status"])
            print("\nDetail Barang:")
            for item in data["barang"]:
                print(f"{item['kode']}. | Nama: {item['nama']} | Jumlah: {item['jumlah']} | Harga: Rp{item['harga']} | Subtotal: Rp{item['subtotal']}")
        except (KeyError, TypeError):
            print("Data transaksi tidak valid")
    print("\n════════════════════════════════════")

def laporan_penjualan():
    transaksi = storage.transaksi
    print("\n══════ LAPORAN PENJUALAN GOATFARM.ID ══════")
    total_transaksi_berhasil = 0
    total_transaksi_batal = 0
    total_barang_terjual = 0
    total_pendapatan = 0
    if len(transaksi) == 0:
        print("Belum ada transaksi.")
        return
    for data in transaksi:
        try: 
            if data["status"] == "completed":
                total_transaksi_berhasil += 1
                total_pendapatan += data["total"]
                for item in data["barang"]:
                    total_barang_terjual += item["jumlah"]
            elif data["status"] == "cancelled":
                total_transaksi_batal += 1
        except (KeyError, TypeError):
            print("Data transaksi tidak valid")
            continue
    print("\nTotal transaksi berhasil :", total_transaksi_berhasil)
    print("Total transaksi dibatalkan:", total_transaksi_batal)
    print("Total kambing terjual     :", total_barang_terjual)
    print("Total pendapatan          : Rp", total_pendapatan)
    print("══════════════════════════════════════════")

if __name__ == "__main__":
    main()
=======

def menu_register():
    username = input("Username baru: ")
    nama = input("Nama lengkap : ")
    password = input("Password     : ")
    konfirmasi = input("Ulangi password: ")

    if password != konfirmasi:
        print("Password tidak sama.")
        return
    
    berhasil, pesan = login.register(username, password, nama)
    print(pesan)

def menu_login():
    username = input("Username: ")
    password = input("Password: ")

    berhasil, pesan = login.login(username, password)
    print(pesan)

def main():
    while True:
        print()
        print("=== MENU ===")
        print("1. Register")
        print("2. Login")
        print("3. Lihat data storage")
        print("4. Keluar")

        try:
            pilihan = int(input("Pilih: "))
        except ValueError:
            print("Masukkan angka saja!")
            continue

        if pilihan == 1:
            menu_register()
        elif pilihan == 2:
            menu_login()
        elif pilihan == 3:
            storage.tampilkan_data()
        elif pilihan == 4:
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak ada.")

main()
>>>>>>> 76ae5d5fcd8e22e4aa7ecad19a86295e186bdcaa
