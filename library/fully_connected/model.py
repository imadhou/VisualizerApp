from typing import List, Literal
import numpy as np
from cnn.helpers.loss_functions import cross_entropy, mse
from layers.linear_layer import LinearLayer


class Model:
    def __init__(self, layers: List[LinearLayer],  loss_function: Literal["mse", "cross-entropy"]="mse") -> None:
        self.layers = layers    
        self.loss_function = loss_function    

    def feed_forward(self, data):
        input = data
        for i in range(0, len(self.layers)):
            layer = self.layers[i]
            layer.activate(input)
            input = layer.activation
        return input
    

    def compute_loss(self, activation, label):
        loss = 0
        if self.loss_function == "mse":
            loss = mse(label, activation)
        else:
            loss = cross_entropy(label, activation)
        last_layer = self.layers[len(self.layers) - 1]
        is_correct = np.argmax(last_layer.activation) == np.argmax(label)
        return(loss, is_correct)



    def backpropagate(self, data, learning_rate, label):
        for i in range(len(self.layers) - 1, -1, -1):
            layer = self.layers[i]
            previous_layer_activation = self.layers[i - 1].activation if i > 0 else data
            next_layer = self.layers[i+1] if i < len(self.layers) - 1 else None
            layer.compute_gradient(next_layer, previous_layer_activation, label, self.loss_function)

        for i in range(len(self.layers) - 1, -1, -1):
            layer = self.layers[i]
            layer.update_weights(learning_rate)
            
    
    def fit(self, x, y, epochs, learning_rate):    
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

                self.backpropagate(_x[i], learning_rate, _y[i])

            print('corrects', _nr_correct, "/", len(x))
            print('Epoch: ', epoch, ' Acc: ', round((_nr_correct / len(_x))*100, 2))

    def predict(self, x):
        self.feed_forward(x)
        activation = self.layers[len(self.layers)-1].activation
        return np.argmax(activation)
                