from dataclasses import dataclass
from typing import List

from app.dtos.layers.denseDTO import DenseDTO


@dataclass
class FullyConnectedDTO:
    name: str
    layers: List[DenseDTO]
    loss_function: str
    
    @classmethod
    def from_model(cls, fully_connected) -> 'FullyConnectedDTO':
        layers_dto = [DenseDTO.from_layer(layer) for layer in fully_connected.layers]
        
        return cls(
            name="",
            layers=layers_dto,
            loss_function=fully_connected.loss_function
        )