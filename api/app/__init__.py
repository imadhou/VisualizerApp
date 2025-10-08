from flask import Flask, jsonify, request
from flask_marshmallow import Marshmallow
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, verify_jwt_in_request
from flask_injector import FlaskInjector
from flask_redis import FlaskRedis
from injector import Binder
from flask_cors import CORS
from jwt import ExpiredSignatureError


db = SQLAlchemy()
ma = Marshmallow()
jwt = JWTManager()
redis = FlaskRedis()
migrate = Migrate()

app = Flask(__name__)

def create_app(config_object):
    
    
    CORS(app, supports_credentials=True, 
         origins=["http://localhost:4200"], 
         allow_headers=["Content-Type", "Authorization"],
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"])  # Explicitly allow OPTIONS
    
    
    app.config.from_object(config_object)
    
    db.init_app(app)
    ma.init_app(app)
    jwt.init_app(app)
    redis.init_app(app)
    migrate.init_app(app, db)

    from app.handlers import api_blueprint
    app.register_blueprint(api_blueprint, url_prefix='/api/v1')

    FlaskInjector(app=app, modules=[configure])

    return app


@app.before_request
def check_jwt():
    if request.method == "OPTIONS":
        return 
    
    path = request.path
    if not request.endpoint or path.find("login") != -1 or path.find("register") != -1 or path.find("refresh") != -1:
        return 
    if 'Authorization' not in request.headers:
        return {
            "code": 1,
            "message": "Missing Authorization header"
        }, 401
    
    try:
        verify_jwt_in_request()
    except ExpiredSignatureError as ex:
        return {
            "code": 2,
            "message": "Token expired"
        }, 401
    except Exception as e:
        return {
            "code": 3,
            "message": "Invalid token"
        }, 401

def configure(binder: Binder):
    from app.repository import UserRepository, ModelRepository
    from app.services import ModelService, UserService

    binder.bind(SQLAlchemy, to=db)
    binder.bind(Marshmallow, to=ma)
    binder.bind(JWTManager, to=jwt)
    binder.bind(FlaskRedis, to=redis)
    
    binder.bind(ModelRepository, to=ModelRepository)
    binder.bind(UserRepository, to=UserRepository)

    binder.bind(ModelService, to=ModelService)
    binder.bind(UserService, to=UserService)
