# Microservicios con Django REST Framework + Keycloak

Proyecto con 3 microservicios, un API Gateway y autenticación via Keycloak, todo dockerizado.

---

## Estructura del proyecto

```
project/
├── docker-compose.yml
├── keycloak/
│   └── realm-export.json          # Realm preconfigurado
├── api_gateway/                   # Puerto 8000 — entrada única
│   └── gateway/
│       ├── proxy.py               # Lógica de reenvío + validación JWT
│       └── routes/
│           ├── auth_routes.py
│           ├── games_routes.py
│           └── orders_routes.py
├── auth_service/                  # Puerto 8001 — login/refresh/logout
│   └── auth/
│       └── views.py               # Se comunica con Keycloak
├── games_service/                 # Puerto 8002 — CRUD de juegos
│   └── games/
│       ├── models.py
│       ├── views.py
│       └── permissions.py         # Valida JWT contra Keycloak
└── orders_service/                # Puerto 8003 — CRUD de órdenes
    └── orders/
        ├── models.py
        ├── views.py
        ├── games_client.py        # Llama internamente a games_service
        └── permissions.py
```

---

## Levantar el proyecto

```bash
docker-compose up --build
```

Esperar a que Keycloak esté listo (puede tardar ~30 segundos).
Keycloak importa el realm `microservices` automáticamente al iniciar.

---

## Flujo de autenticación

```
Cliente → POST /api/auth/login/
        → API Gateway → auth_service → Keycloak
        ← { access_token, refresh_token }

Cliente → GET /api/games/  (con Bearer token)
        → API Gateway valida token en Keycloak
        → games_service valida token en Keycloak
        ← [lista de juegos]

Cliente → POST /api/orders/  (con Bearer token)
        → API Gateway → orders_service
        → orders_service llama a games_service para obtener precio
        ← { orden creada }
```

---

## Endpoints disponibles

### Auth  (sin token requerido)
| Método | URL                    | Body                              |
|--------|------------------------|-----------------------------------|
| POST   | /api/auth/login/       | `{ username, password }`          |
| POST   | /api/auth/refresh/     | `{ refresh_token }`               |
| POST   | /api/auth/logout/      | `{ refresh_token }`               |

### Games  (Bearer token requerido)
| Método | URL                     | Body                                          |
|--------|-------------------------|-----------------------------------------------|
| GET    | /api/games/             | —                                             |
| POST   | /api/games/             | `{ title, genre, price, stock, description }` |
| GET    | /api/games/<id>/        | —                                             |
| PUT    | /api/games/<id>/        | campos a actualizar                           |
| DELETE | /api/games/<id>/        | —                                             |

### Orders  (Bearer token requerido)
| Método | URL                      | Body                        |
|--------|--------------------------|-----------------------------|
| GET    | /api/orders/             | —  (solo las del usuario)   |
| POST   | /api/orders/             | `{ game_id, quantity }`     |
| GET    | /api/orders/<id>/        | —                           |
| PUT    | /api/orders/<id>/        | `{ status }`                |
| DELETE | /api/orders/<id>/        | —                           |

---

## Ejemplo rápido con curl

```bash
# 1. Login
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass"}' | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")

# 2. Crear un juego
curl -X POST http://localhost:8000/api/games/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"The Witcher 3","genre":"RPG","price":"19.99","stock":50,"description":"Epic RPG"}'

# 3. Crear una orden
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"game_id":1,"quantity":2}'
```

---

## Migraciones (primera vez)

```bash
docker-compose exec games_service  python manage.py migrate
docker-compose exec orders_service python manage.py migrate
docker-compose exec auth_service   python manage.py migrate
```

---

## Keycloak Admin

- URL: http://localhost:8080
- Usuario: `admin`
- Password: `admin`
- Realm: `microservices`
- Usuario de prueba: `testuser` / `testpass`

---

## Variables de entorno

Cada servicio tiene su propio `.env`. En producción cambiar:
- `SECRET_KEY`
- `KEYCLOAK_CLIENT_SECRET`
- Credenciales de MySQL
- `DEBUG=False`
