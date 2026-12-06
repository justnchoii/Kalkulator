
from utilitas import format_hasil, pangkat, modulus

# Fungsi untuk melakukan penjumlahan
def tambah(a, b):
    return a + b


# Fungsi untuk melakukan pengurangan
def kurang(a, b):
    return a - b


# Fungsi untuk melakukan pembagian
def bagi(a, b):
    return round(a / b, 2)


# Fungsi untuk menghitung akar
def akar(a):
    if a < 0:
        return "Error: akar bilangan negatif"
    return round(a ** 0.5, 2)


# Fungsi untuk melakukan perkalian
def kali(a, b):
    return a * b


# Fungsi untuk mencari nilai maksimum
def maksimum(a, b):
    return max(a, b)


# Menjalankan program kalkulator
if __name__ == "__main__":
    print("Kalkulator Versi A")
    print("2 + 3 =", tambah(2, 3))
    print("5 - 2 =", kurang(5, 2))
    print("6 / 2 =", bagi(6, 2))
    print("4 * 3 =", kali(4, 3))
    print("Maksimum dari 8 dan 5 =", maksimum(8, 5))
    print(format_hasil("^", 2, 10, pangkat(2, 10)))
    print(format_hasil("%", 17, 5, modulus(17, 5)))
    print("akar 16 =", akar(16))
