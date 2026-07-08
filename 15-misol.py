talabalar = {"Ali": 85, "Vali": 92, "Zara": 95, "Kamol": 78, "Bek": 91}
print(f"Ro'yxat: {talabalar}")
print("90 baldan yuqori ")
for ism,bal in talabalar.items():
    if bal>90:
        print(ism,end=" ")