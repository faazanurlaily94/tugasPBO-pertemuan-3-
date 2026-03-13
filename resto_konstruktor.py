# --- BAGIAN 1: KELAS RESTAURANT ---

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        # Menambahkan atribut dengan nilai default 0
        self.number_served = 0

    def describe_restaurant(self):
        print(f"\nNama Restoran: {self.restaurant_name}")
        print(f"Jenis Masakan: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Restoran {self.restaurant_name} sekarang sedang BUKA!")

    # Mengatur jumlah pelanggan yang telah dilayani
    def set_number_served(self, new_number):
        self.number_served = new_number

    # Menambah jumlah pelanggan yang telah dilayani.
    def increment_number_served(self, additional_customers):
        self.number_served += additional_customers
        print(f"Jumlah pelanggan bertambah {additional_customers}. Total sekarang: {self.number_served}.")

# --- Eksekusi ---

# 1. Buat instance
restaurant = Restaurant("Warung Mak Beng", "Masakan Bali")

# 2. Cetak jumlah pelanggan awal (default 0)
print(f"Jumlah pelanggan awal: {restaurant.number_served}")

# 3. Ubah nilai secara langsung dan cetak lagi
restaurant.number_served = 15
print(f"Jumlah pelanggan setelah diubah langsung: {restaurant.number_served}")

# 4. Panggil set_number_served() dg angka baru dan cetak nilainya
restaurant.set_number_served(50)
print(f"Jumlah pelanggan setelah set_number_served: {restaurant.number_served}")

# 5. Panggil increment_number_served() dan cetak nilainya dengan angka tambahan (misal: pelanggan hari ini)
restaurant.increment_number_served(25) # Menambah 25 pelanggan dalam sehari
print(f"Jumlah pelanggan total setelah increment: {restaurant.number_served}")

# menampilkan info restaurant
restaurant.describe_restaurant()
restaurant.open_restaurant()