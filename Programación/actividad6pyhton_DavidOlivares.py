nombre = input("Inserta el nombre de un estudiante: ")
nota1 = float(input("Inserta la primera nota: "))
nota2 = float(input("Inserta la segunda nota: "))
nota3 = float(input("Inserta la tercera nota: "))
sumanotas = nota1 + nota2 + nota3
media = sumanotas / 3
print(f"La media de las notas es {media:.2f}")