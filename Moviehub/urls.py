from django.urls import path
from . import views



urlpatterns=[

    path("", views.userRegistration),
    path('category/', views.createCategory, name='category'),
    path('register/', views.userRegistration, name='register'),
    path('login/', views.loginUser, name='login'),
    path('logout/', views.logOut, name='logout'),
    path('movie/', views.createMovie, name='movie'),
    path('listview/', views.listMovie),

    path('detailsview/<int:movie_id>/', views.detailsView, name='details'),
    path('updateview/<int:movie_id>/', views.updateMovie, name='update'),

    path('deleteview/<int:movie_id>/',views.deleteView,name='delete'),
    path('movie/', views.listMovie, name='listMovies')

]