from django.urls import path, include

urlpatterns = [
    path('api/auth/',   include('gateway.routes.auth_routes')),
    path('api/games/',  include('gateway.routes.games_routes')),
    path('api/orders/', include('gateway.routes.orders_routes')),
]
