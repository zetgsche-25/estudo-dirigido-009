from django.contrib import admin
from django.urls import path, include
from core.views import home

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),

    # Rotas da API
    path("api/", include("core.urls")),

    # Rota JSON do schema (OpenAPI)
    path("openapi/", SpectacularAPIView.as_view(), name="openapi-schema"),

    # Swagger apontando para /openapi/
    path(
        "docs/",
        SpectacularSwaggerView.as_view(url_name="openapi-schema"),
        name="swagger-ui"
    ),
]
