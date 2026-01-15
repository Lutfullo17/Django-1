from django.urls import path, include
from .views import info,into

urlpatterns = [
    path('into/', include(into)),
    path('info/', include(info))
]