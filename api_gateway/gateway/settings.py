import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY', 'fallback-secret')
DEBUG = os.getenv('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'rest_framework',
    'gateway.routes',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.common.CommonMiddleware',
]

ROOT_URLCONF = 'gateway.urls'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': '/tmp/gateway.sqlite3',
    }
}

REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer'],
}

# Servicios internos
AUTH_SERVICE_URL    = os.getenv('AUTH_SERVICE_URL', 'http://auth_service:8001')
GAMES_SERVICE_URL   = os.getenv('GAMES_SERVICE_URL', 'http://games_service:8002')
ORDERS_SERVICE_URL  = os.getenv('ORDERS_SERVICE_URL', 'http://orders_service:8003')

# Keycloak
KEYCLOAK_URL           = os.getenv('KEYCLOAK_URL', 'http://keycloak:8080')
KEYCLOAK_REALM         = os.getenv('KEYCLOAK_REALM', 'microservices')
KEYCLOAK_CLIENT_ID     = os.getenv('KEYCLOAK_CLIENT_ID', 'microservices-client')
KEYCLOAK_CLIENT_SECRET = os.getenv('KEYCLOAK_CLIENT_SECRET', 'supersecret')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
