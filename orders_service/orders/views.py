from decimal import Decimal
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from orders.models import Order
from orders.serializers import OrderSerializer, OrderCreateSerializer
from orders.permissions import IsKeycloakAuthenticated
from orders.games_client import get_game


def _get_token(request) -> str:
    return request.META.get('HTTP_AUTHORIZATION', '').split(' ', 1)[-1]


class OrderListView(APIView):
    permission_classes = [IsKeycloakAuthenticated]

    def get(self, request):
        """Lista todas las órdenes del usuario autenticado."""
        user_id = request.keycloak_user.get('sub', '')
        orders  = Order.objects.filter(user_id=user_id)
        return Response(OrderSerializer(orders, many=True).data)

    def post(self, request):

        serializer = OrderCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        game_id  = serializer.validated_data['game_id']
        quantity = serializer.validated_data['quantity']
        token    = _get_token(request)
        user_id  = request.keycloak_user.get('sub', '')

        game = get_game(game_id, token)
        if not game:
            return Response(
                {'error': f'Game con id={game_id} no encontrado o games_service no disponible'},
                status=status.HTTP_404_NOT_FOUND
            )

        if game.get('stock', 0) < quantity:
            return Response(
                {'error': f'Stock insuficiente. Disponible: {game["stock"]}'},
                status=status.HTTP_400_BAD_REQUEST
            )

        price = Decimal(str(game['price']))
        total = price * quantity

        order = Order.objects.create(
            game_id    = game_id,
            game_title = game['title'],
            game_price = price,
            quantity   = quantity,
            total      = total,
            user_id    = user_id,
            status     = 'pending',
        )

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderDetailView(APIView):
    permission_classes = [IsKeycloakAuthenticated]

    def get_object(self, pk, user_id):
        try:
            return Order.objects.get(pk=pk, user_id=user_id)
        except Order.DoesNotExist:
            return None

    def get(self, request, pk):
        user_id = request.keycloak_user.get('sub', '')
        order   = self.get_object(pk, user_id)
        if not order:
            return Response({'error': 'Orden no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        return Response(OrderSerializer(order).data)

    def put(self, request, pk):
        user_id = request.keycloak_user.get('sub', '')
        order   = self.get_object(pk, user_id)
        if not order:
            return Response({'error': 'Orden no encontrada'}, status=status.HTTP_404_NOT_FOUND)

        new_status = request.data.get('status')
        if new_status not in dict(Order.STATUS_CHOICES):
            return Response({'error': 'Status inválido'}, status=status.HTTP_400_BAD_REQUEST)

        order.status = new_status
        order.save()
        return Response(OrderSerializer(order).data)

    def delete(self, request, pk):
        user_id = request.keycloak_user.get('sub', '')
        order   = self.get_object(pk, user_id)
        if not order:
            return Response({'error': 'Orden no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        order.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
