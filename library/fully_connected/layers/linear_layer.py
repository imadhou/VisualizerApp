from typing import Literal
import numpy as np
from helpers.activation_functions import relu, relu_derivative, sigmoid, sigmoid_derivative
from helpers.loss_functions import mse, cross_entropy, mse_derivative, cross_entropy_derivative


class LinearLayer:
    def __init__(self, input_size: int, output_size: int, isFirst: bool=False, isLast: bool=False, activation_function: Literal["relu", "sigmoid"] = "sigmoid") -> None:
        self.input_size = input_size
        self.output_size = output_size
        self.isFirst = isFirst
        self.isLast = isLast
        self.activation_function = activation_function
        
        if self.activation_function == "relu":
            self.weights = np.random.randn(self.input_size, self.output_size) * np.sqrt(2. / self.input_size) # He Initialization
        else:
            self.weights = np.random.randn(self.input_size, self.output_size) * np.sqrt(1. / self.input_size) # Xavier Initialization

        self.biases = np.zeros(self.output_size)
    
    # activation function for the layer
    def activate(self, input):
        self.input = input
        self.z = np.dot(self.weights.T, input) + self.biases
        if(self.activation_function == "relu"):
            self.activation = relu(self.z)
        else:
            self.activation = sigmoid(self.z)
        return self.activation


    def compute_gradient(self, next_layer, previous_layer_activation, label, loss_function):
        if self.isLast:
            # For the last layer, compute dz based on the loss derivative
            if loss_function == "mse":
                self.dz = mse_derivative(self.activation, label)
            else:
                self.dz = cross_entropy_derivative(self.activation, label)

        else:
            # For the hidden layers, backpropagate the gradient from the next layer
            self.dz = np.dot(next_layer.weights, next_layer.dz)
            if self.activation_function == "relu":
                self.dz = self.dz * relu_derivative(self.z)
            else:
                self.dz = self.dz * sigmoid_derivative(self.activation)

        # Compute weight gradient using the outer product of dz and previous_layer_activation
        self.dw = np.outer(previous_layer_activation.T, self.dz)
        self.db = self.dz 

    def update_weights(self, learning_rate):
        self.weights -= learning_rate *  self.dw
        self.biases -= learning_rate * self.db
