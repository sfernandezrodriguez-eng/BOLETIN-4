import random
def xeradorContrasinais(n):
    l = ["1234567890","abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
    i=0
    while i<n:
        tipo = random.randint(0,3)
        iSim = random.randint(0,len(l[tipo])-1)
        contrasinal = contrasinal + l[tipo][iSim]
        i+=1
    return contrasinal


while True:
    n = int(input("Introduce a lonxitude da contrasinal (0 para salir): "))
    if n >= 6 and n <= 12:
        print(xeradorContrasinais(n))
    elif n == 0:
        break
    else:
        print("La longitud es incorrecta, tiene que ser un numero entre 6 y 12")