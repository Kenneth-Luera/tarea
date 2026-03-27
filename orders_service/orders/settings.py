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
    'orders',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.common.CommonMiddleware',
]

ROOT_URLCONF = 'orders.root_urls'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('DB_NAME', 'orders_db'),
        'USER': os.getenv('DB_USER', 'orders_user'),
        'PASSWORD': os.getenv('DB_PASSWORD', 'orders_pass'),
        'HOST': os.getenv('DB_HOST', 'orders_db'),
        'PORT': os.getenv('DB_PORT', '3306'),
    }
}

REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer'],
}

KEYCLOAK_URL           = os.getenv('KEYCLOAK_URL', 'http://keycloak:8080')
KEYCLOAK_REALM         = os.getenv('KEYCLOAK_REALM', 'microservices')
KEYCLOAK_CLIENT_ID     = os.getenv('KEYCLOAK_CLIENT_ID', 'microservices-client')
KEYCLOAK_CLIENT_SECRET = os.getenv('KEYCLOAK_CLIENT_SECRET', 'supersecret')

GAMES_SERVICE_URL = os.getenv('GAMES_SERVICE_URL', 'http://games_service:8002')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
