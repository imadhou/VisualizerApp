import numpy as np

def mse(label, activation):
        return np.mean((label - activation) ** 2)
    
def mse_derivative(activation, label):
    return 2 * (activation - label)

def cross_entropy(label, activation):
    epsilon = 1e-12  # To prevent log(0)
    label = np.clip(label, epsilon, 1.0 - epsilon)  # Clip predictions
    return -np.mean(label * np.log(activation))

def cross_entropy_derivative(activation, label):
    return activation - label