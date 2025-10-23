import pygame
import random
import os


WIDTH = 600
HEIGHT = 400
BALL_RADIUS = 20
PAD_WIDTH = 8
PAD_HEIGHT = 80
HALF_PAD_HEIGHT = PAD_HEIGHT // 2
HALF_PAD_WIDTH = PAD_WIDTH // 2

# Cores
GREEN = (34, 139, 34)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 215, 0)
BLUE = (0, 120, 255)


TIME1_INICIAL = "FLA"
TIME2_INICIAL = "PAL"

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Futebol - Flamengo vs Palmeiras")


sound_gol_palmeiras = pygame.mixer.Sound(os.path.join("assets", "sounds", "gol_palmeiras.mp3"))
sound_gol_flamengo = pygame.mixer.Sound(os.path.join("assets", "sounds", "gol_flamengo.mp3"))

sound_gol_palmeiras.set_volume(0.25)
sound_gol_flamengo.set_volume(0.25)


ball_img = pygame.image.load(os.path.join("assets", "images", "soccer_ball.png"))
ball_img = pygame.transform.scale(ball_img, (BALL_RADIUS * 2, BALL_RADIUS * 2))


ball_pos = [WIDTH / 2, HEIGHT / 2]
ball_vel = [0, 0]
paddle1_pos = [HALF_PAD_WIDTH, HEIGHT // 2]
paddle2_pos = [WIDTH - HALF_PAD_WIDTH, HEIGHT // 2]
paddle1_vel = 0
paddle2_vel = 0
l_score = 0
r_score = 0
paused = False


game_state = "MENU" 


def ball_init(right):
    """Inicializa a bola com velocidade aleatória e 20% mais rápida"""
    global ball_pos, ball_vel
    ball_pos = [WIDTH / 2, HEIGHT / 2]
    horz = random.uniform(2.4, 4.8) 
    vert = random.uniform(1.2, 3.6) 

    if not right:
        horz = -horz

    ball_vel = [horz, -vert]

ball_init(random.choice([True, False]))

def toggle_pause():
    """Alterna entre pausar e despausar o jogo"""
    global paused
    paused = not paused

def update_paddles():
    """Atualiza as posições das paddles"""
    global paddle1_pos, paddle2_pos

    if 0 < paddle1_pos[1] + paddle1_vel < HEIGHT:
        paddle1_pos[1] += paddle1_vel

    if 0 < paddle2_pos[1] + paddle2_vel < HEIGHT:
        paddle2_pos[1] += paddle2_vel


def draw_menu():
    """Desenha a tela de menu e os comandos de controle"""
    screen.fill(BLACK) 
    
    title_font = pygame.font.Font(None, 74)
    menu_font = pygame.font.Font(None, 36)
    
    
    title_text = title_font.render("PONG FUTEBOL", True, RED)
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 4))
    screen.blit(title_text, title_rect)

    
    start_text = menu_font.render("Pressione ENTER para Jogar", True, WHITE)
    start_rect = start_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(start_text, start_rect)

    
    commands = [
        "JOGADOR 1 (FLA): W (Cima), S (Baixo)",
        "JOGADOR 2 (PAL): UP (Cima), DOWN (Baixo)",
        "P: Pausar/Despausar"
    ]
    
    y_offset = HEIGHT * 3 // 4
    for cmd in commands:
        cmd_text = menu_font.render(cmd, True, WHITE)
        cmd_rect = cmd_text.get_rect(center=(WIDTH // 2, y_offset))
        screen.blit(cmd_text, cmd_rect)
        y_offset += 30

    pygame.display.flip()

def draw():
    """Desenha os elementos do jogo (campo, paddles, placar, bola)"""
    global ball_pos, ball_vel, paddle1_pos, paddle2_pos, l_score, r_score

    screen.fill(GREEN)

    
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 3)
    pygame.draw.circle(screen, WHITE, (WIDTH // 2, HEIGHT // 2), 50, 3)
    pygame.draw.rect(screen, WHITE, (0, 50, 60, HEIGHT - 100), 3)
    pygame.draw.rect(screen, WHITE, (WIDTH - 60, 50, 60, HEIGHT - 100), 3)

    
    for i in range(0, PAD_HEIGHT, 10):
        
        color1 = RED if i % 20 == 0 else BLACK 
        
        color2 = WHITE if i % 20 == 0 else GREEN
        
        pygame.draw.rect(screen, color1, (paddle1_pos[0] - HALF_PAD_WIDTH, paddle1_pos[1] - HALF_PAD_HEIGHT + i, PAD_WIDTH, 10))
        pygame.draw.rect(screen, color2, (paddle2_pos[0] - HALF_PAD_WIDTH, paddle2_pos[1] - HALF_PAD_HEIGHT + i, PAD_WIDTH, 10))

    if not paused:
       
        ball_pos[0] += ball_vel[0]
        ball_pos[1] += ball_vel[1]

        
        if ball_pos[1] <= BALL_RADIUS or ball_pos[1] >= HEIGHT - BALL_RADIUS:
            ball_vel[1] = -ball_vel[1]

       
        if ball_pos[0] <= BALL_RADIUS + PAD_WIDTH:
            if paddle1_pos[1] - HALF_PAD_HEIGHT <= ball_pos[1] <= paddle1_pos[1] + HALF_PAD_HEIGHT:
                ball_vel[0] = -ball_vel[0] * 1.25
                ball_vel[1] *= 1.25
            else:
                r_score += 1
                sound_gol_palmeiras.play() # Gol do Palmeiras
                ball_init(True)

        if ball_pos[0] >= WIDTH - BALL_RADIUS - PAD_WIDTH:
            if paddle2_pos[1] - HALF_PAD_HEIGHT <= ball_pos[1] <= paddle2_pos[1] + HALF_PAD_HEIGHT:
                ball_vel[0] = -ball_vel[0] * 1.25
                ball_vel[1] *= 1.25
            else:
                l_score += 1
                sound_gol_flamengo.play() # Gol do Flamengo
                ball_init(False)

    
    screen.blit(ball_img, (ball_pos[0] - BALL_RADIUS, ball_pos[1] - BALL_RADIUS))

   
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"{TIME1_INICIAL} {l_score} - {r_score} {TIME2_INICIAL}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    # Pausa
    if paused:
        pause_font = pygame.font.Font(None, 40)
        pause_text = pause_font.render("JOGO PAUSADO", True, RED)
        screen.blit(pause_text, (WIDTH // 2 - pause_text.get_width() // 2, HEIGHT // 2 - pause_text.get_height() // 2))

    pygame.display.flip()

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.KEYDOWN:
            
            if game_state == "MENU" and event.key == pygame.K_RETURN:
                game_state = "GAME"
            
            elif game_state == "GAME" and event.key == pygame.K_p:
                toggle_pause() 

    keys = pygame.key.get_pressed()

    if game_state == "MENU":
        draw_menu() # Desenha o menu
        
    elif game_state == "GAME":
        if not paused: 
            
            paddle1_vel = -6 if keys[pygame.K_w] else (6 if keys[pygame.K_s] else 0)
            paddle2_vel = -6 if keys[pygame.K_UP] else (6 if keys[pygame.K_DOWN] else 0)
            update_paddles()

        draw() 

    clock.tick(60)

pygame.quit()