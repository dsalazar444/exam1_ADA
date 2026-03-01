# MatrixMultiplier Project

This project multiplies user preference and movie-genre matrices using a recursive algorithm and saves the result to an Excel file.

## Requirements
- Python 3.x
- pandas
- numpy

## How to Run
1. Make sure you have the required libraries installed:
   ```bash
   pip install pandas numpy
   ```
2. Place your Excel file (with sheets 'u_matrix' and 'g_matrix') in the project folder. We give a default file named 'movies_system.xlsx'
3. Run the program:
   ```bash
   python Main.py
   ```
4. The result will be saved as `r_matrix.xlsx` in the same folder.

## Notes
- The main script is `Main.py`.
- The matrix multiplication logic is in `MatrixMultiplier.py`.
- Input Excel file should be named `movies_system.xlsx` or adjust the filename in the code.
