from marshmallow import Schema, fields, post_load
from app.dtos import FullyConnectedDTO
from app.schemas import DenseSchema


class FullyConnectedSchema(Schema):
    name = fields.Str(required=True)
    layers = fields.List(fields.Nested(DenseSchema), requied=True)
    
    loss_function = fields.Str(required=False, default="mse", data_key="lossFunction")
    
    @post_load
    def returnDTO(self, data, **kwargs):
        return FullyConnectedDTO(**data)