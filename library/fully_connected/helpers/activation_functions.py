import numpy as np

def clip(z, min_value, max_value):
    return np.clip(z, min_value, max_value)

def sigmoid(z, clip_result=False):
    result =  1 / (1 + np.exp(-z))
    return result if not clip_result else clip(result, 0.01, 0.99)

def sigmoid_derivative(I, clip_result=False):
    result =  I * (1 - I)
    return result if not clip_result else clip(result, 0.01, 0.99)


def relu(z, clip_result=False):
    result =  np.maximum(0, z)
    return result if not clip_result else clip(result, 0.01, 0.99)

def relu_derivative(z, clip_result=False):
    result =  np.where(z > 0, 1, 0)
    return result if not clip_result else clip(result, 0.01, 0.99)