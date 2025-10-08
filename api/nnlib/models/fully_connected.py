from typing import List, Literal
import numpy as np
from nnlib.helpers.loss_functions import cross_entropy, mse
from nnlib.layers.dense_layer import DenseLayer


class FullyConnected:
    def __init__(self, layers: List[DenseLayer],  loss_function: str="mse") -> None:
        self.layers = layers    
        self.loss_function = loss_function    
    
    def feed_forward(self, data: np.ndarray):
        input = data
        for i in range(0, len(self.layers)):
            layer = self.layers[i]
            layer.activate(input)
            input = layer.activation
        return input
    
    def compute_loss(self, activation: np.ndarray, label: np.ndarray):
        loss = 0
        if self.loss_function == "mse":
            loss = mse(label, activation)
        elif self.loss_function == "cross-entropy":
            loss = cross_entropy(label, activation)
        else:
            raise ValueError(f"Invalid loss function: {self.loss_function}")

        last_layer = self.layers[len(self.layers) - 1]
        is_correct = np.argmax(last_layer.activation) == np.argmax(label)
        return(loss, is_correct)
    
    def backpropagate(self, data: np.ndarray, label: np.ndarray):
        for i in range(len(self.layers) - 1, -1, -1):
            layer = self.layers[i]
            previous_layer_activation = self.layers[i - 1].activation if i > 0 else data
            next_layer = self.layers[i+1] if i < len(self.layers) - 1 else None
            layer.compute_gradient(next_layer, previous_layer_activation, label, self.loss_function)
            
    def update(self, learning_rate: float):
        for i in range(len(self.layers) - 1, -1, -1):
            layer = self.layers[i]
            layer.update_weights(learning_rate)
            
    def fit(self, x: np.ndarray, y: np.ndarray, epochs: int, learning_rate: float):    
        for epoch in range(0, epochs):
            _nr_correct = 0
            _total_loss = 0
            indices = np.random.permutation(len(x))
            _x = x[indices]
            _y = y[indices]

            for i in range(0, len(x)):
                activation = self.feed_forward(_x[i])
                loss, is_correct = self.compute_loss(activation, _y[i])  # Compute loss
                _nr_correct += is_correct
                _total_loss += loss

                self.backpropagate(_x[i], _y[i])
                self.update(learning_rate)

            print('corrects', _nr_correct, "/", len(x))
            print('Epoch: ', epoch, ' Acc: ', round((_nr_correct / len(_x))*100, 2))

    def predict(self, x: np.ndarray):
        self.feed_forward(x)
        activation = self.layers[len(self.layers)-1].activation
        return np.argmax(activation)
            
    
    def feed_forward_layer(self, data: np.ndarray, layer_index: int):
        layer = self.layers[layer_index]
        layer.activate(data)
        return layer.z, layer.activation
    
    def backpropagate_layer(self, data: np.ndarray, label: np.ndarray, layer_index: int):
        layer = self.layers[layer_index]
        previous_layer_activation = self.layers[layer_index - 1].activation if layer_index > 0 else data
        next_layer = self.layers[layer_index + 1] if layer.is_last == False else None
        return layer.compute_gradient(next_layer, previous_layer_activation, label, self.loss_function)

    def fit_steps(self, x: np.ndarray, y: np.ndarray, learning_rate: float, steps: int):
        for i in range(0, steps):
            activation = self.feed_forward(x[i])
            loss, is_correct = self.compute_loss(activation, y[i])
            self.backpropagate(x[i], y[i])
            self.update(learning_rate)
                
                