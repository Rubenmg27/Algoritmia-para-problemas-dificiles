#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <sstream>
#include <cmath>
#include <random>

using namespace std;

// Una cláusula se define como un vector de k literales
struct Clausula {
    vector<int> literales; // x_i o ¬x_i
};

bool readCNF(const string& filename, int& n, int& m, vector<Clausula>& clauses, int k) {
    ifstream file(filename);
    if (!file.is_open()) {
        cerr << "No se pudo abrir el archivo." << endl;
        return false;
    }

    string line;
    
    while (getline(file, line)) {
        if (line[0] == 'c') {
            continue;
        }
        
        if (line.substr(0, 6) == "p cnf ") {
            stringstream ss(line.substr(6)); 
            ss >> n >> m;  
            break;  
        }
    }
    int i = 0; 
    while (getline(file, line)) {
        if (line[0] == 'c') {
            continue;
        }

        i++;

        stringstream ss(line);
        int literal;
        Clausula clause;
        
        while (ss >> literal) {
            if (literal == 0) {
                break;  
            }

            clause.literales.push_back(literal);  
        }

        if (clause.literales.size() > k ){
            cout << "La clausula " << i << " tiene mas de " << k << " variables." << endl;
            return false;
        }

        if (!clause.literales.empty()) {
            clauses.push_back(clause);  
        }
    }

    file.close();
    return true;
}

// Verifica si una cláusula es satisfecha por la asignación
bool esClausulaSatisfecha(const Clausula& clausula, const vector<bool>& asignaciones) {
    for (int literal : clausula.literales) {
        int var = abs(literal) - 1; // Variable asociada al literal
        if ((literal > 0 &&  asignaciones[var]) || (literal < 0 &&  !asignaciones[var])) return true; // La cláusula está satisfecha si algún literal es cierto
    }
    return false; // Ningún literal satisface la cláusula
}

// Encuentra una cláusula que no es satisfecha por la asignación
int encontrarClausulaNoSatisfecha(const vector<Clausula>& formula, const vector<bool>& asignaciones) {
    for (int i = 0; i < formula.size(); ++i) {
        if (!esClausulaSatisfecha(formula[i], asignaciones)) {
            return i; // Devuelve el índice de la cláusula que no es satisfecha
        }
    }
    return -1; // Todas las cláusulas son satisfechas
}

// Implementación del algoritmo de Schöning
bool schoning(const vector<Clausula>& formula, int n) {
    vector<bool> asignaciones(n);
    random_device rd;  
    unsigned int seed = rd();
    default_random_engine generator(seed);
    uniform_int_distribution<int> distribution(1, 100000000);

    // 1. Elegir una asignación aleatoria α de las n variables
    for (int i = 0; i < n; ++i) {
        asignaciones[i] = distribution(generator) % 2; // Asignación aleatoria true/false
    }

    // 2. Repeat
    for (int paso = 0; paso < 3 * n; ++paso) {
        // Verificar si la fórmula es satisfecha
        bool todasSatisfechas = true;
        for (const Clausula& clausula : formula) {
            if (!esClausulaSatisfecha(clausula, asignaciones)) {
                todasSatisfechas = false;
                break;
            }
        }

        if (todasSatisfechas) return true; // Satisfacción encontrada

        // 3. Elegir una cláusula Ci que α no hace cierta
        int indiceClausula = encontrarClausulaNoSatisfecha(formula, asignaciones);
        if (indiceClausula == -1) return true; // Por precaución

        // 4. Elegir aleatoriamente una variable xr de Ci y cambiar su valor
        const Clausula& clausulaNoCierta = formula[indiceClausula];
        int literalAleatorio = clausulaNoCierta.literales[distribution(generator) % clausulaNoCierta.literales.size()];
        int variable = abs(literalAleatorio) - 1; // Índice de la variable
        asignaciones[variable] = !asignaciones[variable]; // Cambiar el valor
    }

    return false; // No se encontró asignación satisfactoria
}


int main(int argc, char* argv[]){
    if (argc != 3) {
        cerr << "Uso: " << argv[0] << " <archivo_cnf> <k_size>" << endl;
        return 1;
    }

    int n,m;
    vector<Clausula> formula;
    vector<bool> asignments;
    int k = stoi(argv[2]);

    if (!readCNF(argv[1], n, m,formula, k)) {
        cerr << "Error al leer archivo cnf" <<endl;
        return 1;
    }

    clock_t start = clock();

    for(int i = 0 ; i < pow((2*k -2)/k,n); i++){
        if(schoning(formula,n)){
            cout << "Tiene solución" << endl;
            break;
        }
    }

    clock_t end = clock();

    double duration = static_cast<double>(end - start) / CLOCKS_PER_SEC * 1000;

    cout << "Tiempo en milisegundos: " << duration  << endl;

    return 0;
}