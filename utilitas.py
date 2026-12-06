
# utilitas.py - fungsi bantu

def format_hasil(operasi, a, b, hasil):
    return f"{a} {operasi} {b} = {hasil}"


# Fungsi untuk menghitung pangkat
def pangkat(a, b):
    return a ** b


# Fungsi untuk menghitung modulus
def modulus(a, b):
 if b == 0:
    return "Error: modulus dengan nol" 
 return a % b


# Penulis: Choii
