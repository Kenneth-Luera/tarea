from django.urls import path
from games.views import GameListView, GameDetailView

urlpatterns = [
    path('games/',        GameListView.as_view()),
    path('games/<int:pk>/', GameDetailView.as_view()),
]
