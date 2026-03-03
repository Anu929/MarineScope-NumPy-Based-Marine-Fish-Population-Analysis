import numpy as np
def get_data():
    np.random.seed(42)  
    tuna = np.random.randint(50, 201, 100)
    salmon = np.random.randint(30, 151, 100)
    sardine = np.random.randint(20, 121, 100)
    data = np.column_stack((tuna, salmon, sardine))
    return data