from typing import cast
from flask import request
from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request
from flask_restful import Resource
from injector import inject
from marshmallow import ValidationError
from app.dtos import UserDTO
from app.schemas import UserSchema
from app.services import UserService


class RegisterResource(Resource):
    @inject
    def __init__(self, user_service: UserService):
        self.user_service = user_service
        self.schema = UserSchema()

    def post(self):
        try:
            user_dto = cast(UserDTO, self.schema.load(request.get_json()))
            user = self.user_service.create_user(dto=user_dto)
            access_token, refresh_token = self.user_service.create_access_and_refresh_token(user.id)
            return {
                "code": 0,
                "message": "User created successfully",
                "data": {
                    "accessToken": access_token, 
                    "refreshToken": refresh_token
                    }
            }, 201
        except ValidationError as err:
            return {
                "code": 1,
                "errors": err.messages
                }, 400
        except Exception as e:
            print("ffff", e)
            return {
                "code": 2,
                "errors": e.args
                }, 400

class LoginResource(Resource):
    @inject
    def __init__(self, user_service: UserService):
        self.user_service = user_service

    def post(self):
        try:
            data = request.get_json()
            email = data.get('email')
            password = data.get('password')
            user = self.user_service.authenticate_user(email, password)
            if user:
                    access_token, refresh_token = self.user_service.create_access_and_refresh_token(user.id)
                    return {
                        "code": 0,
                        "message": "User created successfully",
                        "data": {
                            "accessToken": access_token, 
                            "refreshToken": refresh_token
                            }
                    }, 201            
            else:
                return {"message": "Invalid credentials"}, 401
        except Exception as e:
            return {"message": "Invalid credentials"}, 401
        

class RefreshTokenResource(Resource):
    @inject
    def __init__(self, user_service: UserService):
        self.user_service = user_service

    def get(self):
        try:
            verify_jwt_in_request(refresh=True)
            user_id = get_jwt_identity() 
            access_token = self.user_service.create_access_token(user_id)
            return {
                    "code": 0,
                    "message": "Token refreshed",
                    "data": {
                        "accessToken": access_token
                    }
                }, 201
        except Exception as e:
            return {
                "code": 4,
                "message": "Invalid refresh token"
            }, 201

