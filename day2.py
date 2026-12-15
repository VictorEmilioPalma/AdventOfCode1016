
from pathlib import Path

#Parte 1 

base = Path(__file__).resolve().parent
lista = base / "input2.txt"

with open(lista, "r", encoding="utf-8") as f:
    programa = f.read().strip()

colores = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

posicion = 0 #empezamos en la posición 0
distancia_total = 0 #no hemos recorrido nada de distancia todavía

for instruccion in programa: #es decir, por cada letra en el programa

    destino = colores[instruccion] #el siguiente destino (a la distancia que está) es igual al número que nos de al buscar la instrucción del programa

    distancia = (destino - posicion) % 6 #por ejemplo si estamos en 1, y el destino es 3, viajaremos una distancia de  2
                                         #modulo 6 es porque puede que por ejemplo estemos en 4 y tengamos que viajar a 1, entonces el robot
                                         #"va hacia adelante" aunque realmente va para atrás.
                                           
    if distancia == 0:
        distancia = 6 #si la distancia es 0, entonces hay que dar una vuelta completa

    distancia_total += distancia
    posicion = destino

print(programa)
print(distancia_total)


#parte 2

base = Path(__file__).resolve().parent
lista = base / "input2.txt"

with open(lista, "r", encoding="utf-8") as f:
    programa = f.read().strip()

#reordenamos las letras:

programa_ordenado = []

for item in programa:
    if item == "r":
        programa_ordenado.append(item)

for item in programa:
    if item == "v":
            programa_ordenado.append(item)
for item in programa:
    if item == "b":
            programa_ordenado.append(item)
for item in programa:
    if item == "g":
            programa_ordenado.append(item)
for item in programa:
    if item == "y":
            programa_ordenado.append(item)
for item in programa:
    if item == "o":
            programa_ordenado.append(item)

print(programa_ordenado)
colores = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

posicion = 0 #empezamos en la posición 0
distancia_total = 0 #no hemos recorrido nada de distancia todavía

for instruccion in programa_ordenado: #es decir, por cada letra en el programa

    destino = colores[instruccion] #el siguiente destino (a la distancia que está) es igual al número que nos de al buscar la instrucción del programa

    distancia = (destino - posicion) % 6 #por ejemplo si estamos en 1, y el destino es 3, viajaremos una distancia de  2
                                         #modulo 6 es porque puede que por ejemplo estemos en 4 y tengamos que viajar a 1, entonces el robot
                                         #"va hacia adelante" aunque realmente va para atrás.
                                           
    if distancia == 0:
        distancia = 6 #si la distancia es 0, entonces hay que dar una vuelta completa

    distancia_total += distancia
    posicion = destino

print(distancia_total)