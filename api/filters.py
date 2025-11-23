import django_filters
from .models import ObjetoPerdido

class ObjetoPerdidoFilter(django_filters.FilterSet):

    nombre = django_filters.CharFilter(field_name='nombre', lookup_expr='icontains')
    categoria = django_filters.CharFilter(field_name='categoria', lookup_expr='icontains')

    estado = django_filters.ChoiceFilter(
        field_name='estado',
        choices=[
            ('perdido', 'Perdido'),
            ('encontrado', 'Encontrado'),
        ]
    )

    fecha_min = django_filters.DateFilter(field_name='fecha', lookup_expr='gte')
    fecha_max = django_filters.DateFilter(field_name='fecha', lookup_expr='lte')

    class Meta:
        model = ObjetoPerdido
        fields = [
            'nombre',
            'categoria',
            'estado',
            'fecha_min',
            'fecha_max',
        ]
