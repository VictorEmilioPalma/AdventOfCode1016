from pathlib import Path
 
base = Path(__file__).resolve().parent
lista = base / "input5.txt"
 
# Leemos los botones y les quitamos los corchetes
with open(lista, "r", encoding="utf-8") as f:
    botones = []
 
    for elemento in f.read().split():
        botones.append(elemento.strip("[]"))
 
 
# Diccionario con los números alcanzados (las claves no se repiten)
# Empezamos con el 0, que es lo que muestra la pantalla al principio
numeros_dict = {0: True}
actuales = [0]
 
# Como máximo se pueden pulsar 3 botones
for pulsacion in range(3):
    nuevos = []
 
    # Probamos cada botón sobre cada número de la ronda anterior
    for numero in actuales:
        for boton in botones:
 
            if boton == "oct":
                # Pasamos el número a base 8
                resultado = int(format(numero, "o"))
            elif boton == "bksp":
                # Borramos el último dígito
                resultado = numero // 10
            elif boton.startswith("*"):
                # Multiplicamos
                resultado = numero * int(boton[1:])
            elif boton.startswith("/"):
                # Dividimos redondeando hacia abajo
                resultado = numero // int(boton[1:])
            elif "->" in boton:
                # Cambiamos unos dígitos por otros
                partes = boton.split("->")
                resultado = int(str(numero).replace(partes[0], partes[1]))
            else:
                # Añadimos el dígito al final
                resultado = int(str(numero) + boton)
 
            if resultado not in numeros_dict:
                numeros_dict[resultado] = True
                nuevos.append(resultado)
 
    # En la siguiente ronda solo seguimos con los números nuevos
    actuales = nuevos
 
 
suma = 0
 
for numero in numeros_dict:
    suma += numero
 
print("la suma de todos los números es: ")
print(suma)