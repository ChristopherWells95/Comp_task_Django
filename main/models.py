"""Database models for the band website.

This module defines the core data structures used across the site:
events the band is playing, news posts written by staff, and the
comments that authenticated users leave on those news posts.
"""

from django.db import models
from django.contrib.auth.models import User


class Event(models.Model):
    """A live show or performance by the band.

    Stores the details displayed on the events page, including the
    venue, date/time and optional ticket price. Events are ordered by
    their ``date`` so upcoming shows appear in chronological order.
    """

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateTimeField(null=True, blank=True)
    venue = models.CharField(max_length=200, blank=True)
    ticket_price = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date']

    def __str__(self):
        """Return the event title for display in the admin and templates."""
        return self.title


class NewsPost(models.Model):
    """A news article or announcement published on the site.

    Each post is written by a registered :class:`~django.contrib.auth.models.User`
    and is ordered so that the most recent posts are shown first.
    """

    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        """Return the post title for display in the admin and templates."""
        return self.title


class Comment(models.Model):
    """A reader comment attached to a :class:`NewsPost`.

    Comments are linked to both the parent post (via the ``comments``
    related name) and their author, and are ordered oldest-first so a
    conversation reads naturally from top to bottom.
    """

    post = models.ForeignKey(NewsPost, related_name='comments', on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        """Return a human-readable summary of who commented on which post."""
        return f'Comment by {self.author.username} on {self.post.title}'
