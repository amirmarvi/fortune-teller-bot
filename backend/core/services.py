from datetime import datetime, timedelta
from .db import MongoConnection
from bson import ObjectId

class BaseService:
    collection_name = None

    @classmethod
    def get_collection(cls):
        return MongoConnection.get_db()[cls.collection_name]

    @classmethod
    def create(cls, data):
        data['created_at'] = datetime.utcnow()
        result = cls.get_collection().insert_one(data)
        return str(result.inserted_id)

    @classmethod
    def get_by_id(cls, item_id):
        return cls.get_collection().find_one({'_id': ObjectId(item_id)})

    @classmethod
    def list(cls, filters=None):
        return list(cls.get_collection().find(filters or {}))

class UserService(BaseService):
    collection_name = 'users'

    @classmethod
    def get_or_create_user(cls, telegram_id, username=None):
        user = cls.get_collection().find_one({'telegram_id': telegram_id})
        if not user:
            trial_end = datetime.utcnow() + timedelta(days=3)
            user_data = {
                'telegram_id': telegram_id,
                'username': username,
                'is_premium': False,
                'trial_end': trial_end,
                'created_at': datetime.utcnow()
            }
            cls.get_collection().insert_one(user_data)
            user = user_data
        return user

    @classmethod
    def update_premium_status(cls, telegram_id, is_premium=True):
        cls.get_collection().update_one(
            {'telegram_id': telegram_id},
            {'': {'is_premium': is_premium}}
        )

class FortuneService(BaseService):
    collection_name = 'fortunes'

    @classmethod
    def get_random_fortune(cls):
        pipeline = [{'$sample': {'size': 1}}]
        results = list(cls.get_collection().aggregate(pipeline))
        return results[0] if results else None

class QuoteService(BaseService):
    collection_name = 'quotes'

    @classmethod
    def get_random_quote(cls):
        pipeline = [{'$sample': {'size': 1}}]
        results = list(cls.get_collection().aggregate(pipeline))
        return results[0] if results else None

class PaymentService(BaseService):
    collection_name = 'payments'
