from django_filters import FilterSet
from .models import Property


class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'price': ['gt', 'lt'],
            'area': ['gt', 'lt'],
            'rooms': ['exact'],
            'types': ['exact'],
            'region': ['exact'],


        }
