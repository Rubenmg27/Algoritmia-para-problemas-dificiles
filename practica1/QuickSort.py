#!/usr/bin/env python3

import time
import os
import matplotlib
import pandas as pd

def median_of_three(arr, low, high):
    mid = (low + high) // 2
    a = arr[low]
    b = arr[mid]
    c = arr[high]
    
    # Ordenar y devolver el índice de la mediana
    if (a > b) != (a > c):
        return low
    elif (b > a) != (b > c):
        return mid
    else:
        return high

# Partition function
def partition(arr, low, high):
    
    # Choose the pivot
    pivot_index = median_of_three(arr, low, high)
    swap(arr, pivot_index, high)
    pivot = arr[high]
    
    # Index of smaller element and indicates 
    # the right position of pivot found so far
    i = low - 1
    
    # Traverse arr[low..high] and move all smaller
    # elements to the left side. Elements from low to 
    # i are smaller after every iteration
    for j in range(low, high):
            if arr[j] < pivot:
                i += 1
                swap(arr, i, j)

    swap(arr, i+1, high)
    return i + 1

# Swap function
def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

# The QuickSort function implementation
def quickSort(arr, low, high):
    if low < high:
        
        # pi is the partition return index of pivot
        pi = partition(arr, low, high)
        
        # Recursion calls for smaller elements
        # and greater or equals elements
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)


# Read numbers from file
def read_numbers_from_file(filename):
    with open(filename, 'r') as file:
        numbers = file.readlines()
    
    # Convert the read lines into a list of integers
    arr = [float(num.strip()) for num in numbers]
    return arr

# Function to print the array
def print_list(arr):
    for i in range(len(arr)):
        print(arr[i], end=" ")
    print()

def rellenarArray(directory,filenames,arrayA):
    for filename in filenames:
        filepath = os.path.join(directory, filename)
        arr = read_numbers_from_file(filepath)
        n = len(arr)

        # Measure sorting time
        start_time = time.time()
        quickSort(arr, 0, n - 1)
        elapsed_time = time.time() - start_time

        arrayA.append(elapsed_time*1000000)  # Store the sorting time in cifras array
        #print(filenames)
        #print(f"Sorted array from {filename} is:")
        #print_list(arr)

def rellenarReales(directory,filenames,arrayA):
    for filename in filenames:
        filepath = os.path.join(directory, filename)
        df = pd.read_csv(filepath)
        vector = df.iloc[:, 0].tolist()
        n = len(vector)
        start_time = time.time()
        quickSort(vector, 0, n - 1)
        elapsed_time = time.time() - start_time

        arrayA.append(elapsed_time*1000000)

def escribir_tiempos_en_archivo(filename, tiempos):
    with open(filename, 'a') as f:
        f.write("QuickSort\n")
        for tiempo in tiempos:
            f.write(f"{tiempo}\n")

if __name__ == "__main__":
    # Reading array from file

    cifras10 = []
    ordenado10 = []
    repetidos10 = []
    uniforme10 = []

    cifras20 = []
    ordenado20 = []
    repetidos20 = []
    uniforme20 = []

    cifras30 = []
    ordenado30 = []
    repetidos30 = []
    uniforme30 = []

    reales = []

    directory10 = './pruebas10dig/'
    directory20 = './pruebas20dig/'
    directory30 = './pruebas30dig/'
    directoryReal = './pruebasreales/'

    # File names for each case
    filenamesCifras = ['cifras_1000.txt', 'cifras_2000.txt', 'cifras_3000.txt', 'cifras_4000.txt', 
                        'cifras_5000.txt', 'cifras_6000.txt', 'cifras_7000.txt', 'cifras_8000.txt', 
                        'cifras_9000.txt', 'cifras_10000.txt']

    filenamesOrdenado = ['ordenado_1000.txt', 'ordenado_2000.txt', 'ordenado_3000.txt', 'ordenado_4000.txt', 
                            'ordenado_5000.txt', 'ordenado_6000.txt', 'ordenado_7000.txt', 'ordenado_8000.txt', 
                            'ordenado_9000.txt', 'ordenado_10000.txt']

    filenamesRepetidos = ['repetidos_1000.txt', 'repetidos_2000.txt', 'repetidos_3000.txt', 'repetidos_4000.txt', 
                            'repetidos_5000.txt', 'repetidos_6000.txt', 'repetidos_7000.txt', 'repetidos_8000.txt', 
                            'repetidos_9000.txt', 'repetidos_10000.txt']

    filenamesUniforme = ['uniforme_1000.txt', 'uniforme_2000.txt', 'uniforme_3000.txt', 'uniforme_4000.txt', 
                            'uniforme_5000.txt', 'uniforme_6000.txt', 'uniforme_7000.txt', 'uniforme_8000.txt', 
                            'uniforme_9000.txt', 'uniforme_10000.txt']

    filenamesReales= ['Precio_Medio_Suelo_Urbano290.csv', 'Precio_Medio_Suelo_Urbano580.csv', 'Precio_Medio_Suelo_Urbano870.csv', 'Precio_Medio_Suelo_Urbano1160.csv', 
                            'Precio_Medio_Suelo_Urbano1450.csv', 'Precio_Medio_Suelo_Urbano1740.csv', 'Precio_Medio_Suelo_Urbano2030.csv', 'Precio_Medio_Suelo_Urbano2320.csv', 
                            'Precio_Medio_Suelo_Urbano2610.csv', 'Precio_Medio_Suelo_Urbano2900.csv']
    
    


    # NÚMEROS DE HASTA 10 DÍGITOS

    rellenarArray(directory10,filenamesCifras,cifras10)
    rellenarArray(directory10,filenamesOrdenado,ordenado10)
    rellenarArray(directory10,filenamesRepetidos,repetidos10)
    rellenarArray(directory10,filenamesUniforme,uniforme10)
    #print(cifras10)

    # NÚMEROS DE HASTA 20 DÍGITOS
    
    rellenarArray(directory20,filenamesCifras,cifras20)
    rellenarArray(directory20,filenamesOrdenado,ordenado20)
    rellenarArray(directory20,filenamesRepetidos,repetidos20)
    rellenarArray(directory20,filenamesUniforme,uniforme20)
    #print(cifras20)


    # NÚMEROS DE HASTA 30 DÍGITOS

    rellenarArray(directory30,filenamesCifras,cifras30)
    rellenarArray(directory30,filenamesOrdenado,ordenado30)
    rellenarArray(directory30,filenamesRepetidos,repetidos30)
    rellenarArray(directory30,filenamesUniforme,uniforme30)
    #print(cifras30)

    rellenarReales(directoryReal,filenamesReales,reales)

    escribir_tiempos_en_archivo('./resultados/tiempos_reales.txt', reales)

    escribir_tiempos_en_archivo('./resultados/tiempos_cifras_10.txt', cifras10)
    escribir_tiempos_en_archivo('./resultados/tiempos_ordenado_10.txt', ordenado10)
    escribir_tiempos_en_archivo('./resultados/tiempos_repetidos_10.txt', repetidos10)
    escribir_tiempos_en_archivo('./resultados/tiempos_uniforme_10.txt', uniforme10)

    escribir_tiempos_en_archivo('./resultados/tiempos_cifras_20.txt', cifras20)
    escribir_tiempos_en_archivo('./resultados/tiempos_ordenado_20.txt', ordenado20)
    escribir_tiempos_en_archivo('./resultados/tiempos_repetidos_20.txt', repetidos20)
    escribir_tiempos_en_archivo('./resultados/tiempos_uniforme_20.txt', uniforme20)

    escribir_tiempos_en_archivo('./resultados/tiempos_cifras_30.txt', cifras30)
    escribir_tiempos_en_archivo('./resultados/tiempos_ordenado_30.txt', ordenado30)
    escribir_tiempos_en_archivo('./resultados/tiempos_repetidos_30.txt', repetidos30)
    escribir_tiempos_en_archivo('./resultados/tiempos_uniforme_30.txt', uniforme30)