from pathlib import Path

base = Path(__file__).resolve().parent
lista = base / "input1.txt"

id_dict = {}

with open(lista, "r", encoding="utf-8") as f:
    numeros = f.read().splitlines()

    for elemento in numeros:
        elemento = elemento.strip()

        if elemento in id_dict:
            id_dict[elemento] += 1
        else:
            id_dict[elemento] = 1



repetidos7 = []
repetidos6 = []
repetidos5 = []

repetidos1 = []
repetidos2 = []
repetidos3 = []


for elemento in id_dict:
    if id_dict[elemento] == 7:
        repetidos7.append(elemento)

for elemento in id_dict:
    if id_dict[elemento] == 6:
        repetidos6.append(elemento)

for elemento in id_dict:
    if id_dict[elemento] == 5:
        repetidos5.append(elemento)

for elemento in id_dict:
    if id_dict[elemento] == 1:
        repetidos1.append(elemento)

for elemento in id_dict:
    if id_dict[elemento] == 2:
        repetidos2.append(elemento)

for elemento in id_dict:
    if id_dict[elemento] == 3:
        repetidos3.append(elemento)

print("los más repetidos: ")
print(repetidos7)
print(repetidos6)

print("los menos repetidos: ")

print(repetidos1)
print(repetidos2)
print(repetidos3)


