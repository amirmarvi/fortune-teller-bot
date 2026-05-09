import os
import mongomock
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

class MongoConnection:
    _client = None

    @classmethod
    def get_client(cls):
        if cls._client is None:
            if os.getenv('USE_MONGOMOCK', 'True') == 'True':
                cls._client = mongomock.MongoClient()
            else:
                mongo_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
                cls._client = MongoClient(mongo_uri)
        return cls._client

    @classmethod
    def get_db(cls):
        client = cls.get_client()
        db_name = os.getenv('MONGODB_NAME', 'fortune_cookie_db')
        return client[db_name]
