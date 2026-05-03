from .models import MangalaAd


def create_mangala_ad(*, data: dict) -> MangalaAd:
    city_id = data.pop('city_id', None)
    ad = MangalaAd(**data)
    if city_id:
        ad.city_id = city_id
    ad.status = MangalaAd.Status.PENDING
    ad.save()
    return ad


def increment_ad_views(*, ad: MangalaAd) -> None:
    MangalaAd.objects.filter(pk=ad.pk).update(views_count=ad.views_count + 1)
