import pickle
from typing import cast
from injector import inject
from marshmallow import ValidationError
from flask_redis import FlaskRedis
from app.dtos import FullyConnectedDTO


class ModelRepository:
    @inject
    def __init__(self, redis_client: FlaskRedis):
        self.redis_client = redis_client

    def save(self, user_id: int, model_data: FullyConnectedDTO) -> FullyConnectedDTO:
        try:
            serialized_model = pickle.dumps(model_data)
            self.redis_client.set(str(user_id) + ':' + model_data.name, serialized_model)
            return model_data
        except ValidationError as err:
            raise Exception(f"Error serializing model: {err.messages}")

    def load(self, user_id: int, model_name: str) -> FullyConnectedDTO:
        stored_model = self.redis_client.get(str(user_id) + ':' + model_name)
        if stored_model:
            try:
                loaded_model = pickle.loads(stored_model)
                return loaded_model
            except pickle.UnpicklingError as err:
                raise Exception(f"Error deserializing model: {err}")
        else:
            raise Exception("No model found in Redis")

    def exists(self, user_id: int, model_name: str) -> bool:
        return self.redis_client.exists(str(user_id) + ':' + model_name)
