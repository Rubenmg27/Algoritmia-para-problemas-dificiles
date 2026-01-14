#!/usr/bin/env python3

import matplotlib.pyplot as plt

def leer_tiempos_de_archivo(filename):
    with open(filename, 'r') as f:
        current_algorithm = None
        for line in f:
            line = line.strip()  # Eliminar espacios en blanco

            if line == "BucketSort":
                current_algorithm = "BucketSort"
            elif line == "MergeSort":
                current_algorithm = "MergeSort"
            elif line == "QuickSort":
                current_algorithm = "QuickSort"
            elif line:  # Asegurarse de que la línea no esté vacía
                if current_algorithm == "BucketSort":
                    bucket_sort_times.append(float(line))
                elif current_algorithm == "MergeSort":
                    merge_sort_times.append(float(line))
                elif current_algorithm == "QuickSort":
                    quick_sort_times.append(float(line))

def leer_tiempos_de_metodo(archivos):
    for filename in archivos:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()  # Eliminar espacios en blanco

                if line == "BucketSort":
                    current_algorithm = "BucketSort"
                elif line == "MergeSort":
                    current_algorithm = "MergeSort"
                elif line == "QuickSort":
                    current_algorithm = "QuickSort"
                elif line:  # Asegurarse de que la línea no esté vacía
                    if current_algorithm == "BucketSort":
                        if "ordenado" in filename:
                            bucket_sort_times_ordenadas.append(float(line))
                        elif "cifras" in filename:
                            bucket_sort_times_cifras.append(float(line))
                        elif "repetidos" in filename:
                            bucket_sort_times_repetidos.append(float(line))
                        elif "uniforme" in filename:
                            bucket_sort_times_uniformes.append(float(line))
                    elif current_algorithm == "MergeSort":
                        if "ordenado" in filename:
                            merge_sort_times_ordenadas.append(float(line))
                        elif "cifras" in filename:
                            merge_sort_times_cifras.append(float(line))
                        elif "repetidos" in filename:
                            merge_sort_times_repetidos.append(float(line))
                        elif "uniforme" in filename:
                            merge_sort_times_uniformes.append(float(line))
                    elif current_algorithm == "QuickSort":
                        if "ordenado" in filename:
                            quick_sort_times_ordenadas.append(float(line))
                        elif "cifras" in filename:
                            quick_sort_times_cifras.append(float(line))
                        elif "repetidos" in filename:
                            quick_sort_times_repetidos.append(float(line))
                        elif "uniforme" in filename:
                            quick_sort_times_uniformes.append(float(line))

def leer_tiempos_por_cifras(archivos):
    for filename in archivos:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()  # Eliminar espacios en blanco

                if line == "BucketSort":
                    current_algorithm = "BucketSort"
                elif line == "MergeSort":
                    current_algorithm = "MergeSort"
                elif line == "QuickSort":
                    current_algorithm = "QuickSort"
                elif line:  # Asegurarse de que la línea no esté vacía
                    if current_algorithm == "BucketSort":
                        if "10" in filename:
                            bucket_sort_times_10.append(float(line))
                        elif "20" in filename:
                            bucket_sort_times_20.append(float(line))
                        elif "30" in filename:
                            bucket_sort_times_30.append(float(line))
                    elif current_algorithm == "MergeSort":
                        if "10" in filename:
                            merge_sort_times_10.append(float(line))
                        elif "20" in filename:
                            merge_sort_times_20.append(float(line))
                        elif "30" in filename:
                            merge_sort_times_30.append(float(line))
                    elif current_algorithm == "QuickSort":
                        if "10" in filename:
                            quick_sort_times_10.append(float(line))
                        elif "20" in filename:
                            quick_sort_times_20.append(float(line))
                        elif "30" in filename:
                            quick_sort_times_30.append(float(line))

if __name__ == "__main__":

    # Sample data
    bucket_sort_times = [0]
    merge_sort_times = [0]
    quick_sort_times = [0]

    bucket_sort_times_cifras = [0]
    merge_sort_times_cifras = [0]
    quick_sort_times_cifras = [0]

    bucket_sort_times_repetidos = [0]
    merge_sort_times_repetidos = [0]
    quick_sort_times_repetidos = [0]

    bucket_sort_times_ordenadas = [0]
    merge_sort_times_ordenadas = [0]
    quick_sort_times_ordenadas = [0]

    bucket_sort_times_uniformes = [0]
    merge_sort_times_uniformes = [0]
    quick_sort_times_uniformes = [0]

    bucket_sort_times_10 = [0]
    merge_sort_times_10 = [0]
    quick_sort_times_10 = [0]

    bucket_sort_times_20 = [0]
    merge_sort_times_20 = [0]
    quick_sort_times_20 = [0]

    bucket_sort_times_30 = [0]
    merge_sort_times_30 = [0]
    quick_sort_times_30 = [0]



    x = [0, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]
    x_real = [0, 290, 580, 870, 1160, 1450, 1740, 2030, 2320, 2610, 2900]

    #Ficheros con resultados
    cifras_10 = "./resultados/tiempos_cifras_10.txt"
    cifras_20 = "./resultados/tiempos_cifras_20.txt"
    cifras_30 = "./resultados/tiempos_cifras_30.txt"
    repetidos_10 = "./resultados/tiempos_repetidos_10.txt"
    repetidos_20 = "./resultados/tiempos_repetidos_20.txt"
    repetidos_30 = "./resultados/tiempos_repetidos_30.txt"
    uniforme_10 = "./resultados/tiempos_uniforme_10.txt"
    uniforme_20 = "./resultados/tiempos_uniforme_20.txt"
    uniforme_30 = "./resultados/tiempos_uniforme_30.txt"
    ordenado_10 = "./resultados/tiempos_ordenado_10.txt"
    ordenado_20 = "./resultados/tiempos_ordenado_20.txt"
    ordenado_30 = "./resultados/tiempos_ordenado_30.txt"
    reales = "./resultados/tiempos_reales.txt"

    #leer_tiempos_de_archivo()


    archivos = [uniforme_10, uniforme_20, uniforme_30]
    leer_tiempos_por_cifras(archivos)
    

    # Create a figure and an axis
    plt.figure(figsize=(10, 6))

    # Plot the data
    #plt.plot(x_real, bucket_sort_times, marker='o', linestyle='-', label='Bucket Sort')
    #plt.plot(x_real, merge_sort_times, marker='o', linestyle='-', label='Merge Sort')
    #plt.plot(x_real, quick_sort_times, marker='o', linestyle='-', label='Quick Sort')

    #plt.plot(x, quick_sort_times_ordenadas, marker='o', linestyle='-', label='Ordenados')
    #plt.plot(x, quick_sort_times_uniformes, marker='o', linestyle='-', label='Uniformes')
    #plt.plot(x, quick_sort_times_repetidos, marker='o', linestyle='-', label='Repetidos')
    #plt.plot(x, quick_sort_times_cifras, marker='o', linestyle='-', label='Cifras')

    plt.plot(x, quick_sort_times_10, marker='o', linestyle='-', label='10 cifras')
    plt.plot(x, quick_sort_times_20, marker='o', linestyle='-', label='20 cifras')
    plt.plot(x, quick_sort_times_30, marker='o', linestyle='-', label='30 cifras')

    # Add labels and a title
    plt.title('Tiempo de ejecución (quicksort)')
    plt.xlabel('Tamaño de entrada(n)')
    plt.ylabel('Tiempo (microsegundos)')
    plt.xticks(x)
    plt.ticklabel_format(style='plain', axis='y')
    # Show a legend
    plt.legend()

    # Save the plot as a PNG file
    #plt.savefig('/home/sergio/Escritorio/AlgoritmiaPD/plot_output.png')
    plt.savefig('/home/ruben/algoritmia/practica1/plot_output.png')

    # If needed, print a confirmation message
    print("Plot saved as plot_output.png")
