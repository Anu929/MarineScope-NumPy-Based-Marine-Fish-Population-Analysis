import numpy as np
def total_per_location(data):
    return np.sum(data, axis=1)
def total_per_species(data):
    return np.sum(data, axis=0)
def average_population(data):
    return np.mean(data)
def max_population(data):
    return np.max(data)
def min_population(data):
    return np.min(data)
def growth_10_percent(data):
    return data * 1.10  
def transpose_matrix(data):
    return data.T
def matrix_multiply(data):
    return np.dot(data.T, data)  
def find_high_tuna(data):
    return np.sum(data[:, 0] > 150)
def standard_deviation(data):
    return np.std(data)