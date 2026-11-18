users = {
    "admin": ("admin123", "Administrator"),
}

riwayat = []

def tambah_riwayat(aktivitas):
    riwayat.append(aktivitas)

def tampilkan_data():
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
