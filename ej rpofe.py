


def verificarNumeroData(data):
    verificacion=False
    data =data.strip()
    dataSeparada = data.split('/')
    diaMes = { 1:31,
               2:28,
               3:31,
               4:30,
               5:31,
               6:30,
               7:31,
               8:31,
               9:30,
               10:31,
               11:30,
               12:31
     }
    dd =int(data[:2])
    mm=int(data[2:4])
    aaaa=int(data[4:])
    if dd > diaMes and dd < 1:



print(verificarNumeroData("12/12/2345"))