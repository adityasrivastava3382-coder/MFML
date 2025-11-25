def gaussian_elimination(A, b):
    n = len(b)

    for i in range(n):
        A[i] += [b[i]]


    for i in range(n):
        if A[i][i] == 0:
            for j in range(i+1, n):
                if A[j][i] != 0:
                    A[i], A[j] = A[j], A[i]
                    break
        for j in range(i+1, n):
            ratio = A[j][i] / A[i][i]
            for k in range(i, n+1):
                A[j][k] -= ratio * A[i][k]


    x = [0] * n
    for i in range(n-1, -1, -1):
        x[i] = A[i][n] / A[i][i]
        for j in range(i-1, -1, -1):
            A[j][n] -= A[j][i] * x[i]

    return x


n = int(input("Enter number of variables: "))
print("Enter each row of augmented matrix (space separated):")

A = []
b = []

for i in range(n):
    row = input(f"Row {i+1}: ").split()
    while len(row) != n+1:
        print(f"Incorrect number of values! Enter exactly {n+1} numbers.")
        row = input(f"Row {i+1}: ").split()
    row = list(map(float, row))
    A.append(row[:-1])
    b.append(row[-1])

solution = gaussian_elimination(A, b)

print("\nSolution:")
for i, val in enumerate(solution):
    print(f"x{i+1} = {val}")