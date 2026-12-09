import numpy as np

def make_table(rows, cols):
    # Создает матрицу заданного размера (заполненную нулями)
    # Если по заданию нужны числа по порядку, замените строку на:
    # return np.arange(rows * cols).reshape(rows, cols).tolist()
    return np.zeros((rows, cols), dtype=int).tolist()

def rectangle(matrix, r_start, r_end, c_start, c_end):
    arr = np.array(matrix)
    return arr[r_start:r_end, c_start:c_end].tolist()

def replace_rectangle(matrix, r_start, r_end, c_start, c_end, value):
    arr = np.array(matrix).copy()
    arr[r_start:r_end, c_start:c_end] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    arr_m = np.array(matrix)
    arr_v = np.array(vector)
    return np.dot(arr_m, arr_v).tolist()

def matrix_multiply(matrix1, matrix2):
    arr1 = np.array(matrix1)
    arr2 = np.array(matrix2)
    return np.dot(arr1, arr2).tolist()

def transpose_matrix(matrix):
    arr = np.array(matrix)
    return arr.T.tolist()

def solve_system(A, b):
    arr_A = np.array(A)
    arr_b = np.array(b)
    return np.linalg.solve(arr_A, arr_b).tolist()

def tensor_channel_mean(tensor):
    arr = np.array(tensor)
    # axis=-1 означает усреднение по последнему измерению 
    # (например, по пикселям в каждой строке)
    return np.mean(arr, axis=-1).tolist()

def point_distance(p1, p2):
    arr1 = np.array(p1)
    arr2 = np.array(p2)
    return float(np.linalg.norm(arr1 - arr2))
