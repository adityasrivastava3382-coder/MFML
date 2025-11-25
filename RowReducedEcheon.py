def rref(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    r = 0 
    
    for c in range(cols):
        pivot = None
        for i in range(r, rows):
            if matrix[i][c] != 0:
                pivot = i
                break
        

        if pivot is None:
            continue
        
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        

        pivot_val = matrix[r][c]
        matrix[r] = [m / pivot_val for m in matrix[r]]
        

        for i in range(rows):
            if i != r:
                factor = matrix[i][c]
                matrix[i] = [m_i - factor * m_r for m_i, m_r in zip(matrix[i], matrix[r])]
        

        r += 1
    
    return matrix

n = int(input("Enter number of rows: "))
m = int(input("Enter number of columns: "))
print("Enter the matrix row by row (space separated):")

A = []
for i in range(n):
    row = list(map(float, input(f"Row {i+1}: ").split()))
    A.append(row)

rref_matrix = rref(A)

print("\nRREF of the matrix is:")
for row in rref_matrix:
    print(row)