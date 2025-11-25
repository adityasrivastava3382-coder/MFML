import numpy as np

def gram_schmidt(V):
    (n, m) = V.shape
    U = np.zeros((n, m))
    for j in range(m):
        U[:, j] = V[:, j]
        for i in range(j):
            proj = np.dot(U[:, i], V[:, j]) / np.dot(U[:, i], U[:, i]) * U[:, i]
            U[:, j] -= proj
    return U


m = int(input("Enter number of vectors: "))


n = int(input("Enter dimension of each vector: "))

print("Enter the matrix column by column (each vector on a new line):")

V = []
for i in range(m):
    col = list(map(float, input(f"Vector {i+1}: ").split()))
    while len(col) != n:
        print(f"❌ Please enter exactly {n} values!")
        col = list(map(float, input(f"Vector {i+1}: ").split()))
    V.append(col)

V = np.array(V).T
U = gram_schmidt(V)

print("\n🔹 Original Matrix V:")
print(V)
print("\n🔹 Orthogonalized Matrix U:")
print(U)