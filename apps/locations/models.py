from django.db import models
from apps.core.models import BaseModel


class Province(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta(BaseModel.Meta):
        verbose_name_plural = 'Provinces'

    def __str__(self):
        return self.name


class District(BaseModel):
    province = models.ForeignKey(Province, on_delete=models.CASCADE, related_name='districts')
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120)

    class Meta(BaseModel.Meta):
        unique_together = ('province', 'name')

    def __str__(self):
        return f'{self.name}, {self.province.name}'


class City(BaseModel):
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='cities')
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120)

    class Meta(BaseModel.Meta):
        unique_together = ('district', 'name')
        verbose_name_plural = 'Cities'

    def __str__(self):
        return self.name
