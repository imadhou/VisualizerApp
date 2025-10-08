from typing import cast
from flask_jwt_extended import get_jwt_identity
from flask_restful import Resource
from flask import request
from injector import inject
from marshmallow import ValidationError
from app.dtos import FullyConnectedDTO
from app.schemas import FullyConnectedSchema
from app.services import ModelService

class ModelResource(Resource):
    @inject
    def __init__(self, model_service: ModelService):
        self.model_service = model_service
        self.schema = FullyConnectedSchema()
        
    def post(self):
        try:
            user_id = get_jwt_identity()
            fully_connected_dto = cast(FullyConnectedDTO, self.schema.load(request.get_json()))
            created_model = self.model_service.create_model(user_id=int(str(user_id)), dto=fully_connected_dto)
            return {
                "code": 0,
                "message": "Model created successfully",
                "data": self.schema.dump(created_model)
            }, 201
        except ValidationError as err:
            return {"errors": err.messages}, 400
        except Exception as e:
            return {"errors": e.args}, 400
        
    def get(self, model_name):
        try:
            user_id = get_jwt_identity()
            loaded_model = self.model_service.get_model(user_id=int(str(user_id)), model_name=str(model_name))
            return {
                "code": "0",
                "message": "Model found",
                "data": self.schema.dump(loaded_model)
            }, 201
        except Exception as e:
            return {"errors": e.args}, 400
