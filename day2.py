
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

print(distancia_total)


#parte 2

contador_r = 0
contador_o = 0
contador_y= 0
contador_g = 0
contador_b = 0
contador_v = 0



with open (lista, "r", encoding="utf-8") as f:

    elementos = f.read()
    elementos_list = []
    for elemento in elementos:
        elementos_list.append(elemento)

    elementos_reordenados = []

    for item in elementos_list:
        if item == "r":
            elementos_reordenados.append(item)

    for item in elementos_list:
            if item == "v":
                elementos_reordenados.append(item)

    for item in elementos_list:
            if item == "b":
                elementos_reordenados.append(item)

    for item in elementos_list:
            if item == "g":
                elementos_reordenados.append(item)

    for item in elementos_list:
            if item == "y":
                elementos_reordenados.append(item)

    for item in elementos_list:
            if item == "o":
                elementos_reordenados.append(item)









print(elementos_reordenados)

contador_distancia = 0

for item in elementos_reordenados:

     if item == "r":
          contador_distancia += 6



for item in elementos_reordenados:

     if item == "v":
          contador_distancia += 6

for item in elementos_reordenados:

     if item == "b":
          contador_distancia += 6


for item in elementos_reordenados:

     if item == "g":
          contador_distancia += 6


for item in elementos_reordenados:

     if item == "o":
          contador_distancia += 6


contador_distancia -=4
        

print(contador_distancia)

        