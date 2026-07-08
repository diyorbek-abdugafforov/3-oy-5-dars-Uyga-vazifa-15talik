baholar = {"Ali": 85, "Vali": 92, "Zara": 78, "Kamol": 90}
max_baho = baholar[list(baholar.keys())[0]]
for baho in baholar.keys():
    if baholar[baho] > max_baho:
        max_baho = baholar[baho]
print(f"Eng katta baho: {max_baho}")