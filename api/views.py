from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from .models import ObjetoPerdido
from .serializers import ObjetoPerdidoSerializer
from .filters import ObjetoPerdidoFilter
from .pagination import CustomPagination


class ObjetoDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = ObjetoPerdido.objects.all()
    serializer_class = ObjetoPerdidoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'id'  

class ObjetoListCreate(generics.ListCreateAPIView):
    queryset = ObjetoPerdido.objects.all()
    serializer_class = ObjetoPerdidoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ObjetoPerdidoFilter
    ordering_fields = ['nombre', 'categoria', 'estado', 'fecha']

    pagination_class = CustomPagination