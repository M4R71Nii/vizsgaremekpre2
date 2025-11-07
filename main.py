# szotar = {
#     "nev":"tibi",
#     "tantargy":"matematika",
#     "jegy": 4
# }
# print(szotar["nev"])
# for kulcs in szotar:
#     print(szotar[kulcs])

tanulok = []
with open ("data.txt" , "r" ,encoding="utf-8") as fin:
    for sor in fin:
        reszek = sor.strip().split(";")
        rekord = {
            "nev": reszek[0],
            "tantárgy": reszek[1],
            "jegy" : reszek[2]
        }
        tanulok.append(rekord)
print(tanulok)

osszeg = 0
for tanulo in tanulok:
    osszeg += tanulo["jegy"]

print(f"osztalyatlag {osszeg/len(tanulok):.2f}")

tibiosszeg = 0
tibidb = 0
for tanulo in tanulok:
    if tanulo["nev"] == "Tibi":
        tibiosszeg += tanulo["jegy"]
        tibidb += 1
print(f"Tibi átlaga: {tibiosszeg/tibidb:.2f}")



for nev in nevek:
    for tanulo in tanulok:
        if nev == tanulo["nev"]:
