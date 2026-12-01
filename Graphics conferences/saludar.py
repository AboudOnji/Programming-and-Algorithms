# Inicial es donde tienes que dar de alta las funciones
# Variables locales
def sumar(x,y,nombre):
    z = x + y
    print ("la suma es", z)
    print ("Me dio gusto servirle", nombre)
    return z,nombre

def multiplicar(x,y):
    z = x * y
    print ("la multiplicacion es", z)
    return z

# Codigo para saludar
# Variables globales
name = input("dame tu nombre: ")
num1 = int(input("dame un numero: "))
num2 = int(input("dame otro numero: "))
la_suma,tu_nombre=sumar(num1,num2,name)

la_multiplicacion=multiplicar(num1,num2)

resultado_final = la_suma + la_multiplicacion
print ("el resultado final es ", resultado_final)
print ("Tu nombre es ", tu_nombre)
