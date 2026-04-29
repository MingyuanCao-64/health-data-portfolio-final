from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Forward all other requests to the research app's URLs
    path('', include('research.urls')),
]