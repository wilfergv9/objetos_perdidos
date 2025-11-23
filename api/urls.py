from django.urls import path
from .views import ObjetoListCreate, ObjetoDetail

urlpatterns = [
    path('objetos/', ObjetoListCreate.as_view()),
    path('objetos/<int:id>/', ObjetoDetail.as_view()),
]
