# --- BAGIAN 2: KELAS USER ---
class User:
    def __init__(self, first_name, last_name, age, email, city):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.city = city
        self.login_attempts = 0  # Atribut baru dengan nilai default 0

    def describe_user(self):
        print(f"\nUser Profile:")
        print(f"Nama Lengkap: {self.first_name} {self.last_name}")
        print(f"Umur: {self.age} tahun")
        print(f"Email: {self.email}")
        print(f"city: {self.city}")

    def greet_user(self):
        print(f"Halo, {self.first_name}! Selamat datang di sistem kami.")


    print("\n--- Demonstrasi Login Attempts ---")
    # Metode untuk menambah login attempts sebesar 1
    def increment_login_attempts(self):
        self.login_attempts += 1
        print(f"Login attempts bertambah menjadi {self.login_attempts}.")

    #  Mengatur ulang nilai login_attempts menjadi 0.
    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f"Login attempts telah direset menjadi {self.login_attempts}.")


# Membuat instance dari kelas user 
user1 = User("Rangga", "Raja", 22, "ranggaraja22@gmail.com", "Malang")
user2 = User("Safwa", "Zamira", 20, "safwazamira20@gmail.com", "Bandung")
user3 = User("Sri", "Ningsih", 33, "sriningsih33@gmail.com", "Jakarta")

# Menampilkan profil dan sapaan untuk semua user
user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()

# 1. Panggil increment_login_attempts() beberapa kali
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()


# Cetak nilai login_attempts untuk memastikan nilainya
print(f"Nilai Login_attempts saat ini: {user1.login_attempts}")

# Panggil reset_login_attempts
user1.reset_login_attempts()

# Cetak nilai setelah reset
print(f"Nilai Login attempts setelah reset: {user1.login_attempts}")