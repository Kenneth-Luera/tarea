from django.urls import path
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from gateway.proxy import forward_request

BASE = settings.AUTH_SERVICE_URL


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        return forward_request('POST', f'{BASE}/auth/login/', request)


class RefreshView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        return forward_request('POST', f'{BASE}/auth/refresh/', request)


class LogoutView(APIView):
    def post(self, request):
        return forward_request('POST', f'{BASE}/auth/logout/', request)


urlpatterns = [
    path('login/',   LoginView.as_view()),
    path('refresh/', RefreshView.as_view()),
    path('logout/',  LogoutView.as_view()),
]
