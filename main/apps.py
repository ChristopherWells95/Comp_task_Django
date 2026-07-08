"""Application configuration for the ``main`` app."""

from django.apps import AppConfig


class MainConfig(AppConfig):
    """Configuration for the ``main`` Django application.

    Sets the default primary-key field type and registers the app
    under the name ``main``.
    """

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'main'
