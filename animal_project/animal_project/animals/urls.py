from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('mammals/', views.mammal_list, name='mammal_list'),
    path('birds/', views.bird_list, name='bird_list'),
    path('board-games/', views.board_game_list, name='board_game_list'),
    path('video-games/', views.video_game_list, name='video_game_list'),
]
