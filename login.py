import storage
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