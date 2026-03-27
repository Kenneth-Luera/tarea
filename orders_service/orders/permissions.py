import httpx
from django.conf import settings
from rest_framework.permissions import BasePermission


class IsKeycloakAuthenticated(BasePermission):
    def has_permission(self, request, view):
        auth = request.META.get('HTTP_AUTHORIZATION', '')
        if not auth.startswith('Bearer '):
            return False

        token = auth.split(' ', 1)[1]
        url = (
            f"{settings.KEYCLOAK_URL}/realms/{settings.KEYCLOAK_REALM}"
            f"/protocol/openid-connect/userinfo"
        )
        try:
            resp = httpx.get(url, headers={'Authorization': f'Bearer {token}'}, timeout=5)
            if resp.status_code == 200:
                request.keycloak_user = resp.json()   # { sub, preferred_username, ... }
                return True
        except httpx.RequestError:
            pass
        return False
