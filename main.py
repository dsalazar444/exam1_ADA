import pandas as pd
import numpy as np
# From archive import class
from MatrixMultiplier import MatrixMultiplier

# Loads user and movie matrices from an Excel file.
def load_matrices(url: str):
    try: 
        excel: pd.ExcelFile
        u: np.ndarray; g: np.ndarray

        excel = pd.ExcelFile(url)
        u = pd.read_excel(excel, header=None, sheet_name='u_matrix').to_numpy()
        g = pd.read_excel(excel, header=None, sheet_name='g_matrix').to_numpy()

        return u, g
    except Exception as e:
        print(f"Error al cargar matrices: {e}")
        return None, None

def main():
    # Loads matrices and computes user-movie affinities, saving the result to Excel.
    u_matrix: np.ndarray; g_matrix: np.ndarray; r_matrix: np.ndarray
    matrix_mult: MatrixMultiplier

    # Load matrices
    u_matrix, g_matrix = load_matrices('./sistema_peliculas.xlsx')

    # Create object
    matrix_mult= MatrixMultiplier(u_matrix, g_matrix)

    # Apply multiplication function
    matrix_mult.recursive_multiplication()

    # Show result
    print(f"Matriz resultante calculada con éxito, visualicela en ruta './r_matrix.xlsx': ")

if __name__ == "__main__":
    main()