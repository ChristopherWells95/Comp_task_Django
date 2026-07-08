from django.contrib import admin
from .models import Event, NewsPost

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'venue', 'ticket_price']
    list_filter = ['date', 'venue']
    search_fields = ['title', 'venue']

@admin.register(NewsPost)
class NewsPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['title', 'content']
