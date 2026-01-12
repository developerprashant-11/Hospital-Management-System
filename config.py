from datetime import time

class Config:
    SECRET_KEY = 'my-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///hms.db'

    PREDEFINED_SLOTS = [
        time(9, 0),
        time(11, 0),
        time(13, 0),
        time(15, 0),
    ]
