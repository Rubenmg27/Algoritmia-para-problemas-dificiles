#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np

if __name__ == "__main__":

    x = [0, 4, 9, 16, 25]
    y = [0, 0.246, 24.951, 251.646, 26413.303]
    y1 = [0, 0.018, 128.759, 50000, 100000]

    # Crear la gráfica
    plt.plot(x, y, marker='o', linestyle='-', color='b', label='Nuestro programa')  # Línea azul
    plt.plot(x, y1, marker='o', linestyle='--', color='r', label='Sudoku Solver G4G')  # Línea roja

    # Títulos y etiquetas
    plt.title('Sudokus')
    plt.xlabel('Tamaño por lado')
    plt.ylabel('Milisegundos')



    # Ajustar la visualización de la cuadrícula
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)

    # Mostrar leyenda
    plt.legend()

    # Mostrar la gráfica
    plt.show()
