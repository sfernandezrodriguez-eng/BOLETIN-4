
nome = str(input('digite el nombre del articulo: '))
ventas = float(input('digite la cantidad de ventas anuales del articulo: '))

if ventas <= 100:
    print(nome, "las ventas son bajas")

if ventas > 100 and ventas <= 500:
    print(nome, "las ventas son medias")
if ventas > 500 and ventas <= 1000:
    print(nome, "las ventas son altas")
if ventas > 1000:
    print(nome, "las ventas son de primera necesidad")

