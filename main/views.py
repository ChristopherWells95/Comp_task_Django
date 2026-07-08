"""View functions for the band website.

Each view renders one of the site's pages. Views query the models in
:mod:`main.models` for the data they need and pass it to the relevant
template for rendering.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Event, NewsPost


def home(request):
    """Render the landing page.

    Shows a short preview of the next three upcoming events and the
    three most recent news posts.
    """
    upcoming_events = Event.objects.filter(date__gte=timezone.now())[:3]
    recent_news = NewsPost.objects.all()[:3]

    context = {
        'upcoming_events': upcoming_events,
        'recent_news': recent_news,
    }
    return render(request, 'main/home.html', context)


def about(request):
    """Render the static "About the band" page."""
    return render(request, 'main/about.html')


def events(request):
    """Render the events page.

    Splits events into upcoming and past lists based on the current
    time so the template can display them in separate sections.
    """
    upcoming_events = Event.objects.filter(date__gte=timezone.now())
    past_events = Event.objects.filter(date__lt=timezone.now())

    context = {
        'upcoming_events': upcoming_events,
        'past_events': past_events,
    }
    return render(request, 'main/events.html', context)


def news(request):
    """Render the news page listing every published news post."""
    news_posts = NewsPost.objects.all()
    context = {
        'news_posts': news_posts,
    }
    return render(request, 'main/news.html', context)


def register(request):
    """Handle new user registration.

    On ``GET`` an empty registration form is shown. On a valid ``POST``
    the account is created, a success message is flashed, and the user
    is redirected to the login page.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def profile(request):
    """Render the logged-in user's profile page.

    Access is restricted to authenticated users by the
    :func:`~django.contrib.auth.decorators.login_required` decorator.
    """
    return render(request, 'main/profile.html')
