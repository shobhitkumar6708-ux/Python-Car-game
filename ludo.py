import pygame
import random
import math
import sys

pygame.init()

WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Advanced Mobile Ludo")

clock = pygame.time.Clock()
FPS = 60

# COLORS
WHITE = (255,255,255)
BLACK = (20,20,20)
RED = (220,50,50)
GREEN = (50,180,90)
BLUE = (50,100,255)
YELLOW = (255,220,0)
GRAY = (210,210,210)
LIGHT = (240,240,240)

font = pygame.font.SysFont("Arial", 24, bold=True)
big_font = pygame.font.SysFont("Arial", 40, bold=True)

# BOARD CELLS
CELL = 50
BOARD_X = 150
BOARD_Y = 50

# PATH
path = []

# Bottom path
for i in range(6):
    path.append((BOARD_X + 6*CELL, BOARD_Y + (14-i)*CELL))
for i in range(6):
    path.append((BOARD_X + (5-i)*CELL, BOARD_Y + 8*CELL))
for i in range(6):
    path.append((BOARD_X, BOARD_Y + (7-i)*CELL))
for i in range(6):
    path.append((BOARD_X + (i)*CELL, BOARD_Y + 6*CELL))
for i in range(6):
    path.append((BOARD_X + 6*CELL, BOARD_Y + i*CELL))
for i in range(6):
    path.append((BOARD_X + (7+i)*CELL, BOARD_Y + 6*CELL))
for i in range(6):
    path.append((BOARD_X + 14*CELL, BOARD_Y + (i)*CELL))
for i in range(6):
    path.append((BOARD_X + (13-i)*CELL, BOARD_Y + 8*CELL))

# PLAYER DATA
players = {
    "RED": {
        "color": RED,
        "tokens": [0,0,0,0],
        "home": [(220,620),(300,620),(220,700),(300,700)]
    },
    "GREEN": {
        "color": GREEN,
        "tokens": [0,0,0,0],
        "home": [(700,620),(780,620),(700,700),(780,700)]
    },
    "YELLOW": {
        "color": YELLOW,
        "tokens": [0,0,0,0],
        "home": [(220,140),(300,140),(220,220),(300,220)]
    },
    "BLUE": {
        "color": BLUE,
        "tokens": [0,0,0,0],
        "home": [(700,140),(780,140),(700,220),(780,220)]
    }
}

turns = ["RED","GREEN","YELLOW","BLUE"]
turn_index = 0
current_turn = turns[turn_index]

selected_token = 0
dice_value = 1
winner = None

roll_button = pygame.Rect(820,350,140,60)

safe_positions = [1,9,14,22,27,35,40,48]


def draw_text(text,font_obj,color,x,y):
    txt = font_obj.render(text,True,color)
    screen.blit(txt,(x,y))


def draw_board():
    screen.fill(LIGHT)

    # Homes
    pygame.draw.rect(screen, RED, (150,550,250,250), border_radius=20)
    pygame.draw.rect(screen, GREEN, (600,550,250,250), border_radius=20)
    pygame.draw.rect(screen, YELLOW, (150,50,250,250), border_radius=20)
    pygame.draw.rect(screen, BLUE, (600,50,250,250), border_radius=20)

    # Center
    pygame.draw.polygon(screen, WHITE, [
        (500,300),
        (650,450),
        (500,600),
        (350,450)
    ])

    # Path cells
    for i,(x,y) in enumerate(path):
        pygame.draw.rect(screen, WHITE, (x,y,CELL,CELL), border_radius=10)
        pygame.draw.rect(screen, BLACK, (x,y,CELL,CELL),2,border_radius=10)

        if i in safe_positions:
            pygame.draw.circle(screen, GRAY, (x+25,y+25), 10)

    draw_text("LUDO", big_font, BLACK, 430, 390)


def draw_tokens():
    for name,data in players.items():
        for i,pos in enumerate(data["tokens"]):

            if pos == 0:
                x,y = data["home"][i]
            else:
                x,y = path[(pos-1)%len(path)]

            pygame.draw.circle(screen, WHITE, (x+25,y+25), 23)
            pygame.draw.circle(screen, data["color"], (x+25,y+25), 20)
            pygame.draw.circle(screen, BLACK, (x+25,y+25), 20,2)

            num = font.render(str(i+1),True,BLACK)
            screen.blit(num,(x+18,y+14))


def draw_ui():
    pygame.draw.rect(screen, BLACK, (780,250,190,250), border_radius=20)

    pygame.draw.rect(screen, GREEN, roll_button, border_radius=15)
    draw_text("ROLL", font, WHITE, 855, 367)

    pygame.draw.rect(screen, WHITE, (830,130,90,90), border_radius=15)
    pygame.draw.rect(screen, BLACK, (830,130,90,90),3,border_radius=15)

    draw_text(str(dice_value), big_font, BLACK, 860, 145)

    draw_text("TURN", font, WHITE, 840, 240)
    draw_text(current_turn, font, players[current_turn]["color"], 820, 280)

    draw_text("TOKEN", font, WHITE, 830, 440)
    draw_text(str(selected_token+1), font, YELLOW, 870, 470)

    if winner:
        pygame.draw.rect(screen, WHITE, (320,330,350,120), border_radius=20)
        draw_text(f"{winner} WINS!", big_font, players[winner]["color"], 380, 370)


def roll_dice():
    return random.randint(1,6)


def next_turn():
    global turn_index,current_turn

    turn_index += 1

    if turn_index >= len(turns):
        turn_index = 0

    current_turn = turns[turn_index]


def move_token(player,index,steps):
    global winner

    tokens = players[player]["tokens"]

    if tokens[index] == 0:
        if steps == 6:
            tokens[index] = 1
    else:
        tokens[index] += steps

    if tokens[index] >= len(path):
        winner = player

    check_kill(player,index)


def check_kill(player,index):
    current_pos = players[player]["tokens"][index]

    if current_pos in safe_positions or current_pos == 0:
        return

    for other_name,other_data in players.items():
        if other_name != player:
            for i,pos in enumerate(other_data["tokens"]):
                if pos == current_pos:
                    other_data["tokens"][i] = 0


running = True

while running:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                selected_token = 0
            if event.key == pygame.K_2:
                selected_token = 1
            if event.key == pygame.K_3:
                selected_token = 2
            if event.key == pygame.K_4:
                selected_token = 3

        if event.type == pygame.MOUSEBUTTONDOWN:

            if roll_button.collidepoint(event.pos) and not winner:

                dice_value = roll_dice()

                move_token(current_turn, selected_token, dice_value)

                if dice_value != 6:
                    next_turn()

    draw_board()
    draw_tokens()
    draw_ui()

    pygame.display.update()

pygame.quit()
sys.exit()