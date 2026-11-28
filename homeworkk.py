import pygame
import random

pygame.init()

WIDTH, HEIGHT = 900, 500
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fruit Catcher")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont("comicsans", 30)

basket_img = pygame.image.load("basket.png").convert_alpha()
fruit_img = pygame.image.load("fruit074293.png").convert_alpha()

basket_img = pygame.transform.scale(basket_img, (145, 155))
fruit_img = pygame.transform.scale(fruit_img, (42, 50))

VEL = 7
FALL_SPEED = 4 


def main():
    global FALL_SPEED
    basket = pygame.Rect(375, 345, 145, 155)
    fruit = pygame.Rect(random.randint(0, 858), -50, 42, 50)

    score = 0
    lives = 3
    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            basket.x -= VEL

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            basket.x += VEL

        basket.x = max(0, min(WIDTH - basket.width, basket.x))

        fruit.y += FALL_SPEED

        catch_area = pygame.Rect(
            basket.x + 15, basket.y + 55, 115, 22
        )

        if fruit.colliderect(catch_area):
            score += 1
            fruit.x = random.randint(0, WIDTH - 42)
            fruit.y = -50
            FALL_SPEED = 4 + score // 8

        elif fruit.top > HEIGHT:
            lives -= 1
            fruit.x = random.randint(0, WIDTH - 42)
            fruit.y = -50

        SCREEN.fill((25, 35, 75))


        SCREEN.blit(fruit_img, fruit)
        SCREEN.blit(basket_img, basket)

        # Score and lives
        SCREEN.blit(FONT.render(f"Score: {score}", True, "white"),(20, 15))

        SCREEN.blit( FONT.render(f"Lives: {lives}", True, "white"),(750, 15))

        pygame.display.update()

        if lives <= 0:
            running = False

    SCREEN.fill((15, 20, 45))

    title = FONT.render("GAME OVER!", True, "red")
    result = FONT.render(f"Final Score: {score}", True, "white")
    exit_text = FONT.render("Press any key to exit", True, "white")

    SCREEN.blit(title, (365, 180))
    SCREEN.blit(result, (350, 230))
    SCREEN.blit(exit_text, (330, 280))

    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                waiting = False

    return False


main()
pygame.quit()
