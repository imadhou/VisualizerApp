from flask_jwt_extended import create_access_token, create_refresh_token
from injector import inject
from app.dtos import UserDTO
from app.schemas import UserSchema
from app.repository import UserRepository
from werkzeug.security import check_password_hash


class UserService:
    @inject
    def __init__(self, repository: UserRepository):
        self.repository = repository
        self.schema = UserSchema()

    def create_user(self, dto: UserDTO) -> UserDTO:
        user = self.repository.create_user(user_dto=dto)
        return user

    def get_user_by_email(self, email: str) -> UserDTO:
        return self.repository.get_user_by_email(email=email)

    def get_user_by_id(self, user_id: int) -> UserDTO:
        return self.repository.get_user_by_id(user_id=user_id)
    
    def user_exists(self, email: str) -> bool:
        return self.repository.user_exists(email=email)
    
    def authenticate_user(self, email, password):
        user_model = self.repository.get_user_by_email(email)
        password_valid = check_password_hash(user_model.password, password)
        if user_model and password_valid:
            return user_model
        
    def create_access_and_refresh_token(self, user_id):
        access_token = self.create_access_token(user_id)
        refresh_token = create_refresh_token(identity=str(user_id))
        print(access_token, refresh_token)
        return access_token, refresh_token
        
    def create_access_token(self, user_id):
        access_token = create_access_token(identity=str(user_id))
        return access_token

