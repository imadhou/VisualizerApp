from app.handlers.auth_handler import LoginResource, RefreshTokenResource, RegisterResource
from app.handlers.user_handler import UsersResource
from app.handlers.model_handler import ModelResource
from flask import Blueprint
from flask_restful import Api

api_blueprint = Blueprint('api', __name__)
api = Api(api_blueprint)

api.add_resource(UsersResource, '/users/<user_id>')
api.add_resource(ModelResource, '/models', '/models/<model_name>')
api.add_resource(RegisterResource, '/auth/register')
api.add_resource(LoginResource, '/auth/login')
api.add_resource(RefreshTokenResource, '/auth/refresh')
