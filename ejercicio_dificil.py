# Ejercicio dificil
total1 = 0
print("=== CLIENTE 1 ===")
pregunta = input("¿Quiere comida (si,no)?\n>").strip().lower()
if pregunta=="si":
    tamanio = input("Elija tamaño(chico-$1500,mediano-$2500,grande-$3500)\n>").strip().lower()
    if tamanio=="chico":
        total1 += 1500
    elif tamanio=="mediano":
        total1 += 2500
    elif tamanio=="grande":
        total1 += 3500 
    else:
        total1 += 2500
        print("Advertencia: tamaño no reconocido, se cobra precio estándar.")

pregunta = input("¿Quiere bebida (si,no)?\n>").strip().lower()
if pregunta=="si":
    temperatura = input("¿Fria o Caliente?\n>").strip().lower()
    if temperatura=="fria":
        total1 += 800
    elif temperatura=="caliente":
        total1 += 1000
    else:
        total1 += 800
        print("Advertencia: tipo no reconocido, se cobra precio estándar.")

print("Subtotal cliente 1:",total1)

total2 = 0
print("\n=== CLIENTE 2 ===")
pregunta = input("¿Quiere comida (si,no)?\n>").strip().lower()
if pregunta=="si":
    tamanio = input("Elija tamaño(chico-$1500,mediano-$2500,grande-$3500)\n>").strip().lower()
    if tamanio=="chico":
        total2 += 1500
    elif tamanio=="mediano":
        total2 += 2500
    elif tamanio=="grande":
        total2 += 3500 
    else:
        total2 += 2500
        print("Advertencia: tamaño no reconocido, se cobra precio estándar.")

pregunta = input("¿Quiere bebida (si,no)?\n>").strip().lower()
if pregunta=="si":
    temperatura = input("¿Fria o Caliente?\n>").strip().lower()
    if temperatura=="fria":
        total2 += 800
    elif temperatura=="caliente":
        total2 += 1000
    else:
        total2 += 800
        print("Advertencia: tipo no reconocido, se cobra precio estándar.")

print("Subtotal cliente 2:",total2)

total = total1+total2
print("\n=== TOTAL DEL TURNO ===")
print("Total: $",total)

if total>8000:
    print("¡Turno de alto consumo! Total supera los $8000.")
