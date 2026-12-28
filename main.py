# print('Hola mundo')
# print('Estoy codeando en python, que pro que soy')
#
# **Variables

# nombre = 'Daniel'
# apellido = 'Jaimes'
# nombre_completo = f'{nombre} {apellido}'
#
# print(f'Hola {nombre_completo}')
# print(type(nombre))

# **metodos para strings

# len() da el tamaño de el string
# find() busca y encuentra en un indice del string
# capiralize() cambia la primera letra del string a mayuscla
# upper() convierta todo el texto en mayus
# lower() convierte todos los caracteres del string en minusculas
# isdigit() confirma si un caracter de una cadena es un digito
# isalpha() confirma si los caracteres son letras
# count() cuenta de acuerdo a un parametro en especifico
# replace() permite reemplazar un argumento con un parametro dado

# nombre = 'daniel'
# print(len(nombre))
# print(nombre.find('i'))
# print(nombre.capitalize())
# print(nombre.upper())
# print(nombre.lower())
# print(nombre.isdigit())
# print(nombre.isalpha())
# print(nombre.count('i'))
# print(nombre.replace('a', 'i'))

# **convertir tipos de datos
# usaremos los metodos
# int() convierte un flotante en integral
# str() convierte en string
# float() convierte en flotante

# **Aceptar entrada de texto

# nombre = input('Cual es tu nombre amig@?')
# edad = int(input('Cual es tu edad amig@?'))
# altura = float(input('Cual es tu altura amig@?'))

# print(f'Hola {nombre}, tu edad es {edad} y mides {altura}')

# **funciones matematicas
# import math

# PI = -3.14
# x = 2
# y = 1
# z = 3

# print(round(PI)) redondea el numero hacia arriba o hacia abajo
# print(math.ceil(PI)) redondea el numero hacia arriba
# print(math.floor(PI)) redondea el numero hacia abajo
# print(abs(PI)) returna el valor absoluto del numero
# print(math.pow(PI, 2)) potencia(base y exponente)
# print(math.sqrt(420)) raiz cuadrada
# print(max(x, y, z)) returna el numero maximo
# print(min(x, y, z)) retorna el numero minimo

# **manipulacion de cadenas
# para tomar secciones de la cadena
# podremos unsar los signos [] en los
# cuales pondremos los indices de inicio y final
# del corte teniendo en cuenta que el el ultimo
# indice es exclusivo, es decir que no tomara
# la posicion a la que corresponde sino la anterior

# nombre_completo = 'Daniel Jaimes'
# primer_nombre = nombre_completo[: 6]
# apellido = nombre_completo[7:]

# print(primer_nombre)
# print(apellido)

# podemos usar objetos de slice, que cortan de una manera
# mas dinamica los string

# website = 'https://www.google.com'
# slice = slice(12,-4)
# print(website[slice])

# **instrucciones if
# bloque de codigo que se ejecuta solo si la condicion se cumple

#edad = int(input('Digita tu edad: '))

# if edad == 100:
#    print('Eres antiquisimo')
# elif edad >= 18:
#    print('Eres mayor de edad, puedes ingresar')
# else:
#    print('Eres menor de edad, acceso denegado')

# **Operadores logicos
# funcionan para comprobar que si las condiciones son ciertas o falsa
# los operadores mas comunes son and y or

# temperatura = int(input('Cual es la temperatura afuera? '))

# if temperatura >= 0 and temperatura <= 30:
#     print('La temperatura es adecuada hoy ')
# elif temperatura < 0 or temperatura > 30:
#    print('La temperatura no es adecuada ')

# **Bucles while
# es un bucle que se ejecuta mientras la condicion sea cierta

# **Bucles for
# es un bucle que se ejecuta un numero limitado de veces

# **Bucles anidados
# es cuando un bucle se encuentra dentro de otro bucle
# elk bucle interno terminara su proceso antes que el bucle externo

# fila = int(input('Cuantas filas quieres? '))
# columna = int(input('Cuantas columnas quieres? '))
# simbolo = input('Ingrese un simbolo: ')

# for i in range(fila):
#    for j in range(columna):
#        print(simbolo, end='')
#    print()

# **Break Continues Pass
# sentencias para controlar los flujos de los  bucles
# ?Break sirve para detener el el flujo del bucle
# ?Continue salta el flujo normal del bucle
# ?Pass marca la posicion de un flujo, haciendo que se ejecute normalmente

# **Listas en python
# Se usan para guardar multiples elementos en un variable
# en nuestras listas podemos almacenar distintos tipo de datos

# comida = ['pizza', 'hamburguesa', 'hotdog', 'pasta']
# comida[0] = 'lasagna'

# comida.append('pollito') # sirve para agregar un elemento en la parte final de la lista
# comida.remove('hamburguesa') # Remueve un elemento especificado de la lista
# comida.pop()# elimina el ultimo elemento de la lista
# comida.insert(0, 'red velvet')# agrega un elemento en la posiscion especificada
# comida.sort()#organiza la lista alfabeticamente
# comida.clear()#borra todos los elementos de la lista

# for item in comida:
#     print(item)

# **Listas 2D
# listas multidimensionales, son listas que tienen almacenadas otras listas

# bebidas = ['cafe', 'soda', 'te']
# cena = ['pizza', 'hamburguesa', 'hotdog']
# postres = ['pastel','helado']

# comida = [bebidas, cena, postres]

# print(comida)
# print(comida[2][1])

# **Tuplas
# son colecciones ordenadas e inmutables, utiles para agrupar datos relacionados

# estudiantes = ('Dani', 22, 'M', 'Pau', 21, 'f')

# estudiantes.count('Dani') # cuenta cuantas veces aparece un elemento en la tupla
# estudiantes.index('Pau') # devuelve el indice de un elemento en la tupla

# for estudiante in estudiantes:
#     print(estudiante)

# **Sets
# se usan para almacenar elementos al igual de las listas
# no pueden haber elementos duplicados
# No mantienen el orden de cuando son declarados
# Sus elementos son inmutables

# utensilio = {'tenedor', 'cuchara', 'cuchillo'}
# platos = {'plato', 'bowl', 'taza', 'cuchara'}

# utensilio.add('cucharita')
# utensilio.remove('cuchillo')
# utensilio.pop()
# utensilio.clear()
# utensilio.update(platos)
# print(utensilio.difference(platos))

# for i in utensilio:
#    print(utensilio)

# **Diccionario
# es una colleccion modificable y no ordenada de pare unicos clave/valor
# utilizan el concepto de hash
# podemos acceder rapidamente a un valor

# capitales = {
#    'EE.UU': 'Washington D.C',
#    'Argentina': 'Buenos Aires',
#    'Chile': 'Santiago De Chile',
#    'Colombia': 'Bogota D.C'
# }

# print(capitales.get('Argentina'))
# print(capitales.keys())
# print(capitales.values())
# print(capitales.items())

# capitales.update({'Alemania': 'Berlin'})
# capitales.pop('EE.UU')

# for key, value in capitales.items():
#      print(key, value)

# **Operador indice
# nos ayuda a ubicar la posicion de un elemento en un conjunto de datos

# nombre = 'daniel Jaimes'

# if nombre[0].islower():
#     nombre = nombre.capitalize()

# print(nombre)

# primer_nombre = nombre[:6]
# apellido = nombre[7:]

# print(primer_nombre)
# print(apellido)

# **Funciones en Python
# es un bloque de codigo que se ejecuta solo cuando se le llama
# una funcion puede realizar una tarea especifica cuando se le llama

# def saludo(nombre:str):
#    nombre = input('Cual es tu nombre?')
#     print(f'hola {nombre}')
#     print('Que tengas un buen día')

# saludo("Daniel")

# **Return
# nuestras funciones pueden retornar un valor dependiendo de lo que estamos esperando

# def multiplicar(a,b):
#     return a*b

# x = multiplicar(7,9)
# print(x)

# **Argumentos de palabras clave en python
# son aquellos que se pasan a una función indicando explícitamente el nombre del parámetro mediante la sintaxis

# def saludo(nombre, apellido, lenguaje):
#     print(f'Hola {nombre} {apellido} estas aprendiendo {lenguaje}')

# saludo('Daniel', 'Jaimes', 'Python')
# saludo(lenguaje='C#', nombre='Alejandro', apellido='Jaimes')

# **Funciones anidadas
# son funciones que se llaman desde otra funcion

# print(round(abs(float(input("Ingresa un numero: ")))))

# **Ambito de una variable

# una variable solo esta disponible desde la region que se crea

# def mostrar_nombre():
#     nombre = 'Dani'
#     print(nombre)

# mostrar_nombre()

# **ARG
# es un parametro que empaquetara todos os argumentos en una tupla lo importante es el *, ya que esto es lo que transforma en un tupla el paramatro pasado a la funcion

# def suma(*args):
#    suma = 0
#    for n in args:
#        suma += n
#    return suma

# print(suma(1,5,3,10,2,5,1,2,14,1))

# **Kwargs
# empaqueta todos los argumentos en un diccionario

# def hola(**kwargs):
#     print('Hola', end=' ')
#     for clave, valor in kwargs.items():
#         print(valor, end=' ')

# hola(nombre='Alejandro', apellido='Jimenez')

# **Metodo format
# es un metodo aplicado a las lineas string para dar formato como necesitemos, en los numeros podemos darle formato dependiendo de un sistema de numeracion o mostrar los decimales que necesitamos

# str_1 = 'Leche'
# str_2 = 'casar'

# print(f'Arroz con {str_1} me quiero {str_2}')
# print('Arroz con {} me quiero {}'.format(str_1, str_2))

# texto =  'Arroz con {} me quiero {}'
# print(texto.format(str_1, str_2))

# nombre = 'Daniel'
# print('Hola, Mi nombre es {:10}. Mucho Gusto'.format(nombre))
# print('Hola, Mi nombre es {:<10}. Mucho Gusto'.format(nombre))
# print('Hola, Mi nombre es {:>10}. Mucho Gusto'.format(nombre))
# print('Hola, Mi nombre es {:^10}. Mucho Gusto'.format(nombre))

# numero = 3.141519
# print('El numero PI es {}'.format(numero))
# print('El numero PI es {:.2f}'.format(numero))

# mil = 1000
# print('El numero es {:.2f}'.format(mil))
# print('El numero es {:b}'.format(mil))
# print('El numero es {:o}'.format(mil))
# print('El numero es {:x}'.format(mil))
# print('El numero es {:X}'.format(mil))
# print('El numero es {:e}'.format(mil))

# **Modulo Random
# El metodo random funcionana para generar numeros pseudo aleatorios.

# import random

# x = random.randint(1,6)
# y = random.random()

# piedra_papel_tijera = ['Piedra', 'Papel', 'Tijera']
# z = random.choice(piedra_papel_tijera)

# cartas = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'J', 'Q', 'K', 'A']
# random.shuffle(cartas)

# print(x)
# print(y)
# print(z)
# print(cartas)

# **Manejo de excepciones}
# Las excepciones son todos los ventos que interrumpen el flujo de nuestro programa

# try:
# 	numerador = float(input('Ingresa un numero: '))
# 	denominador = float(input('Ingresa un numero: '))
# 	resultado = numerador / denominador
# except ZeroDivisionError as e:
# 	print(e)
# 	print('No puedes dividir por 0')
# except ValueError as e:
# 	print(e)
# 	print('por favor ingresa solo numeros')
# else:
# 	print(resultado)
# finally:
# 	print('esto siempre se va a mostrar')

# **Manejo de archivos
# hoy verificaremos la existencia de archivos, para esto vamos a utilizar el modulo os

# import os

# path = 'F:\\DANI\\Projects\\Python\\assets\\Dani_Documento_Prueba.txt'

# if os.path.exists(path):
#     print('esta ruta existe')
# if os.path.isfile(path):
# 		print('Es un archivo')
# else:
# 	print('esta ruta no existe')

# **Leer un archivo

# path = 'F:\\DANI\\Projects\\Python\\assets\\Dani_Documento_Prueba.txt'

# try:
# 	with open(path) as file:
# 		print(file.read())
# except FileNotFoundError:
# 	print('El archivo no fue encontrado')

# **Escribir un archivo en python

# path = 'F:\\DANI\\Projects\\Python\\assets\\Dani_Documento_Prueba.txt'
# texto ='Hola\nEsto es un poco de texto\nQue tengas un buen dia'

# with open(path, 'w') as file:
# 	file.write(texto)

# with open(path, 'r') as file:
#	print(file.read())

# **Copiando archivos

# import shutil

# shutil.copyfile('F:\\DANI\\Projects\\Python\\assets\\Dani_Documento_Prueba.txt', 'F:\\DANI\\Projects\\Python\\assets\\copy.txt')

# **Moviendo archivos

# import os

# origen = 'testMovimentFile.txt'
# destino = 'F:\\DANI\\Projects\\Python\\assets\\testMovimentFile.txt'

# try:
# 	if os.path.exists(destino):
# 		print(f'ya existe un archivo en {destino}')
# 	else:
# 		os.replace(origen, destino)
# 		print(f'{origen} -> {destino}')
# except FileNotFoundError:
# 	print(f'{origen} File not found')

# **Eliminar archivos

# import os
# import shutil

# path = 'F:\\DANI\\Projects\\Python\\assets\\FolderDeleteTest'

# try:
	# os.remove(path)
	# os.rmdir(path)
	# shutil.rmtree(path)
# except FileNotFoundError:
# 	print("File not exist")
# except PermissionError:
# 	print("Permission denied")
# except OSError:
# 	print('the Folder is not empty')
# else:
# 	print(f"{path} deleted")

# **Modulos
# Es un archivo que contiene codigo que puedes utilizar llamandolo desde tu archivo

# import Modulo as mensaje
# from Modulo import hola, despedida

# hola()
# despedida()

# help('modules')

# ** Practica piedra papel o tijera

# import random
#
# lista = ['piedra', 'papel', 'tijera']
# start_game = True
#
#
# def reiniciar_juego():
# 	global reiniciar, start_game
# 	reiniciar = input('Quieres intentar otra vez? si/no').lower()
# 	if reiniciar == 'no':
# 		start_game = False
# 	elif reiniciar == 'si':
# 		pass
# 	else:
# 		print('no es una opcion valida, adios.')
# 		start_game = False
#
# while start_game:
# 	eleccion_jugador = input('Piedra, papel o tijera? ').lower()
# 	eleccion_maquina = lista[random.randint(0, len(lista)-1)]
#
# 	if eleccion_jugador == eleccion_maquina:
# 		print(f'el jugador a eligido {eleccion_jugador} y la maquina {eleccion_maquina} es un empate')
# 		reiniciar_juego()
# 	elif (eleccion_jugador == 'piedra' and eleccion_maquina == 'tijera') or (eleccion_jugador == 'tijera' and eleccion_maquina == 'papel') or (eleccion_jugador == 'papel' and eleccion_maquina == 'piedra'):
# 		print(f'el jugador a eligido {eleccion_jugador} y la maquina {eleccion_maquina}')
# 		print('Felicidades ganaste.')
# 		reiniciar_juego()
# 	elif (eleccion_jugador == 'tijera' and eleccion_maquina == 'piedra') or (eleccion_jugador == 'piedra' and eleccion_maquina == 'papel') or (eleccion_jugador == 'papel' and eleccion_maquina == 'tijera'):
# 		print(f'el jugador a eligido {eleccion_jugador} y la maquina {eleccion_maquina}')
# 		print('Lo siento has perdido.')
# 		reiniciar_juego()
# 	else:
# 		print('Ingresa una opcion valida')
# 		pass

# ** Practica juego de preguntas y respuestas

# def new_game():
# 	respuestas = []
# 	respuestas_correctas = 0
# 	pregunta_num = 0
# 	for key in preguntas:
# 		print('--------------------------------------------------------------')
# 		print(key)
# 		for i in opciones[pregunta_num]:
# 			print(i)
# 		respuesta = input('Ingresa (A, B, C, D): ').upper()
# 		respuestas_correctas += check_answer(preguntas.get(key), respuesta)
# 		respuestas.append(respuesta)
# 		pregunta_num += 1
# 	display_score(respuestas_correctas, respuestas)
#
# def check_answer(res_correcta, res):
# 	if res_correcta == res:
# 		print('Correcto!')
# 		return 1
# 	else:
# 		print('Incorrecto!')
# 		return 0
#
# def display_score(res_correcta, res):
# 	print('-----------------------------------------------------------')
# 	print('RESULTADOS')
# 	print('------------------------------------------------------------')
# 	print('Respuestas correctas: ', end=' ')
# 	for i in preguntas:
# 		print(preguntas.get(i), end=' ')
# 	print()
# 	print('Tus respuestas: ', end=' ')
# 	for i in res:
# 		print(i, end=' ')
# 	print()
#
# 	puntaje = int((res_correcta/len(res))*100)
# 	print(f'Puntaje: {puntaje} %', end=' ')
#
# def play_game():
# 	respuesta = input('Quieres jugar de nuevo? (SI/NO): ').upper()
# 	if respuesta == 'SI':
# 		return True
# 	else:
# 		return False
#
# preguntas = {
# 	'Que idioma se habla en Brasil? ': 'A',
# 	'Cual es el oceano mas grande del mundo? ': 'B',
# 	'Cual es la estrella mas cercana a la tierra? ': 'C',
# 	'Cual es el segundo pais mas grande del mundo? ' : 'A'
# }
#
# opciones = [['A. Portugues','B. Español', 'C. Brasilero', 'D. Ingles'],
#             ['A. Atlantico', 'B. Pacifico', 'C. Artico', 'D. Indigo'],
#             ['A. La Luna', 'B. Alfa Centauri', 'C. El sol', 'D. Ninguna'],
#             ['A. Canada', 'B. Rusia', 'C. EE.UU', 'D. China']]
#
# new_game()
# while play_game():
# 	new_game()
# print('GAME OVER')

# **OOP o POO
# un objeto es una instancia de una clase, creamos representaciones de objetos del mundo real esto se hace a traves de asignar atributo que son sus caracteristicas y lo que puede hacer que se conoce como metodos.
# para crear una clase utilizamos la palabra clave class

# from Automovil import Automovil
#
# auto_1 = Automovil('Chevy', 'Corvette', 2023, 'azul')
# auto_2 = Automovil('Ford', 'Mustang', 2022, 'rojo')
#
# print(auto_1.modelo)
# print(auto_1.marca)
# print(auto_1.ano)
# print(auto_1.color)
#
# print(auto_2.modelo)
# print(auto_2.marca)
# print(auto_2.ano)
# print(auto_2.color)
#
# auto_1.encendido()
# auto_2.encendido()

# **Herencia

# las clases pueden heredar atributos o metodos de una clase padre.

# import  Animal
#
# conejo = Animal.Conejo()
#
# print(conejo.vivo)
# print(conejo.dormir())

# **Anulacion de Metodos

# Capacidad de un lenguaje de programacion proporcione un implementacion especifica sobre uno de los metodos que hereda de sus padres.

# class Animal:
# 	def comer(self):
# 		print('Este animal esta comiendo!')
#
# class Conejo(Animal):
# 	def comer(self):
# 		print('Este conejo esta comiendo una zanahoria!')
#
# conejo = Conejo()
#
# conejo.comer()

# **Herencia de multinivel

# se da cuando una herencia se pasa en varias generaciones, pasando sus atributos y metodos de todas las clases que por extencion surjan de esta.

# class Organismo:
# 	vivo = True
#
# class Animal(Organismo):
# 	def comer(self):
# 		print('Este animal esta comiendo')
#
# class Perro(Animal):
# 	def ladrar(self):
# 		print('Este perro esta ladrando')
#
# perro = Perro()
#
# print(perro.vivo)
# perro.comer()
# perro.ladrar()

# **Herencia Multiple

# es cuando una clase hereda de dos o mas clases.

# class Presa:
# 	def Huir(self):
# 		print('este animal esta huyendo')
#
# class Depredador:
# 	def Cazar(self):
# 		print('Este anima esta cazando')
#
# class Conejo(Presa):
# 	pass
#
# class Halcon(Depredador):
# 	pass
#
# class Pez(Presa, Halcon):
# 	pass
#
# conejo = Conejo()
# halcon = Halcon()
# pez = Pez()
#
# conejo.Huir()
# halcon.Cazar()
# pez.Huir()
# pez.Cazar()

# **Encadenamiento de metodos

# se utiliza para llevar varios metodos secuencial mente, actuando sobre el objeto.

# class Coche:
# 	def encender(self):
# 		print('Haz encendido el coche')
# 		return self
#
# 	def conducir(self):
# 		print('estas conduciendo el coche')
# 		return self
#
# 	def frenar(self):
# 		print('estas frenando el coche')
# 		return self
#
# 	def apagar(self):
# 		print('estas apagando el coche')
# 		return self
#
# coche = Coche()
#
# coche.encender()\
# 	.conducir()\
# 	.frenar().\
# 	conducir().\
# 	frenar().\
# 	apagar()

#**Funcion super

# la funcion super se utiliza para acceder a los metodos de la clase padre.

# class Rectangulo:
# 	def __init__(self,alto,ancho):
# 		self.alto = alto
# 		self.ancho = ancho
#
# class Cuadrado(Rectangulo):
# 	def __init__(self,alto,ancho):
# 		super().__init__(alto,ancho)
#
# 	def area(self):
# 		return self.alto * self.ancho
#
# class Cubo(Rectangulo):
# 	def __init__(self,alto,ancho,largo):
# 		super().__init__(alto,ancho)
# 		self.largo = largo
#
# 	def volumen(self):
# 		return self.alto * self.largo * self.ancho
#
# cuadrado = Cuadrado(3, 3)
# cubo = Cubo(3, 3, 3)
#
# print(cuadrado.area())
# print(cubo.volumen())

#**Clases abstractas

# evitan que el usuario crea un objeto de esa clase, se trata mas de una plantilla.

#**Pasar Objetos como argumentos

# class Coche:
# 	color = None
#
# def cambiar_color(coche, color):
# 	coche.color = color
#
# coche1 = Coche()
# coche2 = Coche()
# coche3 = Coche()
#
# print(coche1.color)
# print(coche2.color)
# print(coche3.color)
#
# cambiar_color(coche1, 'azul')
# cambiar_color(coche2, 'verde')
# cambiar_color(coche3, 'negro')
#
# print(coche1.color)
# print(coche2.color)
# print(coche3.color)

# **Duck typing
# no importa la clase real de un objeto siempre y cuando tenga los metodos y atributos necesarios.

# class Pato:
# 	def caminar(self):
# 		print('Este pato esta caminando')
#
# 	def hablar(self):
# 		print('Este pato esta haciendo cuac')
#
# class Gallina:
# 	def caminar(self):
# 		print('Esta Gallina esta caminando')
#
# 	def hablar(self):
# 		print('Esta Gallina esta cacareando')
#
# class Persona:
# 	def atrapar(self, pato):
# 		pato.hablar()
# 		pato.caminar()
# 		print('Lo atrapaste')
#
# pato = Pato()
# gallina = Gallina()
# persona = Persona()
#
# persona.atrapar(pato)
# persona.atrapar(gallina)

#**Operador morsa o walrus :=
# asigna valores a variables como parte de una expresion mas grande

# feliz = True
# print(feliz)

# print(feliz := True)

# comidas = []
#
# while True:
# 	comida = input('Que comida te gusta?')
# 	if comida == 'salir' or comida == 'Salir' or comida == 'quit' or comida == 'Quit':
# 		break
# 	comidas.append(comida)
# 	print(comidas)

# while (comida := input('Que comida te gusta?').lower()) != 'salir':
# 	comidas.append(comida)
# 	print(comidas)

#**Asignar funciones a variables

# tenemos que tener en cuenta que vamos a asignar una direccion de memoria.

# def hola():
# 	print("hola")
# h = hola
# h()

#**funciones de orden superior

# son funciones que hacen una de dos cosas: aceptan una funcion como argumento o retornan un funcion como resultado

# def hablarAlto(texto):
# 	return texto.upper()
#
# def hablarBajo(texto):
# 	return texto.lower()
#
# def hola(func):
# 	texto = func('Hola')
# 	print(texto)
#
# hola(hablarAlto)
# hola(hablarBajo)
#
# def divisor(a):
# 	def dividendo(b):
# 		return b/a
# 	return dividendo
#
# divide = divisor(2)
#
# print(divide(10))

#**Funciones lambda
# se utiliza cuando vas usar un funcion por un corto periodo de tiempo para luego desecharla acepta cualquier cantidad de argumentos
#** sintaxis
#  lambda parametro: expresion

# def doble(x):
# 	return x*2
#
# print(doble(5))

# doble = lambda x: x*2
# multiplicar = lambda x, y: x*y
# suma = lambda x, y, z: x+y+z
# nombre_completo = lambda nombre, apellido: f'{nombre} {apellido}'
# check_edad = lambda edad: True if edad >= 18 else False
#
# print(doble(5))
# print(multiplicar(5, 6))
# print(suma(5, 6, 7))
# print(nombre_completo('Gabriel', 'Casanare'))
# print(check_edad(18))

#**Como ordenar iterables en Python
# para hacer esto utilizaremos la funcion con el objeto o dato que necesitamo ordenar. pero en el caso de las tuplas debemos usar el metodo sorted()

# estudiantes = ['Juan', 'Alex', 'Jorge', 'Lucy', 'Pedro']
# estudiantes2 = ('Juan', 'Alex', 'Jorge', 'Lucy', 'Pedro')

# estudiantes3 = sorted(estudiantes2)
# estudiantes4 = sorted(estudiantes2, reverse=True)
# estudiantes.sort()
# estudiantes.sort(reverse=True)

# for i in estudiantes:
# 	print(i)

# for i in estudiantes4:
# 	print(i)

# estudiantes = (
# 	('Juan', 'F', 60),
# 	('Alex', 'A', 24),
# 	('Jorge', 'D', 33),
# 	('Lucia', 'B', 19),
# 	('Pedro', 'C', 43)
# )
#
# calificacion = lambda tupla: tupla[1]
# edad = lambda tupla: tupla[2]
#
# #estudiantes.sort(key=edad)
#
# estudiantes2 = sorted(estudiantes, key=edad)
#
# for i in estudiantes2:
# 	print(i)

#** Map

#  Se utiliza para aplicar una funcion a un iterable, retornando una lista con los datos alterados, para estos vamos a pasar a la funcion map dos argumentos map(iterable, funcion)

# tienda = [
# 	('Camisa', 20.00),
# 	('Pantalones', 25.00),
# 	('Chaqueta', 50.00),
# 	('Medias', 10.00)
# ]
#
# fun_euro = lambda datos: (datos[0], datos[1]*0.96)
#
# tienda2 = list(map(fun_euro, tienda))
# print(type(tienda2))
#
# for i in tienda2:
# 	print(i)

#** Filter

# Crea una coleccion de elementos a partir de un iterable para los cuales una funcion devuelve verdadero

# amigos = [
# 	('Juan', 22),
# 	('Maria', 19),
# 	('Pedro', 25),
# 	('Laura', 17),
# 	('Carlos', 20),
# 	('Sofia', 16),
# ]
#
# edad = lambda dato: dato[1] >= 18
#
# amigos_de_bebida = list(filter(edad, amigos))
#
# for i in amigos_de_bebida:
# 	print(i)

#** Reduce

# aplica una funcion de tu eleccion a un iterable y lo reduce a un unico valor acumulativo

# import functools
#
# letras = ['H', 'O', 'L', 'A']
#
# palabra = functools.reduce(lambda x, y: x+y, letras)
# print(palabra)

# factorial = [5, 4, 3, 2, 1]

# resultado = functools.reduce(lambda x, y: x*y, factorial)
# print(resultado)

#** Compresiones de listas

# Una forma de crear una nueva lista con menos sintaxis o evitar el uso de funciones lambda

# cuadrado = []
#
# for i in range(1, 11):
# 	cuadrado.append(i*i)
#
# print(cuadrado)

# cuadrado = [i*i for i in range(1, 11)]
# print(cuadrado)
#
# estudiantes = [100, 90, 80, 70, 60, 50, 40, 30, 0]
#
# estudiantes_aprobados = [i for i in estudiantes if i >= 60]
# print(estudiantes_aprobados)

#** Comprension de diccionario

# diccionario = {key: expresion for (key, value) in iterable}
# diccionario = {key: expresion for (key, value) in iterable if condicion}
# diccionario = {key: expresion for (if/else) in iterable}
# diccionario = {key: fUNCTION for (key, value) in iterable}

# ciudades_en_F = {
# 	'New york': 32,
# 	'Boston': 75,
# 	'Los Angeles': 100,
# 	'Chicago': 50
# }
#
# ciudades_en_C = {
# 	key: round((value-32)*(5/9)) for (key,value) in ciudades_en_F.items()
# }
#
# print(ciudades_en_C)

# clima = {
# 	'New York': 'nieve',
# 	'Boston': 'soleado',
# 	'Los Angeles': 'soleado',
# 	'Chicago': 'nublado'
# }
# clima_soleado = {
# 	key: value for (key, value) in clima.items() if value == 'soleado'
# }
# print(clima_soleado)

# def check_temp(value):
# 	if value >= 70:
# 		return "Calor"
# 	elif 60 >= value >= 40:
# 		return "Normal"
# 	else:
# 		return "Frio"

# clima = {
#  	'New york': 32,
#  	'Boston': 75,
#  	'Los Angeles': 100,
#  	'Chicago': 50
# }

# clima2 = {key: ('Calor' if value >= 40 else 'Frio') for (key, value) in clima.items()}
# clima2 = {key: check_temp(value) for (key, value) in clima.items()}

# print(clima2)

#** Funcion ZIP
# agregara elementos de dos o mas iterables, creando un elemento de tipo zip

# nombre_usuario = ['Alex', 'Smith', 'Hermano']
# contrasena = ('123', 'abc', 'contra')
#
# usuarios = zip(nombre_usuario, contrasena)
#
# for i in usuarios:
# 	print(i)

#** if __name__ == '__main__'
# el codigo que tenga esta declarion puede tomarse como un programa independiente o si se esta importando como un modulo
#para __name__ se importara como main, 

#**Modulo time
# hoy veremos la como utilizar las funciones de tiempo en nuestros programas de python

# import time

# print(time.ctime(0))
# print(time.time())
# print(time.ctime(time.time()))

# tiempo_actual = time.localtime()
# print(tiempo_actual)

# tiempo = time.strftime("%d %B %y %H:%M:%S", tiempo_actual)

# print(tiempo)

#**Modulo threading
# esta es la respuesta para poder ejecutar tareas concurrentes, un hilo es un flujo de ejecucion, cada hilo puede llevar su proceso independientemente.

# import threading
# import time

# print(threading.active_count())
# print(threading.enumerate())

# def desayunar():
# 	print("Iniciando Desayunar...")
# 	time.sleep(3)
# 	print("Finalizando...")
#
# def tomar_cafe():
# 	print("Iniciando tomar cafe...")
# 	time.sleep(4)
# 	print("Finalizando...")
#
# def estudiar():
# 	print("Iniciando estudiar...")
# 	time.sleep(5)
# 	print("Finalizando...")
#
# inicio = time.perf_counter()
#
# x = threading.Thread(target=desayunar, args=())
# x.start()
#
# y = threading.Thread(target=tomar_cafe, args=())
# y.start()
#
# z = threading.Thread(target=estudiar, args=())
# z.start()
#
# x.join()
# y.join()
# z.join()

# desayunar()
# tomar_cafe()
# estudiar()

# fin = time.perf_counter()
#
# tiempo = fin-inicio
#
# print(tiempo)

#** Hilos demonios
# son hilos que se ejecutan en segundo plano y no son importante para su programa, estos permaneceran vivos hasta que termine su tarea.

# import threading
# import time
#
# def tiempo():
# 	print()
# 	print()
# 	contador = 0
# 	while True:
# 		time.sleep(1)
# 		contador += 1
# 		print(f'{contador} segundos')
#
# x = threading.Thread(target=tiempo, daemon=True)
# x.start()
#
# entrada = input('desea Salir?')

#**Multiprocesamiento

# la accion de ejecutar tareas en paralelo en diferentes nucleos de la cpu, diferente a los hilos,  ya que en los hilos solo se ejecutan de uno a la vez no en paralelo.

import multiprocessing
from multiprocessing import Process, cpu_count
import time

# si trabajas en windows es probable agregar el if __name__ == '__main__': ya que cuando ejecutemos un programa tenemos un proceso principal en ejecucion y de este derivaran los demas procesos.

# def contador(num):
# 	cont = 0
# 	while cont < num:
# 		cont += 1
#
# def main():
# 	iniciar = time.perf_counter()
#
# 	a = Process(target=contador, args=(250000000,))
# 	b = Process(target=contador, args=(250000000,))
# 	c = Process(target=contador, args=(250000000,))
# 	d = Process(target=contador, args=(250000000,))
#
# 	a.start()
# 	b.start()
# 	c.start()
# 	d.start()
#
# 	a.join()
# 	b.join()
# 	c.join()
# 	d.join()
#
# 	fin = time.perf_counter()
# 	tiempo = fin-iniciar
#
# 	print(f'Finalizo: {tiempo} segundos')
# 	print(cpu_count())
#
# if __name__ == "__main__":
# 	main()

#** Interfaz de usuario

# para esto estaremos usando tkinder que es un modulo para construir interfaces, antes de eso establezcamos la diferencia entre ventanas y widgets, los widgetsz son elementos de interfaz grafica, y las ventanas son contenedores que nos van a ayudar a alojar esos widgets

# from tkinter import *
#
# window = Tk()
#
# window.geometry('800x800')
# window.title('El Dani')
#
# icono = PhotoImage(file='Icono.svg')
# window.iconphoto(True, icono)
# window.config(background='#c1a1d1')
#
# window.mainloop()