from dataclasses import dataclass


@dataclass
class UserDTO:
    id: int
    email: str
    password: str
    
    @classmethod
    def from_model(cls, user) -> 'UserDTO':
        return cls(
            id=user.id,
            email=user.email,
            password=user.password
        )