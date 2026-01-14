#include <iostream>
#include <vector>
#include <fstream>
#include <sstream>
#include <cmath>
#include <unordered_set>

using namespace std;

// Función para leer el Sudoku desde un archivo
bool read_sudoku_from_file(const string& filename, vector<vector<int>>& board, int& size) {
    ifstream file(filename);
    if (!file.is_open()) {
        cerr << "Error al abrir el archivo " << filename << endl;
        return false;
    }

    string line;
    size = 0;

    // Leer el archivo línea por línea
    while (getline(file, line)) {
        stringstream ss(line);
        vector<int> row;
        string ch;
        
        // Leer los caracteres de la línea
        while (ss >> ch) {
            int num = 0;

            // Si encontramos un asterisco, lo tratamos como un valor vacío (0)
            if (ch == "*") {
                num = 0;
            }
            else {
                num = stoi(ch);  // Convertir el carácter a número
            }

            row.push_back(num);
        }

        // Si es la primera fila, establecer el tamaño del Sudoku
        if (size == 0) {
            size = row.size();  // Determinamos el tamaño (número de columnas)
        }

        // Aseguramos que todas las filas tengan el mismo tamaño
        if (row.size() != size) {
            cerr << "El Sudoku no tiene un número consistente de columnas." << endl;
            return false;
        }

        // Agregar la fila al tablero
        board.push_back(row);
    }

    file.close();
    return true;
}

// Verifica si hay números repetidos en una fila
bool verificarFila(const vector<vector<int>>& tablero, int fila, int size) {
    unordered_set<int> elementos;
    for (int col = 0; col < size; col++) {
        int num = tablero[fila][col];
        if (elementos.find(num) != elementos.end()) {
            return false; // Número repetido en la fila
        }
        elementos.insert(num);
    }
    return true;
}

// Verifica si hay números repetidos en una columna
bool verificarColumna(const vector<vector<int>>& tablero, int col, int size) {
    unordered_set<int> elementos;
    for (int fila = 0; fila < size; fila++) {
        int num = tablero[fila][col];
        if (elementos.find(num) != elementos.end()) {
            return false; // Número repetido en la columna
        }
        elementos.insert(num);
    }
    return true;
}

// Verifica si hay números repetidos en un subcuadro 4x4
bool verificarSubcuadro(const vector<vector<int>>& tablero, int filaInicio, int colInicio, int size) {
    unordered_set<int> elementos;
    for (int i = 0; i < sqrt(size); i++) {
        for (int j = 0; j < sqrt(size); j++) {
            int num = tablero[filaInicio + i][colInicio + j];
            if (elementos.find(num) != elementos.end()) {
                return false; // Número repetido en el subcuadro
            }
            elementos.insert(num);
        }
    }
    return true;
}

// Función principal para verificar el Sudoku
bool verificarSudoku(const vector<vector<int>>& tablero, int size) {
    // Verificar filas
    for (int i = 0; i < size; i++) {
        if (!verificarFila(tablero, i,size)) {
            cout << "Fila " << i + 1 << " tiene números repetidos." << endl;
            return false;
        }
    }

    // Verificar columnas
    for (int i = 0; i < size; i++) {
        if (!verificarColumna(tablero, i, size)) {
            cout << "Columna " << i + 1 << " tiene números repetidos." << endl;
            return false;
        }
    }

    // Verificar subcuadros 
    for (int i = 0; i < size; i += sqrt(size)) {
        for (int j = 0; j < size; j += sqrt(size)) {
            if (!verificarSubcuadro(tablero, i, j , size)) {
                cout << "Subcuadro" << size << "x" << size << " en la posición (" << i / sqrt(size) + 1 << ", " << j / sqrt(size) + 1 << ") tiene números repetidos." << endl;
                return false;
            }
        }
    }

    return true;
}

int main(int argc, char* argv[]) {
    if (argc != 2) {
        cerr << "Uso: " << argv[0] << " <archivo_sudoku>" << endl;
        return 1;
    }

    // Representación del Sudoku proporcionado (en este caso, las celdas contienen números del 1 al 16)
    vector<vector<int>> sudoku;
    int size;

    read_sudoku_from_file(argv[1], sudoku, size);

    // Verificar el Sudoku
    if (verificarSudoku(sudoku, size)) {
        cout << "El Sudoku está correctamente resuelto." << endl;
    } else {
        cout << "El Sudoku no está correctamente resuelto." << endl;
    }

    return 0;
}
