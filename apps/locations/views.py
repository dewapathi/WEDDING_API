from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Province, District, City
from .serializers import ProvinceSerializer, DistrictSerializer, CityLightSerializer
from . import selectors


class ProvinceViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = ProvinceSerializer
    queryset = Province.objects.all()

    @action(detail=True, methods=['get'])
    def districts(self, request, pk=None):
        qs = selectors.get_districts_by_province(pk)
        serializer = DistrictSerializer(qs, many=True)
        return Response(serializer.data)


class CityViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = CityLightSerializer
    queryset = City.objects.select_related('district__province')
    filterset_fields = ['district', 'district__province']
    search_fields = ['name']
