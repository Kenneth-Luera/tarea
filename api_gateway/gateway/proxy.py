import httpx
from django.conf import settings
from rest_framework.response import Response
from rest_framework import status


def validate_token(token: str) -> dict | None:

    url = (
        f"{settings.KEYCLOAK_URL}/realms/{settings.KEYCLOAK_REALM}"
        f"/protocol/openid-connect/userinfo"
    )
    try:
        resp = httpx.get(url, headers={"Authorization": f"Bearer {token}"}, timeout=5)
        if resp.status_code == 200:
            return resp.json()
    except httpx.RequestError:
        pass
    return None


def get_token_from_request(request) -> str | None:
    auth_header = request.META.get('HTTP_AUTHORIZATION', '')
    if auth_header.startswith('Bearer '):
        return auth_header.split(' ', 1)[1]
    return None


def forward_request(method: str, url: str, request, **kwargs):

    headers = {}
    token = get_token_from_request(request)
    if token:
        headers['Authorization'] = f'Bearer {token}'

    try:
        resp = httpx.request(
            method=method,
            url=url,
            headers=headers,
            json=request.data if method in ('POST', 'PUT', 'PATCH') else None,
            params=request.query_params,
            timeout=10,
            **kwargs,
        )
        return Response(resp.json(), status=resp.status_code)
    except httpx.RequestError as e:
        return Response({'error': f'Service unavailable: {str(e)}'}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
