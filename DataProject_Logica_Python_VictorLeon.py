# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.

def contar_frecuencias(cadena):
    texto = cadena.replace(" ", "")
    frecuencias = {}
    for letra in texto:
        if letra in frecuencias:
            frecuencias[letra] += 1
        else:
            frecuencias[letra] = 1
    return frecuencias

saludo = "Hola mundo"
print(contar_frecuencias(saludo))

# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()
mi_lista = [1, 2, 3, 4, 5, 6]
doble = list(map(lambda x: x * 2, mi_lista))
print(doble)

# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
palabras = ["pelota", "teclado", "tortilla", "monitor"]
objetivo = "pe"
for palabra in palabras:
        print(palabra)

for palabra in palabras:
    if objetivo in palabra:
        print(palabra)

resultado = []
for palabra in palabras:
     if objetivo in palabra:
          resultado.append(palabra)

print(resultado)

# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()
lista1 = [1, 2, 3, 4, 5, 6]
lista2 = [1, 3, 5, 7, 9, 11]

comparar = list(map(lambda x, y: x - y, lista1,lista2))
print(comparar)

# 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). 
    # La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. 
    # Devuelve una tupla con la media y el estado ("aprobado" o "suspenso").
def evaluar_notas(lista, nota_aprobado=5):
    media = sum(lista) / len(lista)
    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
    return (media, estado)  

notas = [3, 4, 7, 1]
print(evaluar_notas(notas))
print(evaluar_notas(notas, 7))

# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
     if n == 1:
          return 1
     else:
          return n * factorial(n - 1)

factorial(4)

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()
lista_tuplas = ("Hola", "Victor"), ("Hola", "Juan"), ("Hola", "Pepe")

lista_string = list(map(lambda t: " ".join(t), lista_tuplas))
print(lista_string)

# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Maneja excepciones si el usuario ingresa valores no numéricos o intenta dividir por cero.
try:
     num1 = float(input("Introduce el primer número: "))
     num2 = float(input("Introduce el segundo número: "))
     resultado = num1 / num2
     print(f"El resultado de la división es: {resultado}")
except ValueError:
     print("X Error: Debes introducir un número válido.")
except ZeroDivisionError:
     print("X Error: No se puede dividir entre cero.")

# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa filter()
lista_animales = ["Perro", "Gato", "Mapache", "León", "Tigre", "Jirafa", "Oso", "Orangutan","Serpiente Pitón", "Camaleón", "Cocodrilo"]
prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
resultado = list(filter(lambda animal: animal not in prohibidas, lista_animales))

print(resultado)

# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error.
numeros = [1, 2, 3, 4, 5, 6, 7, 8]

def calcular_promedio(numeros):
     if not numeros:
          raise Exception("La lista está vacía")
     media = sum(numeros) / len(numeros)
     return media

try:
    print(calcular_promedio(numeros))
    print(calcular_promedio([]))
except Exception as e:
    print("Error:", e)

# 11. Escribe un programa que pida al usuario su edad. Maneja excepciones si el valor no es numérico o está fuera del rango 0–120.
try:
     edad = int(input("Introduce tu edad: "))
     if edad < 0 or edad > 120:
          print("La edad no está en el rango permitido (0-120).")
     else:
          print(f"Tu edad es {edad}")
except ValueError:
     print("El valor introducido no es válido, introduce un número.")

# 12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra. Usa map()
def longitudes_palabras(frase):
     palabras = frase.split()
     return list(map(len, palabras))

try:
     frase = input("Escribe una frase: ")
     resultado = longitudes_palabras(frase)
     print(resultado)
except Exception as e:
     print("Error:", e)

# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas, sin repetidas. Usa map()
def convertir(caracteres):
    caracteres_unicos = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), caracteres))

print(convertir("abc"))

# 14. Crea una función que retorne las palabras de una lista que comiencen con una letra específica. Usa filter()
def comienzan_con(palabras, letra):
    return list(filter(lambda palabra: palabra.startswith(letra), palabras))

palabras = ["perro", "gato", "rayo", "pez", "robar"]
print(comienzan_con(palabras, "r"))

# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
def numeros = [1, 2, 3, 4, 5]

resultado = list(map(lambda x: x + 3, numeros))
print(resultado)  

# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras más largas que n. Usa filter()
def palabras_largas(texto, n):
     palabras = texto.split()
     resultado = filter(lambda palabra: len(palabra) > n, palabras)
     return list(resultado)

# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Usa reduce()
# Ejemplo: [5,7,2] -> 572
from functools import reduce

def lista_numeros(lista):
     return reduce(lambda x, y: x * 10 + y, lista)

print(lista_numeros([1, 2, 3]))

# 18. Escribe un programa que cree una lista de diccionarios de estudiantes (nombre, edad, calificación) y use filter para extraer los que tengan calificación >= 90.
estudiantes = [
     {'nombre': 'Juan', 'edad': 25, 'calificacion': 95},
     {'nombre': 'Miguel', 'edad': 23, 'calificacion': 62},
     {'nombre': 'Lucía', 'edad': 21, 'calificacion': 88},
     {'nombre': 'Carlos', 'edad': 24, 'calificacion': 91},
     {'nombre': 'Sofía', 'edad': 22, 'calificacion': 97},
     {'nombre': 'Laura', 'edad': 20, 'calificacion': 76},
     {'nombre': 'Andrés', 'edad': 26, 'calificacion': 90}
]

estudiantes_filtrados = list(filter(lambda x: x['calificacion'] >= 90, estudiantes))

print(estudiantes_filtrados)

# 19. Crea una función lambda que filtre los números impares de una lista dada.
def lista_numeros(lista):
     numeros_impares = list(filter(lambda x: x % 2 == 1, lista))
     return numeros_impares

lista = [1, 2, 3, 6, 7, 9, 12]

print(lista_numeros(lista))


# 20. Para una lista con elementos int y string obtén una nueva lista sólo con los int. Usa filter()
lista_mixta = [1, 'hola', 3, 'adiós', 7, 'python', 10]

solo_enteros = list(filter(lambda x: type(x) == int, lista_mixta))

print(solo_enteros)

# 21. Crea una función que calcule el cubo de un número dado mediante una lambda.
cubo = lambda x: x**3

print(cubo(3))

# 22. Dada una lista numérica, obtén el producto total de los valores. Usa reduce()
from functools import reduce

numeros = [2, 3, 4]

producto_total = reduce(lambda x, y: x * y, numeros)

print(producto_total)

# 23. Concatena una lista de palabras. Usa reduce()
from functools import reduce

palabras = ['Hola', ' ', 'mundo', ' ', 'desde', ' ', 'Python']

frase = reduce(lambda x, y: x + y, palabras)

print(frase)

# 24. Calcula la diferencia total en los valores de una lista. Usa reduce()
from functools import reduce

numeros = [100, 20, 10, 5]

diferencia_total = reduce(lambda x, y: x - y, numeros)

print(diferencia_total)

# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(cadena):
    return len(cadena)

print(contar_caracteres("Python es brutal"))

# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.
resto = lambda x, y: x % y

print(resto(10, 3))

# 27. Crea una función que calcule el promedio de una lista de números.
def promedio(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)

print(promedio([5, 8, 10]))

# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

print(primer_duplicado([1, 2, 3, 4, 2, 5]))
print(primer_duplicado([1, 2, 3]))

# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#', excepto los últimos cuatro.
def enmascarar(variable):
     texto = str(variable)

     if len(texto) <= 4:
          return texto # No hace falta oclutarlo si tiene 4 o menos
     oculto = "#" * (len(texto) - 4)
     visibles = texto[-4:]

     return oculto + visibles

print(enmascarar("123456789"))
print(enmascarar(678))
print(enmascarar("70360468F"))

# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def son_anagramas(palabra1, palabra2):
     palabra1 = palabra1.lower()
     palabra2 = palabra2.lower()

     return sorted(palabra1) == sorted(palabra2)

palabra1 = "Roma"
palabra2 = "Amor"

if son_anagramas(palabra1, palabra2):
     print(f'"{palabra1}" y "{palabra2}" SON anagramas.')
else:
     print(f'"{palabra1}" y "{palabra2}" NO son anagramas.')

# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en esa lista. 
# Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se lanza una excepción.
def buscar_nombre():
     entrada = input("Introduce los nombres separados por comas: ")
     nombres = entrada.split(",")
     
     nombre_a_buscar = input("Introduce el nombre que quieres buscar: ")
     
     if nombre_a_buscar in nombres:
         print(f' "{nombre_a_buscar}" fue encontrado en la lista.')
     else:
         raise ValueError("Error: El nombre no se encuentra en la lista.")

buscar_nombre()

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y devuelva el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
empleados = [
    {"nombre": "Ana García", "puesto": "Marketing"},
    {"nombre": "Juan Pérez", "puesto": "Ventas"},
    {"nombre": "Lucía Torres", "puesto": "Recursos Humanos"},
    {"nombre": "Carlos Sánchez", "puesto": "Finanzas"},
    {"nombre": "María López", "puesto": "Desarrollo"},
    {"nombre": "Raúl Fernández", "puesto": "Soporte Técnico"},
    {"nombre": "Elena Martín", "puesto": "Diseño"},
    {"nombre": "Sergio Díaz", "puesto": "Logística"},
    {"nombre": "Patricia Romero", "puesto": "Atención al cliente"}
]

def buscar_empleado(nombre, empleados):
     for empleado in empleados:
          if empleado["nombre"] == nombre:
               return empleado["puesto"]
          return "La persona NO trabaja aquí"

print(buscar_empleado("Carlos Sánchez", empleados))
print(buscar_empleado("Chiquito de la Calzada", empleados))

# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
lista1 = [1, 2, 3, 4, 5]
lista2 = [7, 8, 9, 10, 15]

def sumar_elementos(lista1, lista2):
     return list(map(lambda x: x[0] + x[1], zip(lista1, lista2)))

print(sumar_elementos(lista1, lista2))
     
# 34. Crea la clase Arbol, define un árbol genérico con un tronco y ramas como atributos. 
# Los métodos disponibles son: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama e info_arbol.
# El objetivo es implementar estos métodos para manipular la estructura del árbol.

# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las mismas.

# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.
class Arbol:
     def __init__(self):
        self.tronco = 1
        self.ramas = []
        print("🌱 Árbol creado: tronco = 1, sin ramas.")

    def crecer_tronco(self):
        self.tronco += 1
        print("🌳 El tronco ha crecido. Longitud actual:", self.tronco)

    def nueva_rama(self):
        self.ramas.append(1)
        print("🌿 Nueva rama añadida. Total de ramas:", len(self.ramas))

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]
        print("🌿 Todas las ramas han crecido. Longitudes actuales:", self.ramas)

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            rama_eliminada = self.ramas.pop(posicion)
            print(f"🪓 Rama en posición {posicion} eliminada (longitud {rama_eliminada}).")
        else:
            print("❌ Posición inválida. No se ha eliminado ninguna rama.")

    def info_arbol(self):
        print("\n🌳 Información del árbol:")
        print("→ Longitud del tronco:", self.tronco)
        print("→ Número de ramas:", len(self.ramas))
        print("→ Longitudes de las ramas:", self.ramas)

# Caso de uso:
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.quitar_rama(2)
arbol.info_arbol()

# 35. Crea la clase UsuarioBanco, representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente. 
# Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y agregar dinero al saldo.

# Código a seguir:
# - Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False.
# - Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no poder hacerse.
# - Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual. Lanzará un error en caso de no poder hacerse.
# - Implementar el método agregar_dinero para agregar dinero al saldo del usuario.

# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente=True):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene suficiente saldo para retirar {cantidad}€.")
        self.saldo -= cantidad
        print(f"{self.nombre} ha retirado {cantidad}€. Nuevo saldo: {self.saldo}€")

    def transferir_dinero(self, otro_usuario, cantidad):
        if cantidad > otro_usuario.saldo:
            raise ValueError(f"{otro_usuario.nombre} no tiene suficiente saldo para transferir {cantidad}€.")
        otro_usuario.saldo -= cantidad
        self.saldo += cantidad
        print(f"{otro_usuario.nombre} ha transferido {cantidad}€ a {self.nombre}.")
        print(f"Saldo de {otro_usuario.nombre}: {otro_usuario.saldo}€")
        print(f"Saldo de {self.nombre}: {self.saldo}€")

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad
        print(f"{self.nombre} ha agregado {cantidad}€. Nuevo saldo: {self.saldo}€")

# Caso de uso:
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

bob.agregar_dinero(20)
alicia.transferir_dinero(bob, 80)
alicia.retirar_dinero(50)

# 36. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: 
# contar_palabras, reemplazar_palabras, eliminar_palabra.
# Estas opciones son otras funciones que tenemos que definir primero y llamar dentro de la función procesar_texto.

# Código a seguir:
# - Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene que devolver un diccionario.
# - Crear una función reemplazar_palabras para reemplazar una palabra original del texto por una palabra nueva. Tiene que devolver el texto con el reemplazo de palabras.
# - Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra eliminada.
# - Crear la función procesar_texto que tome un texto, una opción (entre "contar", "reemplazar", "eliminar") y un número de argumentos variable según la opción indicada.

# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto.
def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}
    for palabra in palabras:
        palabra = palabra.lower().strip(".,!?¡¿")
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo

def reemplazar_palabras(texto, original, nueva):
    return texto.replace(original, nueva)

def eliminar_palabra(texto, palabra_a_eliminar):
    palabras = texto.split()
    nuevas_palabras = [p for p in palabras if p != palabra_a_eliminar]
    return " ".join(nuevas_palabras)

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Debes proporcionar la palabra original y la nueva.")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Debes proporcionar la palabra a eliminar.")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError("Opción no válida. Usa: contar, reemplazar o eliminar.")

# Caso de uso:
texto = "Hola mundo hola mundo hola universo"

print("Contar:")
print(procesar_texto(texto, "contar"))

print("\nReemplazar 'hola' por 'hey':")
print(procesar_texto(texto, "reemplazar", "hola", "hey"))

print("\nEliminar 'mundo':")
print(procesar_texto(texto, "eliminar", "mundo"))

# 37. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.
try:
    hora = int(input("Introduce la hora en formato 24h (0-23): "))
    
    if (hora >= 21 and hora <= 23) or (hora >= 0 and hora < 8):
        print("Es de noche.")
    elif hora >= 8 and hora < 12:
        print("Es de día.")
    elif hora >= 12 and hora < 21:
        print("Es de tarde.")
    else:
        print("Hora inválida. Introduce un número entre 0 y 23.")
except ValueError:
    print("❌ Eso no es una hora válida. Introduce un número del 0 al 23.")

# 38. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
# Las reglas de calificación son:
# - 0 – 69 → insuficiente
# - 70 – 79 → bien
# - 80 – 89 → muy bien
# - 90 – 100 → excelente
calificacion = int(input("Introduce la calificación del alumno (0-100): "))

if calificacion < 0 or calificacion > 100:
    print("Calificación inválida. Debe estar entre 0 y 100.")
elif calificacion <= 69:
    print("Calificación: insuficiente")
elif calificacion <= 79:
    print("Calificación: bien")
elif calificacion <= 89:
    print("Calificación: muy bien")
else:
    print("Calificación: excelente")

# 39. Escribe una función que tome dos parámetros:
# - figura (una cadena que puede ser "rectangulo", "triangulo" o "circulo")
# - datos (una tupla con los datos necesarios para calcular el área de la figura)
import math

def calcular_area(figura, datos):
    figura = figura.lower()

    if figura == "rectangulo":
        base, altura = datos
        return base * altura

    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2

    elif figura == "circulo":
        radio, = datos
        return math.pi * (radio ** 2)

    else:
        return "❌ Figura no reconocida. Usa: rectangulo, triangulo o circulo."

print(calcular_area("rectangulo", (5, 10)))
print(calcular_area("triangulo", (6, 4)))
print(calcular_area("circulo", (3,)))
print(calcular_area("hexagono", (3, 6)))
     

# 40. Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento.

# El programa debe hacer lo siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (mayor a cero).
# 5. Muestra el precio final de la compra, con o sin descuento.
# 6. Utiliza estructuras de control de flujo como if, elif y else.
precio_original = float(input("Introduce el precio original del artículo: "))
tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

if tiene_cupon == "sí" or tiene_cupon == "si":
    valor_cupon = float(input("Introduce el valor del cupón: "))
    if valor_cupon > 0:
        precio_final = precio_original - valor_cupon
        print(f"Se ha aplicado un descuento de {valor_cupon}€.")
    else:
        print("El cupón no es válido. Se aplicará el precio original.")
        precio_final = precio_original
else:
    precio_final = precio_original

print(f"El precio final de tu compra es: {precio_final:.2f}€")


