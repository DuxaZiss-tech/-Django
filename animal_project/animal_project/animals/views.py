from django.shortcuts import render
from .models import MAMMALS, BIRDS, BOARD_GAMES, VIDEO_GAMES

def home(request):
    return render(request, 'animals/home.html', {})

def mammal_list(request):
    query = request.GET.get('search', '')
    filtered = []
    if query:
        for m in MAMMALS:
            if query.lower() in m.get_name().lower() or query.lower() in m.get_habitat().lower():
                filtered.append(m)
    else:
        filtered = MAMMALS
    return render(request, 'animals/mammal_list.html', {'mammals': filtered, 'search_query': query})

def bird_list(request):
    query = request.GET.get('search', '')
    filtered = []
    if query:
        for b in BIRDS:
            if query.lower() in b.get_name().lower() or query.lower() in str(b.get_wingspan()).lower():
                filtered.append(b)
    else:
        filtered = BIRDS
    return render(request, 'animals/bird_list.html', {'birds': filtered, 'search_query': query})

def board_game_list(request):
    query = request.GET.get('search', '')
    filtered = []
    if query:
        for g in BOARD_GAMES:
            if query.lower() in g.get_title().lower() or query.lower() in str(g.get_players()) or query.lower() in str(g.get_duration()):
                filtered.append(g)
    else:
        filtered = BOARD_GAMES
    return render(request, 'animals/board_game_list.html', {'games': filtered, 'search_query': query})

def video_game_list(request):
    query = request.GET.get('search', '')
    filtered = []
    if query:
        for g in VIDEO_GAMES:
            if query.lower() in g.get_title().lower() or query.lower() in g.get_platform().lower() or query.lower() in g.get_genre().lower():
                filtered.append(g)
    else:
        filtered = VIDEO_GAMES
    return render(request, 'animals/video_game_list.html', {'games': filtered, 'search_query': query})
