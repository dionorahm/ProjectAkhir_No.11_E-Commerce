import storage
<<<<<<< HEAD
def daftar(username, password, nama):
    username = username.strip().lower()
    if len(username) < 3:
        return False,  "Username minimal 3 karakter."
    if len(password) < 5:
        return False, "Password minimal 5 karakter."
    if username in storage.users:
        return False, "Username sudah dipakai."
    storage.users[username] = {
        "password": password,
        "nama": nama,
        "role": "customer"
    }
    storage.keranjang[username] = {}
    storage.promo_keranjang[username] = ""
    return "Registrasi berhasil."

def login(username, password):
    username = username.strip().lower()
    if username not in storage.users:
        return "Username salah"
    user = storage.users[username]
    if password != user["password"]:
        return "Password salah"
    storage.current_user = username
    return "Login sukses. Selamat datang, " + user["nama"] + "!"
=======

def register(username, password, nama):
    username = username.strip().lower()

    if len(username) < 3:
        return False, "Username minimal 3 karakter."

    if len(password) < 5:
        return False, "Password minimal 5 karakter."

    if username in storage.users:
        return False, "Username sudah dipakai."

    storage.users[username] = (password, nama)
    storage.tambah_riwayat("REGISTER: " + username)
    return True, "Registrasi berhasil."

def login(username, password):
    username = username.strip().lower()

    if username in storage.users:
        password_asli = storage.users[username][0]  
        if password == password_asli:
            storage.tambah_riwayat("LOGIN BERHASIL: " + username)
            nama = storage.users[username][1]
            return True, "Selamat datang, " + nama + "!"

    storage.tambah_riwayat("LOGIN GAGAL: " + username)
    return False, "Username atau password salah."
>>>>>>> 76ae5d5fcd8e22e4aa7ecad19a86295e186bdcaa
