from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Memórias Polaroid — Painel"
admin.site.site_title = "Memórias Polaroid"
admin.site.index_title = "Gerenciar catálogo"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("catalogo.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
