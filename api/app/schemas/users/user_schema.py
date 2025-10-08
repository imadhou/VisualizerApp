
from marshmallow import Schema, fields, post_load
from app.dtos import UserDTO


class UserSchema(Schema):
    email = fields.Str(required=True, data_key="email")
    password = fields.Str(required=True, data_key="password")
    id = fields.Int(required=False, data_key="id")
        
    @post_load
    def returnDTO(self, data, **kwargs):
        data['id'] = data.get('id', 0)
        return UserDTO(**data)