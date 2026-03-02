import time
import random

# Membuat matriks acak
def generate_matrix(n):
    return [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]

# Perkalian matriks biasa
def multiply_matrix(A, B):
    n = len(A)
    result = [[0]*n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += A[i][k] * B[k][j]
    
    return result

n = 200  # ukuran matrix
A = generate_matrix(n)
B = generate_matrix(n)

start = time.time()
C = multiply_matrix(A, B)
end = time.time()

print("Sequential Time:", end - start)