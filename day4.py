def min_instructions(s):
    # Longitud del código de barras
    n = len(s)

    # Probamos todos los tamaños posibles de patrón:
    # 1 instrucción, 2 instrucciones, 3 instrucciones...
    for p in range(1, n + 1):

        # Aquí guardaremos los colores del patrón.
        # None significa que todavía no sabemos qué color va ahí.
        pattern = [None] * p

        # Suponemos inicialmente que el patrón es válido
        valid = True

        # Recorremos todos los colores del código original
        for i, c in enumerate(s):

            # Si encontramos '?', podemos poner cualquier color.
            # Por tanto, no necesitamos comprobarlo.
            if c == '?':
                continue

            # Calculamos qué posición del patrón corresponde
            # a este carácter.
            # El módulo (%) hace que el patrón se repita.
            j = i % p

            # Si todavía no conocemos el color de esa posición,
            # guardamos el color que acabamos de encontrar.
            if pattern[j] is None:
                pattern[j] = c

            # Si ya había un color diferente, el patrón
            # no puede reproducir correctamente el código.
            elif pattern[j] != c:
                valid = False
                break

        # Si hemos terminado sin encontrar contradicciones,
        # hemos encontrado el patrón más pequeño posible.
        if valid:
            return p


# Abrimos el archivo que contiene los códigos de barras
with open("input4.txt") as f:

    # Leemos todos los códigos y eliminamos los saltos de línea
    barcodes = [line.strip() for line in f if line.strip()]

# Calculamos las instrucciones mínimas para cada código
# y sumamos todos los resultados
total = sum(min_instructions(s) for s in barcodes)

# Mostramos el resultado
print(total)