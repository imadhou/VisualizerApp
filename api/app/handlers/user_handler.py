from flask_restful import Resource
from injector import inject
from app.schemas import UserSchema
from app.services import UserService

class UsersResource(Resource):
    @inject
    def __init__(self, user_service: UserService):
        self.user_service = user_service
        self.schema = UserSchema()
        
    def get(self, user_id):
        try:
            loaded_user = self.user_service.get_user_by_id(user_id)
            return {
                "code": 0,
                "message": "User found",
                "data": self.schema.dump(loaded_user)
            }, 201
        except Exception as e:
            return {"errors": e.args}, 400