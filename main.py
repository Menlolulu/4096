# Example file showing a basic pygame "game loop"
import pygame
import random
import copy

pygame.init()

SCREEN_SIZE=400
TILE_SIZE = SCREEN_SIZE/4

TILE_FONT = pygame.font.SysFont("Arial", int(TILE_SIZE / 3))

# pygame setupbl
screen = pygame.display.set_mode((SCREEN_SIZE,SCREEN_SIZE ))
clock = pygame.time.Clock()
running = True

numbers = [
    0,0,0,0,
    0,0,0,0,
    0,2,0,4096,
    0,0,0,0,
]


def player_won():
    if 4096 in numbers:
        return True
    else: return False

def player_lost():
    global numbers
    if not board_is_full():
        return False
    numbers_backup = copy.copy(numbers)
    move_left()
    if numbers != numbers_backup:
        numbers = numbers_backup
        return False
    move_right()
    if numbers != numbers_backup:
        numbers = numbers_backup
        return False
    move_down()
    if numbers != numbers_backup:
        numbers = numbers_backup
        return False
    move_up()
    if numbers != numbers_backup:
        numbers = numbers_backup
        return False
    return True
    
def board_is_full():
    global numbers
    if 0 in numbers:
        return False
    else: return True

def spawn_new_tile():
    global numbers
    if not board_is_full():
        index = random.randint(0,15)
        while numbers[index] != 0:
            index = random.randint(0,15)
        numbers[index] = 2

def move_left():
    global numbers
    for x in range(4):
        for y in range(4):
            if not x == 0:
                value = numbers[y * 4 + x]
                new_x = x - 1
                while numbers[y * 4 + new_x] == 0 and new_x > 0:
                    if numbers[y * 4 + new_x - 1] == 0 or numbers[y * 4 + new_x - 1] == value:
                        new_x = new_x - 1
                    else:
                        break
                other_value = numbers[y * 4 + new_x]
                if value != 0 and other_value == 0:
                    numbers[y * 4 + new_x] = value
                    numbers[y * 4 + x] = 0
                if value == other_value:
                    numbers[y * 4 + new_x] = value * 2
                    numbers[y * 4 + x] = 0
    spawn_new_tile()

def move_up():
    global numbers
    for x in range(4):
        for y in range(4):
            if not y == 0:
                value = numbers[y * 4 + x]
                new_y = y - 1
                while numbers[new_y * 4 + x] == 0 and new_y > 0:
                    if numbers[(new_y - 1) * 4 + x] == 0 or numbers[(new_y - 1) * 4 + x] == value:
                        new_y = new_y - 1
                    else:
                        break
                other_value = numbers[new_y * 4 + x]
                if value != 0 and other_value == 0:
                    numbers[new_y * 4 + x] = value
                    numbers[y * 4 + x] = 0
                if value == other_value:
                    numbers[new_y * 4 + x] = value * 2
                    numbers[y * 4 + x] = 0
    spawn_new_tile()

def move_down():
    global numbers
    for x in range(4):
        for y in range(3, -1, -1):
            if not y == 3:
                value = numbers[y * 4 + x]
                new_y = y + 1
                while numbers[new_y * 4 + x] == 0 and new_y < 3:
                    if numbers[(new_y + 1) * 4 + x] == 0 or numbers[(new_y + 1) * 4 + x] == value:
                        new_y = new_y + 1
                    else:
                        break
                other_value = numbers[new_y * 4 + x]
                if value != 0 and other_value == 0:
                    numbers[new_y * 4 + x] = value
                    numbers[y * 4 + x] = 0
                if value == other_value:
                    numbers[new_y * 4 + x] = value * 2
                    numbers[y * 4 + x] = 0
    spawn_new_tile()
    
def move_right():
    global numbers
    for x in range(3, -1, -1):
        for y in range(4):
            if not x == 3:
                value = numbers[y * 4 + x]
                new_x = x + 1
                while numbers[y * 4 + new_x] == 0 and new_x < 3:
                    if numbers[y * 4 + new_x + 1] == 0 or numbers[y * 4 + new_x + 1] == value:
                        new_x = new_x + 1
                    else:
                        break
                other_value = numbers[y * 4 + new_x]
                if value != 0 and other_value == 0:
                    numbers[y * 4 + new_x] = value
                    numbers[y * 4 + x] = 0
                if value == other_value:
                    numbers[y * 4 + new_x] = value * 2
                    numbers[y * 4 + x] = 0
    spawn_new_tile()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            move_left()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            move_up()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            move_down()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            move_right()
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")

    # RENDER YOUR GAME HERE
    for x in range(4):
        for y in range(4):
            value = numbers[y * 4 + x]
            if value == 2:
                color = "#88A9C6"
            elif value == 4:
                color = "#586b7c"
            elif value == 8:
                color = "#204e6f"
            elif value == 16:
                color = "#f5dd70"
            elif value == 32:
                color = "#f5bd70"
            elif value == 64:
                color = "#BB9356"
            elif value == 128:
                color = "#FF8181"
            elif value == 256:
                color = "#AF5353D9"
            elif value == 512:
                color = "#632424"
            elif value == 1024:
                color = "#41FFAD"
            elif value == 2048:
                color = "#3DB56D"
            elif value == 4096:
                color = "#005655"
            elif value == 0:
                # no tile
                color = "white"
            else:
                # tile not found
                color ="#c30073"
            pygame.draw.rect(screen,color,(x*100,y*100,TILE_SIZE,TILE_SIZE))
            if not value == 0:
                text_image = TILE_FONT.render(str(value), False, "white")
                screen.blit(text_image, (
                    x*100 + TILE_SIZE/2 - text_image.get_width() / 2,
                    y*100  + TILE_SIZE/2 - text_image.get_height() /2
                ))
    
    # draw GAME OVER if you lost
    if player_won():
        game_win = TILE_FONT.render("YOU WIN", False, "green")
        screen.blit(game_win, (
            SCREEN_SIZE / 2 - game_win.get_width() / 2,
            SCREEN_SIZE / 2 - game_win.get_height() /2
        ))   
    if player_lost():
        game_over = TILE_FONT.render("GAME OVER", False, "red")
        screen.blit(game_over, (
            SCREEN_SIZE / 2 - game_over.get_width() / 2,
            SCREEN_SIZE / 2 - game_over.get_height() /2
        ))
    
    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()