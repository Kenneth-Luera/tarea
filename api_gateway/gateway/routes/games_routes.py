from django.urls import path
from django.conf import settings
from rest_framework.views import APIView
from gateway.proxy import forward_request, validate_token, get_token_from_request
from rest_framework.response import Response
from rest_framework import status

BASE = settings.GAMES_SERVICE_URL


class RequireAuthMixin:
    def check_auth(self, request):
        token = get_token_from_request(request)
        if not token or not validate_token(token):
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        return None


class GamesListView(RequireAuthMixin, APIView):
    def get(self, request):
        err = self.check_auth(request)
        if err:
            return err
        return forward_request('GET', f'{BASE}/games/', request)

    def post(self, request):
        err = self.check_auth(request)
        if err:
            return err
        return forward_request('POST', f'{BASE}/games/', request)


class GamesDetailView(RequireAuthMixin, APIView):
    def get(self, request, pk):
        err = self.check_auth(request)
        if err:
            return err
        return forward_request('GET', f'{BASE}/games/{pk}/', request)

    def put(self, request, pk):
        err = self.check_auth(request)
        if err:
            return err
        return forward_request('PUT', f'{BASE}/games/{pk}/', request)

    def delete(self, request, pk):
        err = self.check_auth(request)
        if err:
            return err
        return forward_request('DELETE', f'{BASE}/games/{pk}/', request)


urlpatterns = [
    path('',        GamesListView.as_view()),
    path('<int:pk>/', GamesDetailView.as_view()),
]
