# Koding Casting Tipe Data
# casting dari str ke int
str_numbers = "456"
str_numbers_to_int = int(str_numbers)
print("Sebelum casting :", str_numbers, ", tipe datanya adalah", type(str_numbers))
print("Sesudah casting :", str_numbers_to_int, ", tipe datanya adalah", type(str_numbers_to_int))
# Output:
# Sebelum casting : 456 , tipe datanya adalah <class 'str'>
# Sesudah casting : 456 , tipe datanya adalah <class 'int'>

# casting dari int ke str
integer = 12345
integer_to_str = str(integer)
print("Sebelum casting :", integer, ", tipe datanya adalah", type(integer))
print("Sesudah casting :", integer_to_str, ", tipe datanya adalah", type(integer_to_str))
# Output:
# Sebelum casting : 12345 , tipe datanya adalah <class 'int'>
# Sesudah casting : 12345 , tipe datanya adalah <class 'str'>

# casting dari int ke bool
num_int = 1
num_bool = bool(num_int)
print(num_bool, type(num_bool))
num_int = 0
num_bool = bool(num_int)
print(num_bool, type(num_bool))
# Output:
# True <class 'bool'>
# False <class 'bool'>


# Koding Operator Perbandingan
print(8 == 8)   # Sama dengan
print(8 != 9)   # Tidak sama dengan
print(8 > 9)    # Lebih besar dari
print(8 < 9)    # Lebih kecil dari
print(8 <= 9)   # Lebih kecil atau sama dengan
print(9 >= 9)   # Lebih besar atau sama dengan
# Output:
# True
# True
# False
# True
# True
# True


# Koding Operator Logika
a = True
b = True
print(a and b)
print(a or b)
print(not b)
print(5 > 6 and 6 < 7)  # logika
# Output:
# True
# True
# False
# False


# Koding Operator Aritmatika
e = 8
f = 2
# Penjumlahan
jumlah = e + f
print(f"Hasil penjumlahan e dengan f adalah : {jumlah}\n")
# Pengurangan
kurang = e - f
print(f"Hasil pengurangan e dengan f adalah : {kurang}\n")
# Perkalian
kali = e * f
print(f"Hasil perkalian e dengan f adalah : {kali}\n")
# Pembagian
bagi = e / f
print(f"Hasil pembagian e dengan f adalah : {bagi}\n")
# Modulo
sisa = e % f
print(f"Sisa hasil bagi e dengan f adalah : {sisa}\n")
# Pangkat
pangkat = e ** f
print(f"Hasil e pangkat f adalah : {pangkat}\n")
# Output:
# Hasil penjumlahan e dengan f adalah : 10
#
# Hasil pengurangan e dengan f adalah : 6
#
# Hasil perkalian e dengan f adalah : 16
#
# Hasil pembagian e dengan f adalah : 4.0
#
# Sisa hasil bagi e dengan f adalah : 0
#
# Hasil e pangkat f adalah : 64


# Koding Input Output
# Input
nama = str(input("Siapa nama kamu : "))
umur = int(input("Berapa umur kamu : "))
print("Nama: ", nama)
print("Umur: ", umur)
# Contoh input:
# Siapa nama kamu : Parman
# Berapa umur kamu : 24
# Output:
# Nama:  Parman
# Umur:  24

# Output
# print biasa
print('Halo semua! Saya', nama, 'berumur', umur, 'tahun')
# Halo semua! Saya Parman berumur 24 tahun
# print format f-string
print(f'Halo semua! Saya {nama} berumur {umur} tahun')
# Halo semua! Saya Parman berumur 24 tahun
# print format (pakai %)
print('Halo semua! Saya %s berumur %d tahun' % (nama, umur))
# Halo semua! Saya Parman berumur 24 tahun

# format output tambahan
print(30*"=")
print("Program Kalkulator Suhu")
print(30*"=")
# Output:
# ==============================
# Program Kalkulator Suhu
# ==============================
