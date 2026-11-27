import random
import pygame

pygame.init()
pygame.mouse.set_visible(False)

screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN | pygame.SCALED, vsync=1)
clock = pygame.time.Clock()
fonte = pygame.font.Font(None, 80)

CorCobra = (0, 128, 0)
CorComida = (220, 30, 30)
CorTexto = (0, 0, 0)
Celula = 40
Colunas = 1280 // Celula
Linhas = 720 // Celula
IntervaloMovimento = 0.1

DESLOCAMENTOS = {
    "DIREITA": (1, 0),
    "ESQUERDA": (-1, 0),
    "CIMA": (0, -1),
    "BAIXO": (0, 1),
}

DIRECOES_OPOSTAS = {
    "DIREITA": "ESQUERDA",
    "ESQUERDA": "DIREITA",
    "CIMA": "BAIXO",
    "BAIXO": "CIMA",
}

cobra = [(16, 9)]
direcao = "DIREITA"
proxima_direcao = "DIREITA"
tempo = 0.0
game_over = False


def nova_comida():
    while True:
        posicao = (random.randrange(Colunas), random.randrange(Linhas))
        if posicao not in cobra:
            return posicao


comida = nova_comida()

running = True

while running:
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE and game_over:
                cobra = [(16, 9)]
                direcao = "DIREITA"
                proxima_direcao = "DIREITA"
                comida = nova_comida()
                game_over = False
            elif event.key == pygame.K_d and direcao != DIRECOES_OPOSTAS["DIREITA"]:
                proxima_direcao = "DIREITA"
            elif event.key == pygame.K_a and direcao != DIRECOES_OPOSTAS["ESQUERDA"]:
                proxima_direcao = "ESQUERDA"
            elif event.key == pygame.K_w and direcao != DIRECOES_OPOSTAS["CIMA"]:
                proxima_direcao = "CIMA"
            elif event.key == pygame.K_s and direcao != DIRECOES_OPOSTAS["BAIXO"]:
                proxima_direcao = "BAIXO"

    if not game_over:
        tempo += dt

        if tempo >= IntervaloMovimento:
            tempo -= IntervaloMovimento
            direcao = proxima_direcao

            dx, dy = DESLOCAMENTOS[direcao]
            x, y = cobra[0]
            nova_cabeca = ((x + dx) % Colunas, (y + dy) % Linhas)

            if nova_cabeca in cobra[:-1]:
                game_over = True
            else:
                cobra.insert(0, nova_cabeca)

                if nova_cabeca == comida:
                    comida = nova_comida()
                else:
                    cobra.pop()

    screen.fill("white")

    centro = (comida[0] * Celula + Celula // 2, comida[1] * Celula + Celula // 2)
    pygame.draw.circle(screen, CorComida, centro, Celula // 3)

    for x, y in cobra:
        pygame.draw.rect(screen, CorCobra, (x * Celula, y * Celula, Celula, Celula))

    if game_over:
        texto = fonte.render("Espcaço para reiniciar", True, CorTexto)
        screen.blit(texto, texto.get_rect(center=(640, 360)))

    pygame.display.flip()

pygame.quit()
