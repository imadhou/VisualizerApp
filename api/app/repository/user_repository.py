from injector import inject
from app.dtos import UserDTO
from app import db
from app.entities import UserEntity
from sqlalchemy.exc import IntegrityError

class UserRepository:
    @inject
    def __init__(self):
        pass

    def create_user(self, user_dto: UserDTO) -> UserDTO:
        try:
            user = UserEntity(email=user_dto.email, password=user_dto.password)
            db.session.add(user)
            db.session.commit()
            return UserDTO.from_model(user)
        except IntegrityError:
            db.session.rollback()
            raise Exception("Email already exists")
        except Exception as e:
            db.session.rollback()
            raise Exception(f"Error creating user: {str(e)}")

    def get_user_by_email(self, email: str) -> UserDTO:
        user = UserEntity.query.filter_by(email=email).first()
        assert user is not None, "No user found"
        return UserDTO.from_model(user)

    def get_user_by_id(self, user_id: int) -> UserDTO:
        user = UserEntity.query.get(user_id)
        assert user is not None, "No user found"
        return UserDTO.from_model(user)

    def user_exists(self, email: str) -> bool:
        return db.session.query(UserEntity.query.filter_by(email=email).exists()).scalar()
