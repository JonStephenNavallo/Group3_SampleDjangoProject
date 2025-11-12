from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('group3_system.urls')),
]

# --- ADD THIS ENTIRE BLOCK AT THE END ---
# This serves media files during development.
# DO NOT use this in a production environment.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# ----------------------------------------