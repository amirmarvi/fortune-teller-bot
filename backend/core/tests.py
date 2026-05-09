from django.test import TestCase
from rest_framework.test import APIClient
from datetime import datetime, timedelta
from core.services import FortuneService, QuoteService, UserService
from core.db import MongoConnection

class FortuneAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        MongoConnection.get_db().users.delete_many({})
        MongoConnection.get_db().fortunes.delete_many({})
        MongoConnection.get_db().quotes.delete_many({})
        FortuneService.create({'text': 'Lucky day!', 'lucky_numbers': [1, 2, 3]})
        QuoteService.create({'text': 'Test quote', 'author': 'Tester'})

    def test_get_fortune_new_user(self):
        response = self.client.get('/api/fortunes/?telegram_id=999')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['fortune'], 'Lucky day!')

    def test_trial_expired(self):
        user_col = MongoConnection.get_db().users
        user_col.insert_one({
            'telegram_id': 888,
            'is_premium': False,
            'trial_end': datetime.utcnow() - timedelta(days=1),
            'created_at': datetime.utcnow() - timedelta(days=5)
        })
        response = self.client.get('/api/fortunes/?telegram_id=888')
        self.assertEqual(response.status_code, 403)
