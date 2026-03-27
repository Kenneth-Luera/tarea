import httpx
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny


KEYCLOAK_TOKEN_URL = (
    f"{settings.KEYCLOAK_URL}/realms/{settings.KEYCLOAK_REALM}"
    f"/protocol/openid-connect/token"
)
KEYCLOAK_LOGOUT_URL = (
    f"{settings.KEYCLOAK_URL}/realms/{settings.KEYCLOAK_REALM}"
    f"/protocol/openid-connect/logout"
)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response(
                {'error': 'username y password son requeridos'},
                status=status.HTTP_400_BAD_REQUEST
            )

        payload = {
            'grant_type':    'password',
            'client_id':     settings.KEYCLOAK_CLIENT_ID,
            'client_secret': settings.KEYCLOAK_CLIENT_SECRET,
            'username':      username,
            'password':      password,
        }

        try:
            resp = httpx.post(KEYCLOAK_TOKEN_URL, data=payload, timeout=10)
            data = resp.json()

            if resp.status_code != 200:
                return Response(
                    {'error': data.get('error_description', 'Credenciales inválidas')},
                    status=status.HTTP_401_UNAUTHORIZED
                )

            return Response({
                'access_token':  data['access_token'],
                'refresh_token': data['refresh_token'],
                'expires_in':    data['expires_in'],
                'token_type':    data['token_type'],
            }, status=status.HTTP_200_OK)

        except httpx.RequestError as e:
            return Response(
                {'error': f'Keycloak no disponible: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )


class RefreshView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):
        refresh_token = request.data.get('refresh_token')

        if not refresh_token:
            return Response(
                {'error': 'refresh_token es requerido'},
                status=status.HTTP_400_BAD_REQUEST
            )

        payload = {
            'grant_type':    'refresh_token',
            'client_id':     settings.KEYCLOAK_CLIENT_ID,
            'client_secret': settings.KEYCLOAK_CLIENT_SECRET,
            'refresh_token': refresh_token,
        }

        try:
            resp = httpx.post(KEYCLOAK_TOKEN_URL, data=payload, timeout=10)
            data = resp.json()

            if resp.status_code != 200:
                return Response(
                    {'error': data.get('error_description', 'Token inválido o expirado')},
                    status=status.HTTP_401_UNAUTHORIZED
                )

            return Response({
                'access_token':  data['access_token'],
                'refresh_token': data['refresh_token'],
                'expires_in':    data['expires_in'],
            }, status=status.HTTP_200_OK)

        except httpx.RequestError as e:
            return Response(
                {'error': f'Keycloak no disponible: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )


class LogoutView(APIView):

    def post(self, request):
        refresh_token = request.data.get('refresh_token')

        if not refresh_token:
            return Response(
                {'error': 'refresh_token es requerido'},
                status=status.HTTP_400_BAD_REQUEST
            )

        payload = {
            'client_id':     settings.KEYCLOAK_CLIENT_ID,
            'client_secret': settings.KEYCLOAK_CLIENT_SECRET,
            'refresh_token': refresh_token,
        }

        try:
            resp = httpx.post(KEYCLOAK_LOGOUT_URL, data=payload, timeout=10)

            if resp.status_code in (200, 204):
                return Response({'message': 'Sesión cerrada correctamente'}, status=status.HTTP_200_OK)

            return Response(
                {'error': 'No se pudo cerrar sesión'},
                status=status.HTTP_400_BAD_REQUEST
            )

        except httpx.RequestError as e:
            return Response(
                {'error': f'Keycloak no disponible: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
