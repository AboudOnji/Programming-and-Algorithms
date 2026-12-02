# La parte de las funciones:
def controlador():
    global temp
    if temp > 20:
        energy = (temp - 20) * 22
        print ("La energía para enfriar es:", energy)
    else:
        energy = (20 - temp) * 22
        print ("La energía para calentar es:", energy)

# código principal
cuartos = int (input("cuantos cuartos?"))
for i in range (cuartos):
    temp = float(input("Ingrese la temperatura del ambiente"))
    controlador()