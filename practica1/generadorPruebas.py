#!/usr/bin/env python3

import random

def generar_enteros_uniforme(nombre_archivo, num_numeros, max_valor):
    """Generates a uniformly distributed set of integers."""
    with open(nombre_archivo, 'w') as archivo:
        for _ in range(num_numeros):
            archivo.write(f"{random.randint(0, max_valor)}\n")

def generar_enteros_cifras(nombre_archivo, num_numeros, max_valor):
    """Generates numbers with a uniform distribution of digits."""
    max_digits = len(str(max_valor))
    with open(nombre_archivo, 'w') as archivo:
        for _ in range(num_numeros):
            number_str = ''.join([str(random.randint(0, 9)) for _ in range(random.randint(1, max_digits))])
            archivo.write(f"{int(number_str)}\n")

def generar_enteros_repetidos(nombre_archivo, num_numeros, max_valor):
    """Generates a set of random integers with duplicates allowed."""
    posibles_valores = [random.randint(0, max_valor) for _ in range(num_numeros // 2)]  # Smaller pool to ensure duplicates
    with open(nombre_archivo, 'w') as archivo:
        for _ in range(num_numeros):
            archivo.write(f"{random.choice(posibles_valores)}\n")

def generar_enteros_ordenados(nombre_archivo, num_numeros, max_valor):
    """Generates a set of integers that are already sorted."""
    sorted_numbers = sorted([random.randint(0, max_valor) for _ in range(num_numeros)])
    with open(nombre_archivo, 'w') as archivo:
        for number in sorted_numbers:
            archivo.write(f"{number}\n")

# Parameters
max_valor = 10**11

# Generate datasets for each function, changing num_numeros from 1000 to 10000
for num_numeros in range(1000, 11000, 1000):
    generar_enteros_uniforme(f"./pruebas10dig/uniforme_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_cifras(f"./pruebas10dig/cifras_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_repetidos(f"./pruebas10dig/repetidos_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_ordenados(f"./pruebas10dig/ordenado_{num_numeros}.txt", num_numeros, max_valor)

max_valor = 10**21

# Generate datasets for each function, changing num_numeros from 1000 to 10000
for num_numeros in range(1000, 11000, 1000):
    generar_enteros_uniforme(f"./pruebas20dig/uniforme_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_cifras(f"./pruebas20dig/cifras_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_repetidos(f"./pruebas20dig/repetidos_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_ordenados(f"./pruebas20dig/ordenado_{num_numeros}.txt", num_numeros, max_valor)

max_valor = 10**31

# Generate datasets for each function, changing num_numeros from 1000 to 10000
for num_numeros in range(1000, 11000, 1000):
    generar_enteros_uniforme(f"./pruebas30dig/uniforme_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_cifras(f"./pruebas30dig/cifras_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_repetidos(f"./pruebas30dig/repetidos_{num_numeros}.txt", num_numeros, max_valor)
    generar_enteros_ordenados(f"./pruebas30dig/ordenado_{num_numeros}.txt", num_numeros, max_valor)
