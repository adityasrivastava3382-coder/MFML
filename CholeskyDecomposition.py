#Cholesky decomposition
import math

def cholesky_decomposition(A, n):
    L = [[0.0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(i+1):
            sum_val = sum(L[i][k] * L[j][k] for k in range(j))

            if i == j:
                L[i][j] = math.sqrt(A[i][i] - sum_val)
            else:   
                L[i][j] = (A[i][j] - sum_val) / L[j][j]

    return L

n = int(input("Enter matrix size N (NxN): "))
print("Enter the matrix row by row (space separated):")

A = []
for i in range(n):
    row = list(map(float, input(f"Row {i+1}: ").split()))
    while len(row) != n:
        print(f"Please enter exactly {n} values!")
        row = list(map(float, input(f"Row {i+1}: ").split()))
    A.append(row)

L = cholesky_decomposition(A, n)

print("\nCholesky Lower Triangular Matrix L:")
for row in L:
    print(["{:.4f}".format(val) for val in row])

print("\nVerification (L * L^T):")
LLT = [[sum(L[i][k]*L[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
for row in LLT:
    print(["{:.4f}".format(val) for val in row])