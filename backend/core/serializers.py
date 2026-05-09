from rest_framework import serializers

class UserSerializer(serializers.Serializer):
    telegram_id = serializers.IntegerField()
    username = serializers.CharField(allow_null=True, required=False)
    is_premium = serializers.BooleanField()
    trial_end = serializers.DateTimeField()
    created_at = serializers.DateTimeField()

class FortuneSerializer(serializers.Serializer):
    id = serializers.CharField(source='_id', read_only=True)
    text = serializers.CharField()
    lucky_numbers = serializers.ListField(child=serializers.IntegerField())

class QuoteSerializer(serializers.Serializer):
    id = serializers.CharField(source='_id', read_only=True)
    text = serializers.CharField()
    author = serializers.CharField()
