from tkinter import N
from typing import Literal, Optional, Self
import numpy as np
from nnlib.helpers.activation_functions import relu, relu_derivative, sigmoid, sigmoid_derivative
from nnlib.helpers.loss_functions import mse, cross_entropy, mse_derivative, cross_entropy_derivative


class DenseLayer:
    def __init__(self, input_size: int, output_size: int, index: int, is_last: bool=False, activation_function: str = "sigmoid") -> None:
        
        if input_size <= 0:
            raise ValueError(f"Invalid input_size: {input_size}. It must be a positive integer.")
        if output_size <= 0:
            raise ValueError(f"Invalid input_size: {input_size}. It must be a positive integer.")
        if activation_function not in ["relu", "sigmoid"]:
            raise ValueError(f"Invalid activation_function: {activation_function}. It must be either 'relu' or 'sigmoid'.")

        
        self.input_size = input_size
        self.output_size = output_size
        self.is_last = is_last
        self.activation_function = activation_function
        self.index = index
        
        if self.activation_function == "relu":
            self.weights = np.random.randn(self.input_size, self.output_size) * np.sqrt(2. / self.input_size) # He Initialization
        else:
            self.weights = np.random.randn(self.input_size, self.output_size) * np.sqrt(1. / self.input_size) # Xavier Initialization

        self.biases = np.zeros(self.output_size)
    
    # activation function for the layer
    def activate(self, input: np.ndarray):
        
        if input.shape[0] != self.input_size:
            raise ValueError(f"Input shape {input.shape} does not match expected shape ({self.input_size},).")
        
        self.input = input
        self.z = np.dot(self.weights.T, input) + self.biases
        if(self.activation_function == "relu"):
            self.activation = relu(self.z)
        else:
            self.activation = sigmoid(self.z)
        return self.activation


    def compute_gradient(self, next_layer: Optional[Self], previous_layer_activation: np.ndarray, label: np.ndarray, loss_function: str):
        if self.is_last:
            # For the last layer, compute dz based on the loss derivative
            if loss_function == "mse":
                self.dz = mse_derivative(self.activation, label)
            elif loss_function == "cross-entropy":
                self.dz = cross_entropy_derivative(self.activation, label)
            else:
                raise ValueError(f"Invalid loss function: {loss_function}")

        else:
            if next_layer is not None:
                # For the hidden layers, backpropagate the gradient from the next layer
                self.dz = np.dot(next_layer.weights, next_layer.dz)
                if self.activation_function == "relu":
                    self.dz = self.dz * relu_derivative(self.z)
                else:
                    self.dz = self.dz * sigmoid_derivative(self.activation)

            else:
                raise ValueError("next_layer should not be None for non-last layers.")


        # Compute weight gradient using the outer product of dz and previous_layer_activation
        self.dw = np.outer(previous_layer_activation.T, self.dz)
        self.db = self.dz
        
        return self.dz, self.dw, self.db

    def update_weights(self, learning_rate):
        self.weights -= learning_rate *  self.dw
        self.biases -= learning_rate * self.db
