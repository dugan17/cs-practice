import numpy as np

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
    return np.mean(arr, axis=0).tolist()

def point_distance(p1, p2):
    arr1 = np.array(p1)
    arr2 = np.array(p2)
    return float(np.linalg.norm(arr1 - arr2))

