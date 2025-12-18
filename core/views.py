from django.shortcuts import render
from django.http import HttpResponse

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Unidade, Sala, Status, Bem, Categoria
from .serializers import (
    UnidadeSerializer,
    SalaSerializer,
    StatusSerializer,
    BemSerializer,
    CategoriaSerializer
)

# Home simples
def home(request):
    return HttpResponse("Bem-vindo ao sistema de inventário de bens!")


# =====================
# CRUD de UNIDADE
# =====================
class UnidadeListCreate(generics.ListCreateAPIView):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer


# =====================
# CRUD de SALA
# =====================
class SalaListCreate(generics.ListCreateAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer


# =====================
# CRUD de STATUS
# =====================
class StatusListCreate(generics.ListCreateAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer


# =====================
# CRUD de BEM
# =====================
class BemListCreate(generics.ListCreateAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]



class BemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer


# =====================
# CRUD de CATEGORIA
# =====================
class CategoriaList(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class CategoriaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate, login
from django.http import JsonResponse

@api_view(["POST"])
@permission_classes([AllowAny])
def api_login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(request, username=username, password=password)

    if user is None:
        return JsonResponse(
            {"detail": "Credenciais inválidas"},
            status=400
        )

    login(request, user)
    return JsonResponse(
        {"detail": "Login realizado com sucesso"}
    )
