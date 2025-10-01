("Calculadora Propinas")

costo = float(input("Costo de la cuenta: $"))
propina = float(input("Porcentaje de propina: "))
monto_propina = costo * (propina / 100)
total = costo + monto_propina

print(f"Costo: ${costo:.2f}")
print(f"Propina: ${monto_propina:.2f}")
print(f"Total a pagar: ${total:.2f}")

("Verificador de Edad para Votar")

edad = int(input("¿Cuál es tu edad? "))
if edad >= 18:
    print("¡Puedes votar!")
else:
    print("Aún no tienes edad para votar ")

("Suma de Números Pares")

N = int(input("Ingresa un número: "))
suma = 0
for i in range(1, N + 1):
    if i % 2 == 0:
        suma += i
print(f"La suma de los pares hasta {N} es: {suma}")

("Adivina el Número Secreto")
import random
secreto = random.randint(1, 100)
while True:
    intento = int(input("Adivina el número (1-100): "))
    if intento < secreto:
        print("Muy bajo")
    elif intento > secreto:
        print("Muy alto")
    else:
        print("¡Correcto!")
        break

("Contador de Vocales")

texto = input("Escribe un texto: ")
vocales = "aeiouAEIOU"
contador = 0
for letra in texto:
    if letra in vocales:
        contador += 1
print(f"Cantidad de vocales: {contador}")

("Contador de Vocales")

texto = input("Escribe un texto: ")
vocales = "aeiouAEIOU"
contador = 0
for letra in texto:
    if letra in vocales:
        contador += 1
print(f"Cantidad de vocales: {contador}")








