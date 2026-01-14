#!/usr/bin/env python3

import time
import os
import pandas as pd

def insertion_sort(bucket):
    for i in range(1, len(bucket)):
        key = bucket[i]
        j = i - 1
        while j >= 0 and bucket[j] > key:
            bucket[j + 1] = bucket[j]
            j -= 1
        bucket[j + 1] = key

def bucket_sort(arr):
    n = len(arr)
    buckets = [[] for _ in range(n)]

    # Put array elements in different buckets
    for num in arr:
        bi = int(num * (n - 1))  # Subtract 1 to prevent out-of-range index
        buckets[bi].append(num)

    # Sort individual buckets using insertion sort
    for bucket in buckets:
        insertion_sort(bucket)

    # Concatenate all buckets into arr[]
    index = 0
    for bucket in buckets:
        for num in bucket:
            arr[index] = num
            index += 1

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


def normalize(arr):
    min_val = min(arr)
    max_val = max(arr)
    return [(x - min_val) / (max_val - min_val) for x in arr]

def rellenarArray(directory,filenames,arrayA):
    for filename in filenames:
        filepath = os.path.join(directory, filename)
        arr = read_numbers_from_file(filepath)
        #min_val = min(arr)
        #max_val = max(arr)
        normalized_arr = normalize(arr)

        # Measure sorting time
        start_time = time.time()
        bucket_sort(normalized_arr)
        elapsed_time = time.time() - start_time

        arrayA.append(elapsed_time* 1000000)  # Store the sorting time in cifras array
        #print(filenames)
        #print(f"Sorted array from {filename} is:")
        #print_list(arr)

def rellenarReales(directory,filenames,arrayA):
    for filename in filenames:
        filepath = os.path.join(directory, filename)
        df = pd.read_csv(filepath)
        vector = df.iloc[:, 0].tolist()
        normalized_arr = normalize(vector)
        start_time = time.time()
        bucket_sort(normalized_arr)
        elapsed_time = time.time() - start_time

        arrayA.append(elapsed_time*1000000)

def escribir_tiempos_en_archivo(filename, tiempos):
    with open(filename, 'a') as f:
        f.write("BucketSort\n")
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

    filenameLimit = 'uniforme_limite.txt'
    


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