ismlar = []
for i in range(5):
    ism = input(f"{i+1} - ism: ")
    ismlar.append(ism)
natija = {}
for ism in ismlar:
    if ism in natija:
        natija[ism]+=1
    else:
        natija[ism]=1

print(f"\nKiritilgan ro'yxat: {ismlar}")
print(f"Natija: {natija}")