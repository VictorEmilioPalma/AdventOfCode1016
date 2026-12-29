from pathlib import Path
 
base = Path(__file__).resolve().parent
lista = base / "input6.txt"
 
conexiones = {}
 
with open(lista, "r", encoding="utf-8") as f:
    lineas = f.read().splitlines()
 
    for linea in lineas:
        linea = linea.strip()
 
        partes = linea.split("-")
        luz = partes[0]
        vecinas = partes[1].split(",")
 
        for vecina in vecinas:
            if luz not in conexiones:
                conexiones[luz] = []
 
            if vecina not in conexiones:
                conexiones[vecina] = []
 
            conexiones[luz].append(vecina)
            conexiones[vecina].append(luz)
 
 
def calcular_distancias(inicio):
    distancias = {inicio: 0}
    pendientes = [inicio]
 
    for actual in pendientes:
        for vecina in conexiones[actual]:
            if vecina not in distancias:
                distancias[vecina] = distancias[actual] + 1
                pendientes.append(vecina)
 
    return distancias
 
 
esquinas = []
 
for luz in conexiones:
    if len(conexiones[luz]) == 2:
        esquinas.append(luz)
 
distancias_esquinas = []
 
for esquina in esquinas:
    distancias_esquinas.append(calcular_distancias(esquina))
 
lado = int(len(conexiones) ** 0.5)
 
# la luz del centro está a la misma distancia de las cuatro esquinas
for luz in conexiones:
    en_el_centro = True
 
    for distancias in distancias_esquinas:
        if distancias[luz] != lado - 1:
            en_el_centro = False
 
    if en_el_centro:
        print("la luz del centro es: ")
        print(luz)