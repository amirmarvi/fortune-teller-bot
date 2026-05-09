from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .services import UserService, FortuneService, QuoteService
from .serializers import UserSerializer
from datetime import datetime
import random

class FortuneViewSet(viewsets.ViewSet):
    def list(self, request):
        telegram_id = request.query_params.get('telegram_id')
        if not telegram_id:
            return Response({'error': 'telegram_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        user = UserService.get_or_create_user(int(telegram_id))

        is_trial_active = user['trial_end'] > datetime.utcnow()
        if not user['is_premium'] and not is_trial_active:
            return Response({
                'error': 'Trial expired',
                'needs_payment': True,
                'user': UserSerializer(user).data
            }, status=status.HTTP_403_FORBIDDEN)

        fortune = FortuneService.get_random_fortune()
        quote = QuoteService.get_random_quote()

        lucky_numbers = fortune.get('lucky_numbers', random.sample(range(1, 100), 6)) if fortune else random.sample(range(1, 100), 6)

        return Response({
            'fortune': fortune['text'] if fortune else "You are lucky today!",
            'lucky_numbers': lucky_numbers,
            'quote': quote['text'] if quote else "Keep going!",
            'author': quote['author'] if quote else "Anonymous",
            'user': UserSerializer(user).data
        })

class UserViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['get'])
    def status(self, request):
        telegram_id = request.query_params.get('telegram_id')
        if not telegram_id:
            return Response({'error': 'telegram_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        user = UserService.get_or_create_user(int(telegram_id))
        return Response(UserSerializer(user).data)
