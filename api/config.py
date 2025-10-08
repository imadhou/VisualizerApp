from datetime import timedelta


class Config:
    SQLALCHEMY_DATABASE_URI = 'mysql://visualizer:visualizer@localhost/visualizer_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    REDIS_URL = 'redis://localhost:6379/0'
    JWT_SECRET_KEY = 'secret-jwt-tttttttt'
    JWT_ACCESS_TOKEN_EXPIRES=timedelta(minutes=120)

