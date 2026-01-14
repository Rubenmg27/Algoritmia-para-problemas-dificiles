#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <tuple>
#include <string>

using namespace std;

struct Tripleta {
    int i, j, k;
};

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

void escribir_solucion(vector<vector<int>>& sudoku, const string solucion_name, int size){
    ifstream infile(solucion_name);
    string line;

    if (!infile.is_open()) {
        cerr << "Error al abrir el archivo para leer." << endl;
        return;
    }

    // Leer la primera línea y verificar si es SAT o UNSAT
    getline(infile, line);
    
    if (line == "SAT") {
        cout << "Solución SAT encontrada. Continuamos procesando la solución." << endl;

        stringstream ss;
        ss << infile.rdbuf();  

        string satSolution;

        while (ss >> satSolution) {
            if (satSolution == "0") continue;  

            int var_ij_k = stoi(satSolution);


            if (var_ij_k > 0) {
                // Calculamos i, j, k
                int i = (var_ij_k - 1) / (size * size);  
                int j = ((var_ij_k - 1) % (size * size)) / size;  
                int k = (var_ij_k - 1) % size + 1;  

                sudoku[i][j] = k;
            }
        }
    }
}

// Función para guardar el Sudoku en un archivo
void saveSudokuToFile(const vector<vector<int>>& sudoku, const string& filename) {
    ofstream outfile(filename);
    
    if (!outfile.is_open()) {
        cerr << "Error al abrir el archivo para escribir." << endl;
        return;
    }

    for (const auto& row : sudoku) {
        for (int num : row) {
            outfile << num << " ";  
        }
        outfile << endl;  
    }

    outfile.close();
}


int main(int argc, char* argv[]){
    if (argc != 3) {
        cerr << "Uso: " << argv[0] << "<archivo_sudoku> <solucion_sudoku>" << endl;
        return 1;
    }

    vector<vector<int>> sudoku;
    int size = 0;

    if (!read_sudoku_from_file(argv[1], sudoku, size)) {
        return 1;
    }

    escribir_solucion(sudoku,argv[2],size);
    
    saveSudokuToFile(sudoku,"sudoku_resuelto.txt");

    return 0;
}