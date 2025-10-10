num1 = float(input('digite un numero: '))
num2 = float(input('digite otro numero: '))
num3 = float(input('digite otro numero: '))

if num1 > num2:
    if num1 < num3:

        print(num3,"el tercero es mayor")
    if num1 > num3:
        print(num1,"el primero es mayor")
if num1 < num2:

    if num2 < num3:
        print(num3,"el tercero es mayor")
    if num2 > num3:
        print(num2,"el segundo es mayor")