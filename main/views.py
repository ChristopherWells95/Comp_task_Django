from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Event, NewsPost

def home(request):
    # Get upcoming events and recent news
    upcoming_events = Event.objects.filter(date__gte=timezone.now())[:3]
    recent_news = NewsPost.objects.all()[:3]
    
    context = {
        'upcoming_events': upcoming_events,
        'recent_news': recent_news,
    }
    return render(request, 'main/home.html', context)

def about(request):
    return render(request, 'main/about.html')

def events(request):
    upcoming_events = Event.objects.filter(date__gte=timezone.now())
    past_events = Event.objects.filter(date__lt=timezone.now())
    
    context = {
        'upcoming_events': upcoming_events,
        'past_events': past_events,
    }
    return render(request, 'main/events.html', context)

def news(request):
    news_posts = NewsPost.objects.all()
    context = {
        'news_posts': news_posts,
    }
    return render(request, 'main/news.html', context)

def register(request):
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
    return render(request, 'main/profile.html')
