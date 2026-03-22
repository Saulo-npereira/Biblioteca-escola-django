from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar'),
    path('login/', views.logar, name='login'),
    path('', views.home, name='homepage'),
    path('home_professor/', views.home_professor, name='homeprofessor'),
    path('addlivro/', views.addlivro, name='addlivro'),
    path('deletar_livro/<int:livro_id>/', views.deletar_livro, name='deletarlivro'),
    path('emprestar_livro/<int:livro_id>/', views.emprestar_livro, name='emprestar'),
    path('devolver_livro/<int:livro_id>/', views.devolver_livro, name='devolver'),
    path('favoritar_livro/<int:livro_id>/', views.favoritar, name='favoritar'),
    path('favoritados/', views.favoritados, name='favoritados'),
    
]