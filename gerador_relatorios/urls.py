from django.urls import path

from . import views

urlpatterns = [
    path('relatorios/', views.relatorios_listar, name='relatorios_listar'),
    path('relatorios/novo/', views.relatorio_cadastrar,
         name='relatorio_cadastrar'),
    path('relatorios/<int:pk>/editar/', views.relatorio_editar,
         name='relatorio_editar'),
    path('relatorios/<int:pk>/excluir/', views.relatorio_excluir,
         name='relatorio_excluir'),
    path('relatorios/<int:pk>/montar/', views.relatorio_montar,
         name='relatorio_montar'),
    path('relatorios/<int:pk>/gerar/', views.relatorio_gerar,
         name='relatorio_gerar'),
    path('relatorios/modelos/<str:app>/', views.modelos_do_app,
         name='relatorio_modelos'),
    path('relatorios/<int:pk>/introspeccao/', views.introspeccao,
         name='relatorio_introspeccao'),
]
