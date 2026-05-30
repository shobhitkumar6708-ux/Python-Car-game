import pygame
import random
import sys

# Initialize
pygame.init()

# Screen
WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Advanced Car Racing Game")

# Clock
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
BLUE = (30, 144, 255)
GRAY = (60, 60, 60)
GREEN = (34, 139, 34)
YELLOW = (255, 215, 0)

# Fonts
font = pygame.font.SysFont("Arial", 28, bold=True)
big_font = pygame.font.SysFont("Arial", 45, bold=True)

# Road
road_x = 100
road_width = 300

# Player car
car_width = 50
car_height = 90

player_x = WIDTH // 2 - car_width // 2
player_y = HEIGHT - 120
player_speed = 7

# Road animation
line_y = 0

# Score
score = 0

# Game state
game_over = False

# Enemy cars
enemy_cars = []

for i in range(3):
    enemy_x = random.randint(road_x + 10, road_x + road_width - 60)
    enemy_y = random.randint(-700, -100)

    enemy_cars.append({
        "x": enemy_x,
        "y": enemy_y,
        "speed": random.randint(6, 10),
        "color": random.choice([RED, YELLOW, BLUE])
    })


def reset_game():
    global player_x, score, game_over, enemy_cars

    player_x = WIDTH // 2 - car_width // 2
    score = 0
    game_over = False

    enemy_cars = []

    for i in range(3):
        enemy_x = random.randint(road_x + 10,
                                 road_x + road_width - 60)

        enemy_y = random.randint(-700, -100)

        enemy_cars.append({
            "x": enemy_x,
            "y": enemy_y,
            "speed": random.randint(6, 10),
            "color": random.choice([RED, YELLOW, BLUE])
        })


def draw_road():
    global line_y

    screen.fill(GREEN)

    # Road
    pygame.draw.rect(screen, GRAY,
                     (road_x, 0, road_width, HEIGHT))

    # Side borders
    pygame.draw.line(screen, WHITE,
                     (road_x, 0),
                     (road_x, HEIGHT), 5)

    pygame.draw.line(screen, WHITE,
                     (road_x + road_width, 0),
                     (road_x + road_width, HEIGHT), 5)

    # Moving center lines
    line_y += 10

    if line_y > HEIGHT:
        line_y = 0

    for i in range(0, HEIGHT, 80):
        pygame.draw.rect(screen, WHITE,
                         (WIDTH // 2 - 5, i + line_y, 10, 40))


def draw_player():
    pygame.draw.rect(screen, BLUE,
                     (player_x, player_y,
                      car_width, car_height),
                     border_radius=12)

    pygame.draw.rect(screen, BLACK,
                     (player_x + 10, player_y + 10,
                      30, 20),
                     border_radius=5)

    # Wheels
    pygame.draw.circle(screen, BLACK,
                       (player_x + 8, player_y + 20), 6)
    pygame.draw.circle(screen, BLACK,
                       (player_x + 42, player_y + 20), 6)
    pygame.draw.circle(screen, BLACK,
                       (player_x + 8, player_y + 70), 6)
    pygame.draw.circle(screen, BLACK,
                       (player_x + 42, player_y + 70), 6)


def draw_enemy(car):
    pygame.draw.rect(screen, car["color"],
                     (car["x"], car["y"],
                      car_width, car_height),
                     border_radius=12)

    pygame.draw.rect(screen, BLACK,
                     (car["x"] + 10, car["y"] + 10,
                      30, 20),
                     border_radius=5)

    # Wheels
    pygame.draw.circle(screen, BLACK,
                       (car["x"] + 8, car["y"] + 20), 6)
    pygame.draw.circle(screen, BLACK,
                       (car["x"] + 42, car["y"] + 20), 6)
    pygame.draw.circle(screen, BLACK,
                       (car["x"] + 8, car["y"] + 70), 6)
    pygame.draw.circle(screen, BLACK,
                       (car["x"] + 42, car["y"] + 70), 6)


def show_score():
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (20, 20))


def show_game_over():
    over_text = big_font.render("GAME OVER", True, RED)
    restart_text = font.render(
        "Press SPACE to Restart",
        True,
        WHITE
    )

    screen.blit(over_text, (110, 280))
    screen.blit(restart_text, (120, 350))


# Main game loop
running = True

while running:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Restart
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and game_over:
                reset_game()

    keys = pygame.key.get_pressed()

    if not game_over:

        # Movement
        if keys[pygame.K_LEFT]:
            player_x -= player_speed

        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        # Boundary
        if player_x < road_x + 5:
            player_x = road_x + 5

        if player_x > road_x + road_width - car_width - 5:
            player_x = road_x + road_width - car_width - 5

    # Draw road
    draw_road()

    # Draw player
    draw_player()

    player_rect = pygame.Rect(
        player_x,
        player_y,
        car_width,
        car_height
    )

    # Enemy cars
    for car in enemy_cars:

        if not game_over:
            car["y"] += car["speed"]

        if car["y"] > HEIGHT:
            car["y"] = random.randint(-400, -100)

            car["x"] = random.randint(
                road_x + 10,
                road_x + road_width - 60
            )

            car["speed"] += 0.2

            score += 1

        draw_enemy(car)

        enemy_rect = pygame.Rect(
            car["x"],
            car["y"],
            car_width,
            car_height
        )

        # Collision
        if player_rect.colliderect(enemy_rect):
            game_over = True

    # Score
    show_score()

    # Game over screen
    if game_over:
        show_game_over()

    pygame.display.update()

pygame.quit()
sys.exit()