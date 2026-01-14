#!/bin/bash

# Pedir al usuario el tamaño del Sudoku
echo "Introduce el tamaño del Sudoku entre 4, 9, 16 o 25 (Cualquier otra cosa ejecutará con un sudoku sin solución): "
read tamano

archivo_sudoku=""

case $tamano in
    4)
        echo "Seleccione una prueba para 4x4 (4, 8 ,12 o 16 celdas vacias o sudoku 4x4):"
        echo "1) prueba4"
        echo "2) prueba8"
        echo "3) prueba12"
        echo "4) prueba16"
        echo "5) prueba4x4"
        read -p "Elija una opción (1-5): " prueba
        case $prueba in
            1) archivo_sudoku="pruebas/sudoku4x4_4.txt" ;;
            2) archivo_sudoku="pruebas/sudoku4x4_8.txt" ;;
            3) archivo_sudoku="pruebas/sudoku4x4_12.txt" ;;
            4) archivo_sudoku="pruebas/sudoku4x4_16.txt" ;;
            5) archivo_sudoku="pruebas/sudoku4x4.txt" ;;
            *) echo "Opción inválida, eligiendo prueba4x4 por defecto." && archivo_sudoku="pruebas/sudoku4x4.txt" ;;
        esac
        ;;
    9)
        echo "Seleccione una prueba para 9x9 (20, 40 ,60 o 81 celdas vacias o sudoku 9x9):"
        echo "1) prueba20"
        echo "2) prueba40"
        echo "3) prueba60"
        echo "4) prueba81"
        echo "5) prueba9x9"
        read -p "Elija una opción (1-5): " prueba
        case $prueba in
            1) archivo_sudoku="pruebas/sudoku9x9_20.txt" ;;
            2) archivo_sudoku="pruebas/sudoku9x9_40.txt" ;;
            3) archivo_sudoku="pruebas/sudoku9x9_60.txt" ;;
            4) archivo_sudoku="pruebas/sudoku9x9_81.txt" ;;
            5) archivo_sudoku="pruebas/sudoku9x9.txt" ;;
            *) echo "Opción inválida, eligiendo prueba9x9 por defecto." && archivo_sudoku="pruebas/sudoku9x9.txt" ;;
        esac
        ;;
    16)
        echo "Seleccione una prueba para 16x16 (64, 128 ,192 o 256 celdas vacias o sudoku 16x16):"
        echo "1) prueba64"
        echo "2) prueba128"
        echo "3) prueba192"
        echo "4) prueba256"
        echo "5) prueba16x16"
        read -p "Elija una opción (1-5): " prueba
        case $prueba in
            1) archivo_sudoku="pruebas/sudoku16x16_64.txt" ;;
            2) archivo_sudoku="pruebas/sudoku16x16_128.txt" ;;
            3) archivo_sudoku="pruebas/sudoku16x16_192.txt" ;;
            4) archivo_sudoku="pruebas/sudoku16x16_256.txt" ;;
            5) archivo_sudoku="pruebas/sudoku16x16.txt" ;;
            *) echo "Opción inválida, eligiendo prueba16x16 por defecto." && archivo_sudoku="pruebas/sudoku16x16.txt" ;;
        esac
        ;;
    25)
        echo "Seleccione una prueba para 25x25 (156, 312 ,468 o 625 celdas vacias o sudoku 25x25):"
        echo "1) prueba156"
        echo "2) prueba312"
        echo "3) prueba468"
        echo "4) prueba625"
        echo "5) prueba25x25"
        read -p "Elija una opción (1-5): " prueba
        case $prueba in
            1) archivo_sudoku="pruebas/sudoku25x25_156.txt" ;;
            2) archivo_sudoku="pruebas/sudoku25x25_312.txt" ;;
            3) archivo_sudoku="pruebas/sudoku25x25_468.txt" ;;
            4) archivo_sudoku="pruebas/sudoku25x25_625.txt" ;;
            5) archivo_sudoku="pruebas/sudoku25x25.txt" ;;
            *) echo "Opción inválida, eligiendo prueba25x25 por defecto." && archivo_sudoku="pruebas/sudoku25x25.txt" ;;
        esac
        ;;
    *)
        archivo_sudoku="pruebas/sudokuSinSol.txt" ;;
esac


echo "Cargando Sudoku desde el archivo: $archivo_sudoku"

# Comprobar si el archivo existe
if [[ ! -f "$archivo_sudoku" ]]; then
    echo "El archivo $archivo_sudoku no existe. Asegúrate de que el archivo esté presente."
    exit 1
fi

if [[ ! -f "minisat-master/build/minisat" ]]; then
    echo "Compilando Minisat..."
    cd minisat-master/
    cmake ..
    make
    cd ../..
else
    echo "Minisat ya está compilado. Continuando..."
fi

g++ -o sudoku sudoku.cpp

g++ -o completarSudoku completarSudoku.cpp

g++ -o comprobarSudoku comprobarSudoku.cpp

./sudoku $archivo_sudoku

if [ $? -eq 1 ]; then
    exit 1
fi

cd minisat-master/build/

# Usar minisat para resolver el Sudoku (suponiendo que ya tienes un archivo CNF generado)
./minisat ../../cnf-file.cnf > resultado.txt


# Regresar al directorio principal
cd ../..

./completarSudoku $archivo_sudoku minisat-master/build/resultado.txt

./comprobarSudoku sudoku_resuelto.txt