from .base import *  # noqa
from decouple import config

DEBUG = config('DEBUG', cast=bool, default=True)

REST_FRAMEWORK['DEFAULT_RENDERER_CLASSES'] = [  # noqa: F405
    'rest_framework.renderers.JSONRenderer',
    'rest_framework.renderers.BrowsableAPIRenderer',
]
