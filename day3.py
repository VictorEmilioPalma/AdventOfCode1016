with open("input3.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

n = len(grid)
m = len(grid[0])

# Representar cada fila como una bitmask
masks = []
for row in grid:
    mask = 0
    for j, cell in enumerate(row):
        if cell == '#':
            mask |= 1 << j
    masks.append(mask)

answer = 0

# Probar cada longitud de cuadrado posible
for d in range(1, min(n, m)):
    for r in range(n - d):

        # Columnas que contienen árboles en ambas filas
        common = masks[r] & masks[r + d]

        # Contar pares de columnas separadas por d
        answer += (common & (common >> d)).bit_count()

print(answer)
