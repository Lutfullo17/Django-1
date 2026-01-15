from django.urls import path,include
from .views import dars, welcome

urlpatterns = [
    path('dars/', include(dars)),
    path('welcome/', include(welcome))
]