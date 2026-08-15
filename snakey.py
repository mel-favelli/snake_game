import pygame
import random

pygame.init()

WIDTH = 400
HEIGHT = 200

SNAKE_SIZE = 10
GREEN = (0, 100, 0)
RED = (200, 0, 0)

snake_x = WIDTH // 2
snake_y = HEIGHT // 2

# The snake starts without moving
snake_dx = 0
snake_dy = 0
snake_body = []
snake_length = 1

food_x = random.randrange(0, WIDTH, SNAKE_SIZE)
food_y = random.randrange(0, HEIGHT, SNAKE_SIZE)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT and snake_dx != SNAKE_SIZE:
                snake_dx = -SNAKE_SIZE
                snake_dy = 0

            elif event.key == pygame.K_RIGHT and snake_dx != -SNAKE_SIZE:
                snake_dx = SNAKE_SIZE
                snake_dy = 0

            elif event.key == pygame.K_UP and snake_dy != SNAKE_SIZE:
                snake_dx = 0
                snake_dy = -SNAKE_SIZE

            elif event.key == pygame.K_DOWN and snake_dy != -SNAKE_SIZE:
                snake_dx = 0
                snake_dy = SNAKE_SIZE

            

    # move once during every game-loop cycle
    snake_x += snake_dx
    snake_y += snake_dy


    # wrap the snake around the screen
    if snake_x < 0:
        snake_x = WIDTH - SNAKE_SIZE

    elif snake_x >= WIDTH:
        snake_x = 0

    if snake_y < 0:
        snake_y = HEIGHT - SNAKE_SIZE

    elif snake_y >= HEIGHT:
        snake_y = 0

    # check if the snake touched the food
    if snake_x == food_x and snake_y == food_y:
        food_x = random.randrange(0, WIDTH, SNAKE_SIZE)
        food_y = random.randrange(0, HEIGHT, SNAKE_SIZE)
        snake_length += 1

    # add the head's current position to the body
    snake_head = [snake_x, snake_y]
    snake_body.append(snake_head)

    # remove the oldest segment if the body is too long
    if len(snake_body) > snake_length:
        del snake_body[0]

    if snake_head in snake_body[:-1]:
        running = False

    screen.fill((20, 20, 20))

    # draw the food
    pygame.draw.rect(
        screen,
        RED,
        (food_x, food_y, SNAKE_SIZE, SNAKE_SIZE)
    )

    # draw the snake
    for segment in snake_body:
        pygame.draw.rect(
            screen,
            GREEN,
            (segment[0], segment[1], SNAKE_SIZE, SNAKE_SIZE)
    )


    pygame.display.update()
    clock.tick(10)

pygame.quit()