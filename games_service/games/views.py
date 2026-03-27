from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from games.models import Game
from games.serializers import GameSerializer
from games.permissions import IsKeycloakAuthenticated


class GameListView(APIView):
    permission_classes = [IsKeycloakAuthenticated]

    def get(self, request):
        games = Game.objects.all()
        return Response(GameSerializer(games, many=True).data)

    def post(self, request):
        serializer = GameSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GameDetailView(APIView):
    permission_classes = [IsKeycloakAuthenticated]

    def get_object(self, pk):
        try:
            return Game.objects.get(pk=pk)
        except Game.DoesNotExist:
            return None

    def get(self, request, pk):
        game = self.get_object(pk)
        if not game:
            return Response({'error': 'Game no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        return Response(GameSerializer(game).data)

    def put(self, request, pk):
        game = self.get_object(pk)
        if not game:
            return Response({'error': 'Game no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = GameSerializer(game, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        game = self.get_object(pk)
        if not game:
            return Response({'error': 'Game no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        game.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
