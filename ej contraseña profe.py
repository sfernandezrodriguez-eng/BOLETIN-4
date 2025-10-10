



def verificarFormatoNumeros(Num):
    verificacion=False
    if len(Num) >= 6 and len(Num) <= 12:

          if Num.isdecimal() :
                verificacion=True
    return verificacion

print(verificarFormatoNumeros("123456789"))


def generarContraseña(Num):
    if verificarFormatoNumeros(Num) == True :
        import random
        import string
        from random import choice

        simbolos_disponibles = ".-!@#$%^&*()_+"
        cadena_aleatoria = ["1234567890","abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
        simbolo_aleatorio = random.choice(simbolos_disponibles)
        longitud_deseada = 20
        cadena_aleatoria = "".join(choice(string.ascii_letters) for i in range(longitud_deseada))
        print((cadena_aleatoria),random.randint(0,999999),(simbolo_aleatorio))



if verificarFormatoNumeros("123456789") == True :
    print(generarContraseña("123456789"))

else:
        print("El numero es incorrecto")




