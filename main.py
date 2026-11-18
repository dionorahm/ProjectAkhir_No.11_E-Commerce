import login
import storage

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
