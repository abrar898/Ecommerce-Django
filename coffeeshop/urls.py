from django.contrib import admin
from django.urls import include, path, re_path
from django.conf import settings
from django.views.static import serve

urlpatterns = [
    path("", include("home.urls")),
    path("product/", include("products.urls")),
    path("accounts/", include("accounts.urls")),
    path("hydr/", include("hydr.urls")),
    path("cart/", include("cart.urls")),
    path("admin/", admin.site.urls),
    # Uploaded product images. Served by Django so the demo works on a single
    # Render web service; move to object storage for real traffic.
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]
