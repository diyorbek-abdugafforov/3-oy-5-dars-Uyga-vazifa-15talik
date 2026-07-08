kitob = {"nomi": "Python", "sahifa": 300}
qiymat = input("Kalit so'z kiriting: ")
natija = kitob.get(qiymat, "Topilmadi")
print(f"Natija -> {natija}")