
def verificarFormatoData(data):
    verificacion=False
    data =data.strip()
    if len(data)== 10:
               if data[2] == "/" and data[5] == "/":
                  dataSeparada = data.split('/')
                  if len(dataSeparada[0])==2 and len(dataSeparada[1])==2 and len(dataSeparada[2])==4:
                     if dataSeparada[0].isdecimal() and dataSeparada[1].isdecimal() and dataSeparada[2].isdecimal():
                        verificacion=True
    return verificacion

print(verificarFormatoData("12/12/2345"))
print(int("12/12/2345"[0:2]))

def verificarNumeroData(data):
    verificacion=False
    data =data.strip()
    dataSeparada = data.split('/')