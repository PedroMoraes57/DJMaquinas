from django .urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cadastro_colaborador/', views.cadastro_colaborador, name='cadastro_colaborador'),
    path('cadastro_maquina/', views.cadastro_maquinas, name='cadastro_maquina'),
    path('cadastro_maquina/<int:maquina_id>/', views.editar_maquinas, name='editar_maquina'),
    path('excluir_maquina/<int:maquina_id>/', views.excluir_maquinas, name='excluir_maquina'),
    path('gerenciar_maquinas/', views.gerenciar_maquinas, name='gerenciar_maquinas'),
]