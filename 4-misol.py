sozlar = ["olma", "banan", "olma", "uzum", "banan"]
print(f"Berilgan ro'yxat: {sozlar}")
takroriy_sozlar_soni = 0
tekshirilganlar = []  
for soz in sozlar:
    if sozlar.count(soz) > 1 and soz not in tekshirilganlar:
        takroriy_sozlar_soni += 1
        tekshirilganlar.append(soz)  
print(f"Takroriy so'zlar soni: {takroriy_sozlar_soni}")