import time
import random
from multiprocessing import Pool, cpu_count

def generate_matrix(n):
    return [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]

def multiply_row(args):
    A_row, B = args
    n = len(B)
    result_row = []
    
    for j in range(n):
        total = 0
        for k in range(n):
            total += A_row[k] * B[k][j]
        result_row.append(total)
    
    return result_row

def parallel_multiply(A, B):
    with Pool(cpu_count()) as pool:
        result = pool.map(multiply_row, [(row, B) for row in A])
    return result

if __name__ == "__main__":
    n = 200
    A = generate_matrix(n)
    B = generate_matrix(n)

    start = time.time()
    C = parallel_multiply(A, B)
    end = time.time()

    print("Parallel Time:", end - start)