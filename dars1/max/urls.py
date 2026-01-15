from django.urls import path
from .views import test_func, get_func

urlpatterns = [
    path('home-page/',test_func),
    path('get-name/', get_func)
]