from django.urls import path, include

from .views import geet_name, hame

urlpatterns = [
    path('get/', include(geet_name)),
    path('home/', include(hame))
]