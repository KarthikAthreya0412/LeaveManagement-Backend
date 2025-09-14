import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'nvsdacdacdmmsdfsdfm21321321')
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:karthik@localhost/leave_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
