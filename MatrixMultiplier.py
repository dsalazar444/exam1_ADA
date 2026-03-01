import pandas as pd
import numpy as np

class MatrixMultiplier:
    u_matrix: np.ndarray # User preferences for 5 genres
    r_matrix: np.ndarray # Movie-genre matching for 50 movies
    g_matrix: np.ndarray # User affinity to 50 movies

    # Initializes the MatrixMultiplier with user and movie matrices, checking if multiplication is possible.
    def __init__(self,  u: np.ndarray, g: np.ndarray) -> None:
        # Check if matrices can be multiplied (n == n2)
        if u.shape[1] != g.shape[0]:
            raise ValueError(
                f"No se pueden multiplicar: {u.shape} y {g.shape}"
            )

        self.u_matrix = u
        self.g_matrix = g
    
    # Pads input matrices to the next power of two, returning padded matrices and original dimensions.
    @staticmethod
    def pad_matrices(u: np.ndarray, g: np.ndarray) -> tuple:
        m: int; n: int; n2: int; p: int; size: int
        u_padded: np.ndarray; g_padded: np.ndarray

        m, n = u.shape
        n2, p = g.shape

        # n and n2 must be equal for multiplication
        size = MatrixMultiplier.next_power_of_two(max(m, n, p))

        # Create zero matrices
        u_padded = np.zeros((size, size))
        g_padded = np.zeros((size, size))

        # Insert original matrices at the start
        u_padded[:m, :n] = u
        g_padded[:n2, :p] = g

        return (u_padded, g_padded, m, p)

    # Returns the next power of two greater than or equal to n.
    @staticmethod
    def next_power_of_two(n: int) -> int:
        return 1 if n == 0 else 2**(n - 1).bit_length()
   
    # Multiplies matrices recursively and saves the result to Excel, cropping to original size.
    def recursive_multiplication(self) -> None:
        u_pad, g_pad, m, p = MatrixMultiplier.pad_matrices(self.u_matrix, self.g_matrix)

        result_pad = MatrixMultiplier._recursive_multiplication(u_pad, g_pad)

        # Crop result to original size
        self.r_matrix = result_pad[:m, :p]
        
        # Save result to Excel
        self.save_result_to_excel()
        
    # Recursively splits matrices into quadrants, multiplies, and combines results to form the final matrix.
    @staticmethod
    def _recursive_multiplication(u:np.ndarray, g:np.ndarray) -> np.ndarray:
        u11: np.ndarray; u12: np.ndarray; u21: np.ndarray; u22: np.ndarray 
        g11: np.ndarray; g12: np.ndarray; g21: np.ndarray; g22: np.ndarray
        c11: np.ndarray; c12: np.ndarray; c21: np.ndarray; c22: np.ndarray
        top_row: np.ndarray; bottom_row: np.ndarray
        u_shape: tuple = u.shape
        g_shape: tuple = g.shape

        if all(x <=2 for x in u_shape+g_shape):
            return MatrixMultiplier.multiplication(u, g)
        
        # Split matrices into 4 parts
        u11, u12, u21, u22 = MatrixMultiplier.split_matrix(u, u_shape)
        g11, g12, g21, g22 = MatrixMultiplier.split_matrix(g, g_shape)

        # Apply recursion and combine results
        c11 = MatrixMultiplier._recursive_multiplication(u11, g11) + MatrixMultiplier._recursive_multiplication(u12, g21)
        c12 = MatrixMultiplier._recursive_multiplication(u11, g12) + MatrixMultiplier._recursive_multiplication(u12, g22)
        c21 = MatrixMultiplier._recursive_multiplication(u21, g11) + MatrixMultiplier._recursive_multiplication(u22, g21)
        c22 = MatrixMultiplier._recursive_multiplication(u21, g12) + MatrixMultiplier._recursive_multiplication(u22, g22)
        
        # Build top and bottom rows
        top_row = np.hstack((c11, c12)) 
        bottom_row = np.hstack((c21, c22))

        # Stack rows vertically
        return np.vstack((top_row, bottom_row))

    # Performs standard matrix multiplication using NumPy.
    @staticmethod
    def multiplication(u:np.ndarray, g:np.ndarray) -> np.ndarray:
        return u @ g

    # Splits a matrix into four quadrants for recursive multiplication.
    @staticmethod
    def split_matrix(v:np.ndarray, v_shape: tuple) -> tuple:
        m: int; n: int 
        mid_m: int; mid_n: int
        v11: np.ndarray; v12: np.ndarray; v21: np.ndarray; v22: np.ndarray 

        m, n = v_shape
        mid_m = m // 2
        mid_n = n // 2

        # Get each matrix quarter
        v11 = v[:mid_m, :mid_n]
        v12 = v[:mid_m, mid_n:]
        v21 = v[mid_m:, :mid_n]
        v22 = v[mid_m:, mid_n:]
        
        return (v11, v12, v21, v22)
    
    # Saves the resulting matrix to an Excel file.
    def save_result_to_excel(self) -> None:
        df: DataFrame
        df = pd.DataFrame(self.r_matrix)
        df.to_excel('./r_matrix.xlsx', index=False, header=False)
