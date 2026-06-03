import pgzrun
from random import randint
from time import time
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Mini Games"

current_game = "menu"
messages = 0


game1 = Actor("game1_satellites")
game1.pos = 150, 150  

game2 = Actor("game2_aliens")
game2.pos = 450, 150   

game3 = Actor("game3_cookieclicker")
game3.pos = 300, 350   


cookie = Actor("cookie")
cookie.pos = 400, 300

satellites = []
number_of_satellites = 8
next_satellites = 0
start_time = 0
lines = []

# Aliens game
player = Actor("alien")
player.pos = 100, 150
alien_message = "GAME STARTS..."

def create_satellites():
    global start_time, satellites
    satellites.clear()
    for i in range(number_of_satellites):
        satellite = Actor("satellites")
        satellite.pos = randint(50, 750), randint(50, 550)
        satellites.append(satellite)
    start_time = time()

def place_player():
    player.x = random.randint(50, 750)
    player.y = random.randint(50, 550)

def draw():
    screen.clear()

    if current_game == "menu":
        screen.fill("white")
        screen.draw.text("Choose one", center=(400, 50), fontsize=50, color="black")
        game1.draw()
        game2.draw()
        game3.draw()

    elif current_game == "cookie":
        screen.fill("white")
        cookie.draw()
        screen.draw.text(str(messages), center=(400, 50), fontsize=60, color="black")

    elif current_game == "satellites":
        screen.blit("space", (0, 0))
        number = 1
        for satellite in satellites:
            satellite.draw()
            screen.draw.text(str(number), (satellite.x, satellite.y + 20))
            number += 1

        for line in lines:
            screen.draw.line(line[0], line[1], (255, 255, 255))

        total_time = time() - start_time
        screen.draw.text(str(round(total_time, 1)), (10, 10), fontsize=30)

        if next_satellites == number_of_satellites:
            screen.draw.text("Good job, you won!", center=(400, 300), fontsize=60, color="white")

    elif current_game == "aliens":
        screen.fill("brown")
        player.draw()
        screen.draw.text(alien_message, center=(400, 50), fontsize=40, color="black")

def on_mouse_down(pos):
    global current_game, messages, next_satellites, lines, alien_message

    if current_game == "menu":
        if game3.collidepoint(pos):
            current_game = "cookie"
            messages = 0

        elif game1.collidepoint(pos):
            current_game = "satellites"
            next_satellites = 0
            lines = []
            create_satellites()

        elif game2.collidepoint(pos):
            current_game = "aliens"
            alien_message = "GAME STARTS..."
            place_player()

    elif current_game == "cookie":
        if cookie.collidepoint(pos):
            messages += 1

    elif current_game == "satellites":
        if next_satellites < number_of_satellites:
            if satellites[next_satellites].collidepoint(pos):
                if next_satellites:
                    lines.append((satellites[next_satellites - 1].pos, satellites[next_satellites].pos))
                next_satellites += 1
            else:
                next_satellites = 0
                lines = []

    elif current_game == "aliens":
        if player.collidepoint(pos):
            alien_message = "GOOD SHOT"
            place_player()
        else:
            alien_message = "YOU MISSED. TRY AGAIN"

pgzrun.go()
