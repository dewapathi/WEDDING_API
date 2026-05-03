from .models import Inquiry


def create_inquiry(*, data: dict) -> Inquiry:
    return Inquiry.objects.create(**data)
