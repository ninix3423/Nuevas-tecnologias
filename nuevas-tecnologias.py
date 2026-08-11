#ejercicio 1
dia = int(input("Escriba un numero entre 1 y 5: "))

if dia == 1:
    print("Lunes")
elif dia == 2:
    print("Martes")
elif dia == 3:
    print("Miercoles")
elif dia == 4:
    print("Jueves")
elif dia == 5:
    print("Viernes")
else:
    print("Error, El numero digitado no esta entre 1 y 5")

#ejercicio 2
hora = int(input("Dijite un numero entre 1 y 23: "))
if hora == 8:
    print("Desayuno")
elif hora == 14:
    print("Comida")
elif hora == 21:
    print("Cena")
else:
    print("No toca comer")

#ejercicio 3
match hora:
    case 8:
        print("Desayuno")
    case 14:
        print("Comida")
    case 21:
        print("Cena")
    case _:
        print("No toca comer")

#ejercicio 4
mes =int(input("Digite un numero entre 1 y 12: "))
match mes:
    case 12 | 1 | 2: print("Invierno")
    case 3 | 4 | 5: print("Primavera")
    case 6 | 7 | 8: print("Verano")
    case 9 | 10 | 11: print("Otoño")
    case _: print("Error")

#ejercicio 5
num = int(input("Digite un número: "))
if num % 2 == 0:
  print(f"El numero {num} es par")
else:
  print(f"El numero {num} es impar")

print('Es PAR' if num % 2 == 0 else 'Es IMPAR')

#ejercicio 6
huevoA = 600
huevo2A = 650
huevo3A = 700

canth1A = int(input("Cantidad de huevos tipo A: "))
canth2A = int(input("Cantidad de huevos tipo AA: "))
canth3A = int(input("Cantidad de huevos tipo AAA: "))

frec = input("Es usted Cliente Frecuente? S/N: ")

dia = int(input("Digite un número entre 1 y 7, Lunes = 1, Martes = 2, para saber el día de compra: "))

canTotal = canth1A + canth2A + canth3A
valorTotal = canth1A * huevoA + canth2A * huevo2A + canth3A * huevo3A

if canTotal >= 30 and canTotal <= 45:
  desc = valorTotal * 0.1
elif canTotal >= 46 and canTotal <= 70:
  desc = valorTotal * 0.15
elif canTotal >= 71 and canTotal <= 100:
  desc = valorTotal * 0.2
elif canTotal > 100:
  desc = valorTotal * 0.25
else:
  desc = 0

if frec == 'S':
  otroDesc = valorTotal * 0.025
else:
  otroDesc = 0

pago = valorTotal - desc - otroDesc

match dia:
  case 1 | 2 | 3 | 4 | 5:
    valorFinal = pago + (pago * 0.05)
  case 6:
    valorFinal = pago - (pago * 0.05)
  case 7:
    valorFinal = pago

print(f"El valor final a pagar es: {valorFinal}")

#ejercicio 7
# range(valorInicial, valorFinal +1 -1, paso)
for i in range(100,-1,-10):
  print(i)

#ejercicio 8
for i in range(1, 11):
  print(i)

for i in range(1, 11):
  print(f"CESDE {i}")

item = 1
for i in [1, 3, 5, 7, 9, 11, 13, 15]:
  print(f"El elemento {item} es: {i} y su cuadrado es: {i**2}")
  item += 1

num = int(input("Digite un número para generar su tabla de multiplicar: "))

print(f"Tabla de multiplicar del {num}")
print("")
for i in range(1, 11):
  print(f"{num} x {i} = {num * i}") 

#ejercicio 9
#CALCULADORA DE INDICE DE MASA CORPORAL (IMC)

contador = 0

print('CALCULADORA DE INDICE DE MASA CORPORAL (IMC) \n')

while contador != 2:
    contador = int(input('Quiere calcular el IMC? 1. SI 2. No \n'))

    if contador == 1:
        estatura = float(input('Ingrese la estatura en metros: '))
        peso = float(input('Ingrese el peso en Kilogramos: '))
        resultado = round(peso/(estatura ** 2), 2)

        if resultado < 18.5:
            print(f'IMC: {resultado} = BAJO DE PESO')
        elif 18.5 < resultado < 24.99:
            print(f'IMC: {resultado} = PESO NORMAL')
        elif 25 < resultado < 30:
            print(f'IMC: {resultado} = SOBREPESO')
        elif resultado >= 30:
            print(f'IMC: {resultado} = OBESIDAD')

    elif contador == 2:
        print("Hasta Pronto")

print('Gracias por usar la calculadora de IMC')

#ejercico 10
# Clasifique 400 personas según el deporte que practica. Los deportes son: Ajedrez, Atletismo, Fútbol, Gimnasia, Natación.
print(f'CLASIFICACIÓN DE DEPORTES\n')
persona = 1
aj = 0
at = 0
fu = 0
gm = 0
nt = 0
while persona <= 5:
  print(f'Persona {persona}')
  print(f'Qué deporte practica?\n')
  print(f'1. Ajedrez\n')
  print(f'2. Atletismo\n')
  print(f'3. Fútbol\n')
  print(f'4. Gimnasia\n')
  print(f'5. Natación\n')
  dep = int(input("Digite un número entre 1 y 5: "))
  match dep:
    case 1:
      aj += 1
    case 2:
      at += 1
    case 3:
      fu += 1
    case 4:
      gm += 1
    case 5:
      nt += 1
    case _:
      print("No es un numero valido")
  persona += 1
  
print(f'{aj} personas practican Ajedrez')
print(f'{at} personas practican Atletismo')
print(f'{fu} personas practican Fútbol')
print(f'{gm} personas practican Gimnasia')
print(f'{nt} personas practican Natación')

#ejercicio 11
print(f'Escriba nombres de personas y su edad. Para finalizar digite *')
nombre = input("Escriba su nombre: ")               # Valor Inicial de la variable
edad = int(input("Escriba su edad: "))
menor = edad
nombreMenor = nombre
while nombre != '*':                                # Condición para ingresar al Ciclo
  if edad < menor:
    menor = edad
    nombreMenor = nombre
  nombre = input("Escriba su nombre: ")             # Se agrega un nuevo nombre
  edad = int(input("Escriba su edad: "))

print(f'La persona más joven es {nombreMenor} con {menor} años de edad')

#ejercicio 12
# @title Dibuja solamente los bordes del rectangulo

print("Digite el ancho y la altura del rectángulo, para dibujarlo en consola con el símbolo * ")
ancho = int(input("Digite el ancho del rectángulo: "))
altura = int(input("Digite la altura del rectángulo: "))

for i in range(altura):
    if i == 0 or i == altura - 1:
        print("-" * ancho) 
    else:
        print("|" + " " * (ancho - 2) + "|")

#ejercicio 13
def saludar(nombre):
  print("Hola estudiantes de Atenea Sistemas II")
  print("Este es el submódulo Nuevas Tecnologías para la Programación")
  print(f"Yo soy {nombre}")

nombre = input("Digite su nombre: ")
saludar(nombre)

#ejercicio 14
def resta(a=None, b=None):
  if a == None or b == None:
    print("Error, debe enviar dos números a la función")
    return  
  result = a - b
  print(f'El resultado es: {result}')

#ejercicio 15
def sumatres(a, b, c=15):
  result = a + b + c
  return result

#num1 = int(input("Digite el primer número: "))
#num2 = int(input("Digite el segundo número: "))
#num3 = int(input("Digite el tercer número: "))
print(f'El resultado de la suma es: {sumatres(25,80,50)}')