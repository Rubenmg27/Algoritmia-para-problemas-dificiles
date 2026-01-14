#include <iostream>
#include <ctime>
#include <vector>
#include <string>
#include <fstream>
#include <sstream>
#include <cmath>
using namespace std;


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



// Checks whether it will be 
// legal to assign num to the
// given row, col
bool isSafe(vector<vector<int>>& grid, int row, 
                       int col, int num)
{
    int size = grid.size();
    int subgrid_size = static_cast<int>(sqrt(size));
    // Check if we find the same num 
    // in the similar row , we
    // return false
    for (int x = 0; x <= size-1; x++)
        if (grid[row][x] == num)
            return false;

    // Check if we find the same num in 
    // the similar column , we
    // return false
    for (int x = 0; x <= size-1; x++)
        if (grid[x][col] == num)
            return false;

    // Check if we find the same num in 
    // the particular 3*3 matrix,
    // we return false
    int startRow = row - row % subgrid_size, 
            startCol = col - col % subgrid_size;
  
    for (int i = 0; i < subgrid_size; i++)
        for (int j = 0; j < subgrid_size; j++)
            if (grid[i + startRow][j + 
                            startCol] == num)
                return false;

    return true;
}

/* Takes a partially filled-in grid and attempts
to assign values to all unassigned locations in
such a way to meet the requirements for
Sudoku solution (non-duplication across rows,
columns, and boxes) */
bool solveSudoku(vector<vector<int>>& grid, int row, int col)
{

    int size = grid.size();
    // Check if we have reached the 8th 
    // row and 9th column (0
    // indexed matrix) , we are 
    // returning true to avoid
    // further backtracking
    if (row == size - 1 && col == size)
        return true;

    // Check if column value  becomes 9 , 
    // we move to next row and
    //  column start from 0
    if (col == size) {
        row++;
        col = 0;
    }
  
    // Check if the current position of 
    // the grid already contains
    // value >0, we iterate for next column
    if (grid[row][col] > 0)
        return solveSudoku(grid, row, col + 1);

    for (int num = 1; num <= size; num++) 
    {
        
        // Check if it is safe to place 
        // the num (1-9)  in the
        // given row ,col  ->we 
        // move to next column
        if (isSafe(grid, row, col, num)) 
        {
            
           /* Assigning the num in 
              the current (row,col)
              position of the grid
              and assuming our assigned 
              num in the position
              is correct     */
            grid[row][col] = num;
          
            //  Checking for next possibility with next
            //  column
            if (solveSudoku(grid, row, col + 1))
                return true;
        }
      
        // Removing the assigned num , 
        // since our assumption
        // was wrong , and we go for 
        // next assumption with
        // diff num value
        grid[row][col] = 0;
    }
    return false;
}

// Driver Code
int main()
{
    // 0 means unassigned cells
    /*int grid[N][N] = { { 3, 0, 6, 5, 0, 8, 4, 0, 0 },
                       { 5, 2, 0, 0, 0, 0, 0, 0, 0 },
                       { 0, 8, 7, 0, 0, 0, 0, 3, 1 },
                       { 0, 0, 3, 0, 1, 0, 0, 8, 0 },
                       { 9, 0, 0, 8, 6, 3, 0, 0, 5 },
                       { 0, 5, 0, 0, 9, 0, 6, 0, 0 },
                       { 1, 3, 0, 0, 0, 0, 2, 5, 0 },
                       { 0, 0, 0, 0, 0, 0, 0, 7, 4 },
                       { 0, 0, 5, 2, 0, 6, 3, 0, 0 } };
    */
    vector<string> sudoku_files_P3_6 = {
        "./pruebas/sudoku4x4.txt",
        "./pruebas/sudoku9x9.txt",
        "./pruebas/sudoku16x16.txt",
        "./pruebas/sudoku25x25.txt",
    };
    vector<string> sudoku_files_P3_7 = {
        "./pruebas/sudoku9x9_20.txt",
        "./pruebas/sudoku9x9_40.txt",
        "./pruebas/sudoku9x9_60.txt",
        "./pruebas/sudoku9x9_81.txt",
    };

    // Print the file names to verify
    for (const auto& filename : sudoku_files_P3_6) {
        vector<vector<int>> board;
        int size;
        clock_t start = clock();
        if (read_sudoku_from_file(filename, board, size)) {
            
            //return 1; // Exit if the file cannot be read
        }
        else{
            cerr << "No se puede leer " << filename << endl;
            return -1;
        }
        //cin >> size;
        
        bool solved = solveSudoku(board, 0, 0);
        clock_t end = clock();
        cout << "Tamaño es: " << size << "x"  << size << " siendo el fichero" << filename << endl;; 
        if (!solved){
            cout << "no solution  exists " << endl;
        }

        double duration = static_cast<double>(end - start) / CLOCKS_PER_SEC * 1000;
        cout << filename << " con tiempo " << duration << endl;
    }
    
    return 0;
    // This is code is contributed by Pradeep Mondal P
}
