from django.urls import path

from songs import views

urlpatterns = [
    path('',views.songs_list,name="songs_list"),
    path('<int:song_id>/',views.song_detail,name="song_detail"),
]
