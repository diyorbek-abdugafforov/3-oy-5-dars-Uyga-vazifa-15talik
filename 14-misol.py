soz = "salom dunyo"
natija = {}
for i in soz:
    if i==" ":
        print("")
    else:
        if i in natija:
            natija[i]+=1
        else:
            natija[i]=1
print(f"So'zlar: {soz}")
print(f"Natija: {natija}")
