"""Django admin configuration for the ``main`` app.

Registers the :class:`~main.models.Event` and
:class:`~main.models.NewsPost` models with the admin site and
customises their list, filter and search behaviour.
"""

from django.contrib import admin
from .models import Event, NewsPost


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Admin options for managing :class:`~main.models.Event` records."""

    list_display = ['title', 'date', 'venue', 'ticket_price']
    list_filter = ['date', 'venue']
    search_fields = ['title', 'venue']


@admin.register(NewsPost)
class NewsPostAdmin(admin.ModelAdmin):
    """Admin options for managing :class:`~main.models.NewsPost` records."""

    list_display = ['title', 'author', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['title', 'content']
