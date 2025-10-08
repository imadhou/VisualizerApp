from dataclasses import dataclass
from typing import List
@dataclass
class DenseDTO:
    input_size: int
    output_size: int
    activation_function: str
    is_last: bool
    index: int
    weights: List
    biases: List
    
    
    @classmethod
    def from_layer(cls, dense_layer) -> 'DenseDTO':
        print(dense_layer)
        return cls(
            input_size=dense_layer.input_size,
            output_size=dense_layer.output_size,
            activation_function=dense_layer.activation_function,
            is_last=dense_layer.is_last,
            index=dense_layer.index,
            weights=dense_layer.weights.tolist(),
            biases=dense_layer.biases.tolist()
        )