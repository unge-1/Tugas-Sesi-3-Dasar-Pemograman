# tampilan variabel list, tuple, dictionary, dan list of dictionary 
# variabel list
Makanan = [ "Mie Gacoan","Dimsum","Seafood","Sambel Cumi"]
print("Makanan Yang Aku mawuuuuuu:", Makanan, "-", type(Makanan))

print("------------------------------------------------------")

# variabel tuple 
minuman  = ("Es Teler Teko", "Es Jeruk","Chatime")
print("Minuman Yang Aku mawuuuuuu:", minuman, "-", type(minuman))

print("-------------------------------------------------------")

#Variabel Dictionary
Harga_makanan = {
    "Mie Gacoan ": 10000,
    "Dimsum ": 25000,
    "Seafood": 100000,
    "Sambel Cumi": 35000,
}
print("Harga Makanan Yang Aku mawuuuuuu:", Harga_makanan, "-", type(Harga_makanan))

print("----------------------------------------------------------")

# Variabel List of Dictionary
Harga_minuman = [
    {"Es Teler Teko": 15000},
    {"Es Jeruk": 10000},
    {"Chatime": 20000},
]
print("Harga Minuman Yang Aku mawuuuuuu:", Harga_minuman, "-", type(Harga_minuman))