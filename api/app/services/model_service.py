from injector import inject
from app.repository import ModelRepository
from app.dtos import FullyConnectedDTO
from app.schemas import FullyConnectedSchema
from nnlib.layers import DenseLayer
from nnlib.models import FullyConnected
class ModelService:
    @inject
    def __init__(self, model_repository: ModelRepository):
        self.model_repository = model_repository
        self.schema = FullyConnectedSchema()

    def create_model(self, user_id: int, dto: FullyConnectedDTO) -> FullyConnectedDTO:
        layers = []        
        for i in range (0, len(dto.layers)):
            layer_dto = dto.layers[i]
            layer = DenseLayer(input_size=layer_dto.input_size, 
                               output_size=layer_dto.output_size, 
                               index=i, 
                               is_last= i == len(dto.layers) - 1,
                               activation_function=layer_dto.activation_function)
            layers.append(layer)
        model = FullyConnected(layers=layers, loss_function=dto.loss_function)
        model_data = FullyConnectedDTO.from_model(model)
        model_data.name = dto.name
        return self.model_repository.save(user_id=user_id, model_data=model_data)

    def get_model(self, user_id: int, model_name: str) -> FullyConnectedDTO:
        return self.model_repository.load(user_id=user_id, model_name=model_name,)

    def model_exists(self, user_id: int, model_name: str) -> bool:
        return self.model_repository.exists(user_id=user_id, model_name=model_name)
