import httpx
from django.conf import settings


def get_game(game_id: int, token: str) -> dict | None:
    """
    Llama al games_service para obtener los datos de un juego.
    Reenvía el Bearer token para que games_service también valide el JWT.
    Retorna el dict del juego o None si no existe / error.
    """
    url = f"{settings.GAMES_SERVICE_URL}/games/{game_id}/"
    try:
        resp = httpx.get(
            url,
            headers={'Authorization': f'Bearer {token}'},
            timeout=5,
        )
        if resp.status_code == 200:
            return resp.json()
    except httpx.RequestError:
        pass
    return None
