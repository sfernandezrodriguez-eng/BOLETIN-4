


num ="      hola que tal      "


def eliminarEspacios(num):
       for c in num:
           if c == " ":
               num = num[1:]
               print(num)
           else:
               break
       for i in range(len(num)-1):
           if num[i] == " ":
               num = num[:i]
           else:
               break
       return num

print(eliminarEspacios("  hola que tal"))