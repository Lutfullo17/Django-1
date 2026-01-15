from django.urls import path
from .views import gett_age, gett_salom

urlpatterns = [
    path('get-sa', gett_salom),
    path('get-age', gett_age)
]