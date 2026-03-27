from rest_framework import serializers
from orders.models import Order


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Order
        fields = '__all__'
        read_only_fields = ['game_title', 'game_price', 'total', 'user_id', 'created_at', 'updated_at']


class OrderCreateSerializer(serializers.Serializer):
    """Serializer para creación: solo pide game_id y quantity."""
    game_id  = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1, default=1)
