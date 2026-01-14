#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <cmath>
#include <ctime>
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
            size = row.size();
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

bool esValida(const vector<vector<int>>& sudoku, int size) {
    int n = size;  // Tamaño de la cuadrícula, debe ser 9 para un Sudoku estándar
    int subCuadricula = sqrt(size);  // Suponiendo que el Sudoku es de tamaño n x n, el tamaño de las subcuadrículas será sqrt(n)

    // Verificar filas
    for (int i = 0; i < n; ++i) {
        unordered_set<int> fila;
        for (int j = 0; j < n; ++j) {
            int valor = sudoku[i][j];
            if (valor != 0) {
                // Si el número ya está en la fila, es inválido
                if (fila.find(valor) != fila.end()) {
                    return false;
                }
                fila.insert(valor);
            }
        }
    }

    // Verificar columnas
    for (int j = 0; j < n; ++j) {
        unordered_set<int> columna;
        for (int i = 0; i < n; ++i) {
            int valor = sudoku[i][j];
            if (valor != 0) {
                // Si el número ya está en la columna, es inválido
                if (columna.find(valor) != columna.end()) {
                    return false;
                }
                columna.insert(valor);
            }
        }
    }

    // Verificar subcuadrículas
    for (int i = 0; i < n; i += subCuadricula) {
        for (int j = 0; j < n; j += subCuadricula) {
            unordered_set<int> subcuadriculaSet;
            for (int k = 0; k < subCuadricula; ++k) {
                for (int l = 0; l < subCuadricula; ++l) {
                    int valor = sudoku[i + k][j + l];
                    if (valor != 0) {
                        if (subcuadriculaSet.find(valor) != subcuadriculaSet.end()) {
                            return false;
                        }
                        subcuadriculaSet.insert(valor);
                    }
                }
            }
        }
    }

    return true;  
}

// Función para mapear las variables
// Variable x_ij_k, donde i es la fila, j es la columna y k es el número (1-9)
int var(int i, int j, int k,int size) {
    return (i * size * size + j * size + k);  // Mapeo para la variable x_ij_k
}

int main(int argc, char* argv[]) {
    if (argc != 2) {
        cerr << "Uso: " << argv[0] << " <archivo_sudoku>" << endl;
        return 1;
    }

    // Tablero dinámico (puede tener cualquier tamaño)
    vector<vector<int>> sudoku;
    int size = 0;
    vector<string> clausulas;

    clock_t start = clock();

    // Leer el Sudoku desde el archivo
    if (!read_sudoku_from_file(argv[1], sudoku, size)) {
        return 1;
    }

    clock_t dif = clock();

    if(!esValida(sudoku, size)){
        cerr << "Sudoku no cumple las reglas"<< endl;
        return 1;
    }

    

    int num_var = 0;
    stringstream clausula;
    clock_t dife = clock();
    //1. Cada celda vacia tiene size valores posibles, por lo tanto tendra una variable por valor posible. No se pueden haber dos valores ciertos para la misma celda
    for(int i=0;i<size;i++){
        for(int j=0;j<size;j++){
            if(sudoku[i][j] == 0) {
                for( int k = 1; k <= size; k++){
                    clausula << var(i,j,k,size) << " ";
                }
                //añadir 9 variables Xij1VXij2V...VXij9
                clausulas.push_back( clausula.str() + "0");
                num_var += size;
                clausula.str("");
                clausula.clear();

                // Ningún número puede repetirse en la misma celda (i, j)
                for (int k1 = 1; k1 <= size; k1++) {
                    for (int k2 = k1 + 1; k2 <= size; k2++) {
                        clausula << -var(i, j, k1,size) << " " << -var(i, j, k2,size) << " 0";
                        clausulas.push_back(clausula.str());
                        clausula.str("");
                        clausula.clear();
                    }
                }
            }
        }
    }

    //2. No se puede repetir numero en la misma fila o columna
    for (int i=0; i<size; i++){
        for(int j=0;j<size;j++) {
            //para cada valor vacio recorremos la fila y la columna 
            if (sudoku[i][j]==0){
                //Recorrer fila
                for(int x=0;x<size;x++){
                    if(x != j){
                        if (sudoku[i][x]!=0){
                            clausula<< -var(i,j,sudoku[i][x],size) << " 0";
                            clausulas.push_back( clausula.str());
                            clausula.str("");
                            clausula.clear();
                        } else {
                            //Si esta en blanco deben ser valores distintos
                            for(int k=1; k<=size;k++){
                                stringstream clausula2;
                                clausula2 << -var(i,x,k,size) << " " << -var(i,j,k,size) << " 0";
                                clausulas.push_back( clausula2.str());
                            }
                        }
                    }
                }
                for(int y=0;y<size;y++){
                    if (y != i ){
                        if(sudoku[y][j]!=0){
                            clausula<< -var(i,j,sudoku[y][j],size) << " 0";
                            clausulas.push_back( clausula.str());
                            clausula.str("");
                            clausula.clear();
                        } else {
                            //Si esta en blanco deben ser valores distintos
                            for(int k=1; k<=size;k++){
                                stringstream clausula2;
                                clausula2 << -var(y,j,k,size) << " " << -var(i,j,k,size) << " 0";
                                clausulas.push_back( clausula2.str());
                            }
                        }
                    }
                }
            }
        }
    }

    //3. No mismos numeros en el mismo subcuadrado
    for(int subci=0;subci<sqrt(size);subci++){
        for(int subcj=0;subcj<sqrt(size);subcj++){
            
            for(int i1=0;i1<sqrt(size);i1++){
                for(int j1=0;j1<sqrt(size);j1++){
                    for(int i2= 0;i2<sqrt(size);i2++){
                        for(int j2=0;j2<sqrt(size);j2++){
                            if(sudoku[sqrt(size) * subci + i1][sqrt(size) * subcj + j1] == 0 && sudoku[sqrt(size) * subci + i2][sqrt(size) * subcj + j2] == 0 && (i1!= i2 && j1 != j2)){
                                // No pueden tener el mismo numero
                                for (int k = 1; k <= size; k++) {
                                    clausula << -var(sqrt(size) * subci + i1, sqrt(size) * subcj + j1, k,size) << " " << -var(sqrt(size) * subci + i2, sqrt(size) * subcj + j2, k, size) << " 0";
                                    clausulas.push_back(clausula.str());
                                    clausula.str("");
                                    clausula.clear();
                                }
                            } else if (sudoku[sqrt(size) * subci + i1][sqrt(size) * subcj + j1] == 0 && sudoku[sqrt(size) * subci + i2][sqrt(size) * subcj + j2] != 0 && (i1!= i2 && j1 != j2)){
                                clausula << -var(sqrt(size) * subci + i1, sqrt(size) * subcj + j1, sudoku[sqrt(size) * subci + i2][sqrt(size) * subcj + j2],size)<< " 0";
                                clausulas.push_back(clausula.str());
                                clausula.str("");
                                clausula.clear();
                            } else if (sudoku[sqrt(size) * subci + i1][sqrt(size) * subcj + j1] != 0 && sudoku[sqrt(size) * subci + i2][sqrt(size) * subcj + j2] == 0 && (i1!= i2 && j1 != j2)) {
                                clausula << -var(sqrt(size) * subci + i2, sqrt(size) * subcj + j2, sudoku[sqrt(size) * subci + i1][sqrt(size) * subcj + j1], size)<< " 0";
                                clausulas.push_back(clausula.str());
                                clausula.str("");
                                clausula.clear();
                            }
                        }
                    }
                }
            }
        }
    }

    clock_t end = clock();

    double duration = static_cast<double>(end - start) / CLOCKS_PER_SEC * 1000;

    cout << "Tiempo en milisegundos: " << duration  << endl;

    //Pintamos las clausulas en un fichero
    string filename = "cnf-file.cnf";
    ofstream file(filename);

    if (!file) {
        cerr << "Error abriendo el archivo!" << endl;
        return 1;
    }

    // Escribir la cabecera CNF (p cnf num_vars num_clauses)
    file << "p cnf " << num_var << " " << clausulas.size() << endl;

    // Escribir las cláusulas
    for (const string& clause : clausulas) {
        file << clause << endl;
    }

    file.close();  // No olvides cerrar el archivo después de escribir
    cout << "El archivo CNF ha sido guardado en: " << filename << endl;

    return 0;
}

