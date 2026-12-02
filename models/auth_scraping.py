import csv
import os

class User:
    def __init__(self, email, password):
        self.email = email
        self.password = password

class KontrolAutentikasi:
    def __init__(self):
        # Simulasi database user
        self.users = [User("admin@gmail.com", "12345")]

    def cariUser(self, email):
        for user in self.users:
            if user.email == email:
                return user
        return None

    def validasiData(self, email, password):
        user = self.cariUser(email)
        if user and user.password == password:
            return {"status": "berhasil", "pesan": "Login berhasil"}
        return {"status": "gagal", "pesan": "Email atau password salah"}

class KontrolScraping:
    def mulaiScraping(self, nama_game, jumlah):
        # Simulasi pengambilan data ulasan dari Playstore
        data_ulasan = [
            {"game": nama_game, "ulasan": f"Game {nama_game} sangat seru dan grafiknya bagus!", "rating": 5},
            {"game": nama_game, "ulasan": "Sering lag setelah update terbaru", "rating": 2}
        ][:int(jumlah)]
        self.simpanUlasan(data_ulasan)
        return data_ulasan

    def simpanUlasan(self, data_ulasan, filename="ulasan_playstore.csv"):
        os.makedirs("data", exist_ok=True)
        filepath = os.path.join("data", filename)
        with open(filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["game", "ulasan", "rating"])
            writer.writeheader()
            writer.writerows(data_ulasan)
        return filepath