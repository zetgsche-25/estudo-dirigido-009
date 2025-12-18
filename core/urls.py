from django.urls import path
from .views import (
    UnidadeListCreate,
    SalaListCreate,
    StatusListCreate,
    BemListCreate,
    BemDetail,
    CategoriaList,
    CategoriaDetail,
    api_login,
)

urlpatterns = [
    path("unidades/", UnidadeListCreate.as_view()),
    path("salas/", SalaListCreate.as_view()),
    path("status/", StatusListCreate.as_view()),
    path("bens/", BemListCreate.as_view()),
    path("bens/<int:pk>/", BemDetail.as_view()),

    # Rotas de categorias
    path("categorias/", CategoriaList.as_view(), name="categoria-list"),
    path("categorias/<int:pk>/", CategoriaDetail.as_view(), name="categoria-detail"),
]
path("login/", api_login),
