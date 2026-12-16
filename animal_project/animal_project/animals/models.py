class Animal:
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    def get_name(self): return self.name
    def get_habitat(self): return self.habitat

class Mammal(Animal):
    def __init__(self, name, habitat, fur_color):
        super().__init__(name, habitat)
        self.fur_color = fur_color
    def get_fur_color(self): return self.fur_color

class Bird(Animal):
    def __init__(self, name, habitat, wingspan):
        super().__init__(name, habitat)
        self.wingspan = wingspan
    def get_wingspan(self): return self.wingspan

class Game:
    def __init__(self, title):
        self.title = title
    def get_title(self): return self.title

class BoardGame(Game):
    def __init__(self, title, players, duration):
        super().__init__(title)
        self.players = players
        self.duration = duration
    def get_players(self): return self.players
    def get_duration(self): return self.duration

class VideoGame(Game):
    def __init__(self, title, platform, genre):
        super().__init__(title)
        self.platform = platform
        self.genre = genre
    def get_platform(self): return self.platform
    def get_genre(self): return self.genre

MAMMALS = [
    Mammal("Лев", "Саванна", "Золотой"),
    Mammal("Медведь", "Лес", "Коричневый"),
    Mammal("Тигр", "Джунгли", "Оранжевый"),
]

BIRDS = [
    Bird("Орел", "Горы", 2.5),
    Bird("Воробей", "Города", 0.2),
    Bird("Пингвин", "Антарктида", 0.5),
]

BOARD_GAMES = [
    BoardGame("Монополия", 4, 120),
    BoardGame("Шахматы", 2, 60),
    BoardGame("Каркассон", 3, 90),
]

VIDEO_GAMES = [
    VideoGame("The Witcher 3", "PC", "RPG"),
    VideoGame("Super Mario", "Switch", "Platformer"),
    VideoGame("GTA V", "PlayStation", "Action"),
]
