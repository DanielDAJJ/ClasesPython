# Python Fundamentals

Este proyecto reúne conceptos básicos de Python aprendidos en `main.py`, con ejemplos prácticos para comprender el uso de variables, cadenas, estructuras de datos, condiciones, ciclos y funciones.

## 1. Hola mundo

```python
print('Hola mundo')
```

Es la forma más simple de mostrar un mensaje en la consola.

## 2. Variables

Las variables permiten guardar información para usarla después.

```python
nombre = 'Daniel'
apellido = 'Jaimes'
nombre_completo = f'{nombre} {apellido}'

print(f'Hola {nombre_completo}')
print(type(nombre))
```

En Python puedes guardar texto, números y otros tipos de datos en variables.

## 3. Métodos para strings

Los strings tienen varios métodos útiles:

- `len()`: devuelve la longitud del texto
- `find()`: busca una cadena dentro de otra
- `capitalize()`: pone la primera letra en mayúscula
- `upper()`: convierte a mayúsculas
- `lower()`: convierte a minúsculas
- `isdigit()`: verifica si es un número
- `isalpha()`: verifica si son solo letras
- `count()`: cuenta coincidencias
- `replace()`: reemplaza texto por otro

```python
nombre = 'daniel'
print(len(nombre))
print(nombre.find('i'))
print(nombre.capitalize())
print(nombre.upper())
print(nombre.lower())
print(nombre.isdigit())
print(nombre.isalpha())
print(nombre.count('i'))
print(nombre.replace('a', 'i'))
```

## 4. Conversión de tipos

Python permite convertir datos entre tipos:

- `int()`: convierte a entero
- `str()`: convierte a texto
- `float()`: convierte a decimal

```python
numero = float('3.14')
print(int(numero))
print(str(numero))
```

## 5. Entrada de datos

La función `input()` permite recibir información desde el usuario.

```python
nombre = input('Cual es tu nombre amig@?')
edad = int(input('Cual es tu edad amig@?'))
altura = float(input('Cual es tu altura amig@?'))

print(f'Hola {nombre}, tu edad es {edad} y mides {altura}')
```

## 6. Funciones matemáticas

Python puede trabajar con operaciones matemáticas usando el módulo `math`.

```python
import math

PI = -3.14
x = 2
y = 1
z = 3

print(round(PI))
print(math.ceil(PI))
print(math.floor(PI))
print(abs(PI))
print(math.pow(PI, 2))
print(math.sqrt(420))
print(max(x, y, z))
print(min(x, y, z))
```

Algunas funciones útiles:

- `round()`: redondea
- `ceil()`: redondea hacia arriba
- `floor()`: redondea hacia abajo
- `abs()`: valor absoluto
- `pow()`: potencia
- `sqrt()`: raíz cuadrada
- `max()` y `min()`: máximo y mínimo

## 7. Manipulación de cadenas

Se pueden extraer porciones de texto con slicing.

```python
nombre_completo = 'Daniel Jaimes'
primer_nombre = nombre_completo[:6]
apellido = nombre_completo[7:]

print(primer_nombre)
print(apellido)
```

También se puede usar `slice()` para cortar cadenas de manera más dinámica:

```python
website = 'https://www.google.com'
slice = slice(12, -4)
print(website[slice])
```

## 8. Condicionales `if`

Las instrucciones `if` permiten ejecutar bloques de código solo cuando se cumple una condición.

```python
edad = int(input('Digita tu edad: '))

if edad == 100:
    print('Eres antiquisimo')
elif edad >= 18:
    print('Eres mayor de edad, puedes ingresar')
else:
    print('Eres menor de edad, acceso denegado')
```

## 9. Operadores lógicos

Los operadores lógicos sirven para comparar varias condiciones:

- `and`: ambas condiciones deben cumplirse
- `or`: al menos una debe cumplirse

```python
temperatura = int(input('Cual es la temperatura afuera? '))

if temperatura >= 0 and temperatura <= 30:
    print('La temperatura es adecuada hoy')
elif temperatura < 0 or temperatura > 30:
    print('La temperatura no es adecuada')
```

## 10. Bucles `while` y `for`

### `while`

Un ciclo `while` se ejecuta mientras la condición siga siendo verdadera.

### `for`

Un ciclo `for` se ejecuta un número determinado de veces.

### Bucles anidados

Cuando un ciclo se encuentra dentro de otro, el interior se ejecuta antes que el exterior.

```python
fila = int(input('Cuantas filas quieres? '))
columna = int(input('Cuantas columnas quieres? '))
simbolo = input('Ingrese un simbolo: ')

for i in range(fila):
    for j in range(columna):
        print(simbolo, end='')
    print()
```

## 11. `break`, `continue` y `pass`

Estos comandos controlan el flujo de los bucles:

- `break`: corta el ciclo
- `continue`: salta a la siguiente iteración
- `pass`: deja el lugar vacío y continúa normalmente

## 12. Listas

Las listas permiten almacenar varios elementos en una sola variable.

```python
comida = ['pizza', 'hamburguesa', 'hotdog', 'pasta']
comida[0] = 'lasagna'

comida.append('pollito')
comida.remove('hamburguesa')
comida.pop()
comida.insert(0, 'red velvet')
comida.sort()
comida.clear()

for item in comida:
    print(item)
```

Métodos útiles:

- `append()`: agrega un elemento al final
- `remove()`: elimina un elemento específico
- `pop()`: elimina el último elemento
- `insert()`: inserta en una posición
- `sort()`: ordena la lista
- `clear()`: elimina todo

## 13. Listas 2D

Las listas multidimensionales contienen otras listas dentro de ellas.

```python
bebidas = ['cafe', 'soda', 'te']
cena = ['pizza', 'hamburguesa', 'hotdog']
postres = ['pastel', 'helado']

comida = [bebidas, cena, postres]

print(comida)
print(comida[2][1])
```

## 14. Tuplas

Las tuplas son colecciones ordenadas e inmutables.

```python
estudiantes = ('Dani', 22, 'M', 'Pau', 21, 'f')

print(estudiantes.count('Dani'))
print(estudiantes.index('Pau'))

for estudiante in estudiantes:
    print(estudiante)
```

Son útiles cuando se desea guardar datos que no deben cambiar.

## 15. Sets

Los sets almacenan elementos sin duplicados y sin mantener necesariamente un orden.

```python
utensilio = {'tenedor', 'cuchara', 'cuchillo'}
platos = {'plato', 'bowl', 'taza', 'cuchara'}

utensilio.add('cucharita')
utensilio.remove('cuchillo')
utensilio.pop()
utensilio.clear()
utensilio.update(platos)
print(utensilio.difference(platos))
```

## 16. Diccionarios

Los diccionarios guardan pares clave-valor.

```python
capitales = {
    'EE.UU': 'Washington D.C',
    'Argentina': 'Buenos Aires',
    'Chile': 'Santiago De Chile',
    'Colombia': 'Bogota D.C'
}

print(capitales.get('Argentina'))
print(capitales.keys())
print(capitales.values())
print(capitales.items())

capitales.update({'Alemania': 'Berlin'})
capitales.pop('EE.UU')

for key, value in capitales.items():
    print(key, value)
```

## 17. Operador de índice

Permite acceder a posiciones específicas dentro de una cadena o estructura.

```python
nombre = 'daniel Jaimes'

if nombre[0].islower():
    nombre = nombre.capitalize()

print(nombre)

primer_nombre = nombre[:6]
apellido = nombre[7:]

print(primer_nombre)
print(apellido)
```

## 18. Funciones en Python

Una función es un bloque de código reutilizable.

```python
def saludo(nombre: str):
    print(f'hola {nombre}')
    print('Que tengas un buen día')

saludo('Daniel')
```

## 19. `return`

Las funciones pueden devolver un valor usando `return`.

```python
def multiplicar(a, b):
    return a * b

resultado = multiplicar(5, 4)
print(resultado)
```

## 20. Argumentos con nombre

Los argumentos con nombre (keyword arguments) se pasan indicando el nombre del parámetro. Así, el orden de los argumentos puede variar.

```python
def saludo(nombre, apellido, lenguaje):
    print(f'Hola {nombre} {apellido} estas aprendiendo {lenguaje}')

saludo('Daniel', 'Jaimes', 'Python')
saludo(lenguaje='C#', nombre='Alejandro', apellido='Jaimes')
```

## 21. Funciones anidadas y ámbito de variables

Una función anidada se llama desde otra función. El ámbito determina desde qué partes del programa se puede acceder a una variable. Una variable creada dentro de una función es local a esa función.

```python
def mostrar_nombre():
    nombre = 'Dani'
    print(nombre)

mostrar_nombre()
```

Las funciones también se pueden combinar para transformar una entrada en varios pasos:

```python
print(round(abs(float(input('Ingresa un numero: ')))))
```

## 22. `*args` y `**kwargs`

`*args` agrupa argumentos posicionales adicionales en una tupla. `**kwargs` agrupa argumentos con nombre adicionales en un diccionario.

```python
def suma(*args):
    total = 0
    for numero in args:
        total += numero
    return total

print(suma(1, 5, 3, 10))
```

```python
def hola(**kwargs):
    print('Hola', end=' ')
    for valor in kwargs.values():
        print(valor, end=' ')

hola(nombre='Alejandro', apellido='Jimenez')
```

## 23. Formato de strings

El método `format()` permite insertar valores en un string y controlar cómo se muestran, por ejemplo, su alineación, cantidad de decimales o representación numérica.

```python
nombre = 'Daniel'
numero = 3.141519

print('Hola, mi nombre es {:10}. Mucho gusto'.format(nombre))
print('El numero PI es {:.2f}'.format(numero))
print('El numero es {:b}'.format(1000))  # binario
```

También se pueden usar f-strings para insertar valores:

```python
str_1 = 'Leche'
str_2 = 'casar'
print(f'Arroz con {str_1} me quiero {str_2}')
```

## 24. Módulo `random`

El módulo `random` genera valores pseudoaleatorios y permite elegir o mezclar elementos de una colección.

```python
import random

print(random.randint(1, 6))  # entero entre 1 y 6, inclusive
print(random.random())       # decimal entre 0 y 1
print(random.choice(['Piedra', 'Papel', 'Tijera']))

cartas = ['1', '2', '3', 'J', 'Q', 'K', 'A']
random.shuffle(cartas)
print(cartas)
```

## 25. Manejo de excepciones

Las excepciones son errores que pueden interrumpir el flujo del programa. `try` y `except` permiten manejarlos; `else` se ejecuta si no hubo error y `finally` se ejecuta siempre.

```python
try:
    numerador = float(input('Ingresa un numero: '))
    denominador = float(input('Ingresa otro numero: '))
    resultado = numerador / denominador
except ZeroDivisionError:
    print('No puedes dividir por 0')
except ValueError:
    print('Por favor ingresa solo numeros')
else:
    print(resultado)
finally:
    print('Esto siempre se va a mostrar')
```

## 26. Manejo de archivos y carpetas

El módulo `os` permite comprobar si una ruta existe y si corresponde a un archivo. Usa rutas relativas para que los ejemplos funcionen en distintos equipos.

```python
import os

path = 'assets/ejemplo.txt'

if os.path.exists(path):
    print('La ruta existe')
    if os.path.isfile(path):
        print('Es un archivo')
else:
    print('La ruta no existe')
```

### Leer y escribir archivos

`with open(...)` administra la apertura y el cierre del archivo. El modo `'r'` lee y el modo `'w'` escribe, reemplazando el contenido existente.

```python
path = 'assets/ejemplo.txt'

try:
    with open(path, 'r', encoding='utf-8') as archivo:
        print(archivo.read())
except FileNotFoundError:
    print('El archivo no fue encontrado')
```

```python
texto = 'Hola\nEsto es un poco de texto\nQue tengas un buen dia'

with open(path, 'w', encoding='utf-8') as archivo:
    archivo.write(texto)
```

### Copiar, mover y eliminar

El módulo `shutil` copia archivos y carpetas; `os.replace()` puede mover un archivo. `os.remove()` elimina archivos, `os.rmdir()` elimina carpetas vacías y `shutil.rmtree()` elimina carpetas y su contenido.

```python
import os
import shutil

shutil.copyfile('assets/ejemplo.txt', 'assets/copia.txt')

origen = 'ejemplo.txt'
destino = 'assets/ejemplo.txt'
if os.path.exists(destino):
    print(f'Ya existe un archivo en {destino}')
else:
    os.replace(origen, destino)
```

Ten cuidado al usar operaciones de eliminación, especialmente `shutil.rmtree()`, porque borra recursivamente el contenido de una carpeta.

## 27. Módulos propios

Un módulo es un archivo Python que contiene código reutilizable. Se puede importar el módulo completo con un alias o importar funciones específicas.

```python
import Modulo as mensaje
from Modulo import hola, despedida

hola()
despedida()
```

La instrucción `help('modules')` muestra los módulos disponibles en la instalación de Python.

## 28. Juegos de práctica

`main.py` incluye prácticas que combinan los conceptos anteriores: piedra, papel o tijera, y un juego de preguntas con opciones, validación de respuestas y cálculo de puntaje. Ambos ejemplos usan ciclos, condicionales, funciones y colecciones; piedra, papel o tijera también usa `random`.

El ejemplo del cuestionario separa la lógica en funciones para iniciar una partida, comprobar respuestas, mostrar resultados y preguntar si se desea jugar otra vez.

## 29. Programación orientada a objetos

La programación orientada a objetos (POO) organiza el código en clases y objetos. Una clase define atributos (datos) y métodos (comportamientos); cada objeto es una instancia de esa clase.

```python
class Automovil:
    def __init__(self, marca, modelo, ano, color):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.color = color

    def encendido(self):
        print('El automovil esta encendido')

auto = Automovil('Chevy', 'Corvette', 2023, 'azul')
print(auto.modelo)
auto.encendido()
```

### Herencia y reutilización

La herencia permite que una clase hija reutilice atributos y métodos de una clase padre. Puede ser multinivel (una clase hereda de otra que también hereda) o múltiple (una clase hereda de más de una clase).

Una clase hija puede sobrescribir un método heredado para cambiar su comportamiento. `super()` permite llamar a métodos de la clase padre, por ejemplo, para inicializar atributos compartidos:

```python
class Rectangulo:
    def __init__(self, alto, ancho):
        self.alto = alto
        self.ancho = ancho

class Cuadrado(Rectangulo):
    def area(self):
        return self.alto * self.ancho

cuadrado = Cuadrado(3, 3)
print(cuadrado.area())
```

Una clase abstracta funciona como plantilla y evita crear instancias directamente de ella. El ejemplo de `main.py` introduce el concepto; para implementarlo se puede usar `ABC` y `abstractmethod` del módulo `abc`.

### Pasar objetos, duck typing y encadenamiento

Los objetos pueden pasarse como argumentos a funciones para consultar o modificar sus atributos. Con duck typing, el código puede trabajar con objetos de distintas clases siempre que ofrezcan los métodos o atributos que necesita.

El encadenamiento de métodos permite llamar varios métodos seguidos sobre el mismo objeto cuando cada método devuelve `self`.

## 30. Funciones como valores

En Python, una función se puede asignar a una variable, pasar como argumento o devolver desde otra función. Una función de orden superior acepta una función como argumento o devuelve una función.

```python
def hablar_alto(texto):
    return texto.upper()

def saludar(funcion):
    print(funcion('Hola'))

saludar(hablar_alto)
```

Una función interna también puede devolverse para crear una función especializada:

```python
def divisor(divisor):
    def dividir(dividendo):
        return dividendo / divisor
    return dividir

dividir_por_dos = divisor(2)
print(dividir_por_dos(10))
```

### Funciones lambda

`lambda` crea funciones pequeñas y anónimas, útiles cuando se necesitan por poco tiempo, por ejemplo, como criterio de ordenamiento o transformación.

```python
doble = lambda numero: numero * 2
print(doble(5))
```

## 31. Operador morsa `:=`

El operador morsa asigna un valor a una variable como parte de una expresión. Puede servir para guardar una entrada y comprobarla en la misma condición:

```python
comidas = []

while (comida := input('Que comida te gusta? ').lower()) != 'salir':
    comidas.append(comida)
    print(comidas)
```

## 32. Ordenar iterables

Las listas se pueden ordenar con `.sort()`, que modifica la lista original. `sorted()` devuelve una nueva lista y también funciona con otros iterables, como tuplas. Ambos aceptan `reverse=True` y una función `key` para definir el criterio.

```python
estudiantes = [('Juan', 'F', 60), ('Alex', 'A', 24), ('Jorge', 'D', 33)]
por_edad = sorted(estudiantes, key=lambda estudiante: estudiante[2])
print(por_edad)
```

## 33. `map()` y `filter()`

`map()` aplica una función a cada elemento de un iterable. `filter()` conserva los elementos para los que la función devuelve `True`. En Python 3, ambos producen iteradores; `list()` permite obtener los resultados como lista.

```python
precios = [('Camisa', 20.00), ('Pantalones', 25.00)]
convertir_a_euros = lambda producto: (producto[0], producto[1] * 0.96)
precios_en_euros = list(map(convertir_a_euros, precios))
```

```python
amigos = [('Juan', 22), ('Maria', 19), ('Laura', 17)]
mayores_de_edad = list(filter(lambda amigo: amigo[1] >= 18, amigos))
print(mayores_de_edad)
```

## 34. `functools.reduce()`

`reduce()` aplica una función acumuladora a los elementos de un iterable y devuelve un solo resultado. Se importa desde `functools`.

```python
from functools import reduce

letras = ['H', 'O', 'L', 'A']
palabra = reduce(lambda acumulado, letra: acumulado + letra, letras)
print(palabra)

numeros = [5, 4, 3, 2, 1]
factorial = reduce(lambda acumulado, numero: acumulado * numero, numeros)
print(factorial)
```

## 35. Comprensiones de listas

Una comprensión permite crear una lista a partir de un iterable de forma compacta, con una expresión y, opcionalmente, una condición.

```python
cuadrados = [numero * numero for numero in range(1, 11)]
aprobados = [nota for nota in [100, 90, 80, 70, 60, 50] if nota >= 60]
print(cuadrados)
print(aprobados)
```

## 36. Comprensiones de diccionarios

Las comprensiones de diccionarios crean pares clave-valor a partir de otro iterable. También pueden incluir condiciones o una expresión condicional.

```python
temperaturas_f = {'New York': 32, 'Boston': 75, 'Chicago': 50}
temperaturas_c = {
    ciudad: round((fahrenheit - 32) * 5 / 9)
    for ciudad, fahrenheit in temperaturas_f.items()
}
print(temperaturas_c)
```

## 37. `zip()`

`zip()` combina elementos de dos o más iterables por posición y produce pares o tuplas. La iteración termina cuando se agota el iterable más corto.

```python
nombres = ['Alex', 'Smith', 'Hermano']
contrasenas = ('123', 'abc', 'contra')

for usuario in zip(nombres, contrasenas):
    print(usuario)
```

## 38. El punto de entrada `if __name__ == '__main__'`

La variable especial `__name__` vale `'__main__'` cuando el archivo se ejecuta directamente. Esta condición permite ejecutar código como programa principal sin ejecutarlo automáticamente cuando el archivo se importa como módulo.

```python
def main():
    print('Programa ejecutado directamente')

if __name__ == '__main__':
    main()
```

## 39. Módulo `time`

El módulo `time` permite consultar el tiempo actual, convertirlo a una estructura de fecha y hora y mostrarlo con un formato específico.

```python
import time

ahora = time.localtime()
print(time.strftime('%d %B %Y %H:%M:%S', ahora))
```

`time.perf_counter()` también sirve para medir cuánto tarda una operación:

```python
inicio = time.perf_counter()
# Ejecutar aquí la operación que se desea medir
duracion = time.perf_counter() - inicio
print(duracion)
```

## 40. Hilos con `threading`

El módulo `threading` permite ejecutar funciones en hilos distintos. `start()` inicia el hilo y `join()` espera a que termine. En el ejemplo de `main.py`, varias tareas con pausas se inician concurrentemente y se mide el tiempo total.

```python
import threading
import time

def tarea(nombre, segundos):
    print(f'Iniciando {nombre}')
    time.sleep(segundos)
    print(f'Finalizando {nombre}')

hilo = threading.Thread(target=tarea, args=('estudiar', 2))
hilo.start()
hilo.join()
```

Un hilo demonio (`daemon=True`) se ejecuta en segundo plano y no mantiene vivo el proceso por sí solo. Es apropiado para tareas auxiliares que pueden detenerse cuando termina el programa; para trabajo que debe finalizarse de manera controlada, espera al hilo con `join()`.

## 41. Multiprocesamiento

El módulo `multiprocessing` permite ejecutar procesos independientes y aprovechar varios núcleos del CPU para realizar trabajo en paralelo. A diferencia de los hilos, los procesos tienen su propio espacio de memoria.

`Process` crea cada proceso, `start()` lo inicia y `join()` espera a que termine. En Windows, coloca el código que inicia procesos dentro de `if __name__ == '__main__':` para evitar que se creen procesos repetidamente al importar el módulo.

```python
from multiprocessing import Process, cpu_count
import time

def contar(limite):
    contador = 0
    while contador < limite:
        contador += 1

def main():
    inicio = time.perf_counter()
    procesos = [
        Process(target=contar, args=(25_000_000,))
        for _ in range(4)
    ]

    for proceso in procesos:
        proceso.start()
    for proceso in procesos:
        proceso.join()

    print(f'Tiempo: {time.perf_counter() - inicio:.2f} segundos')
    print(f'Nucleos disponibles: {cpu_count()}')

if __name__ == '__main__':
    main()
```

El ejemplo original usa una cantidad grande de iteraciones para comparar el tiempo de ejecución. Reduce ese valor al experimentar para que las pruebas terminen más rápido.

## 42. Interfaces gráficas con `tkinter`

`tkinter` es el módulo de Python para crear interfaces gráficas. Una ventana es un contenedor para widgets, que son elementos como botones, etiquetas y campos de texto. `mainloop()` mantiene la ventana abierta y procesa las interacciones.

```python
import tkinter as tk

ventana = tk.Tk()
ventana.geometry('800x800')
ventana.title('Mi primera ventana')
ventana.configure(background='#c1a1d1')

tk.Label(ventana, text='Hola, Python').pack()
ventana.mainloop()
```

El ejemplo de `main.py` también configura un icono con `PhotoImage`. Para usarlo, proporciona la ruta a un archivo de imagen compatible que exista en el proyecto; verifica el formato de imagen admitido por la versión de `tkinter` instalada.

## Conclusión

Este archivo funciona como una guía introductoria a Python, desde variables y estructuras de datos hasta funciones, archivos, módulos, juegos de práctica, programación orientada a objetos, herramientas funcionales, comprensiones, manejo del tiempo, hilos, multiprocesamiento e interfaces gráficas. La mayoría de los ejemplos de `main.py` están comentados y sirven como referencia para practicar cada concepto.
