import random  # Importa o módulo usado para sortear a posição da comida.
import pygame  # Importa o Pygame, que cuida da janela, dos desenhos e do teclado.

pygame.init()  # Inicializa os módulos do Pygame.
pygame.mouse.set_visible(False)  # Esconde o ponteiro do mouse durante o jogo.

screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN | pygame.SCALED, vsync=1)  # Cria uma tela lógica de 1280 por 720, em tela cheia e com escala; solicita sincronização com o monitor.
clock = pygame.time.Clock()  # Cria o relógio usado para limitar os quadros e medir o tempo.
fonte = pygame.font.Font(None, 80)  # Usa a fonte padrão do Pygame com tamanho 80.

CorCobra = (0, 128, 0)  # Cor verde da cobra no formato RGB: vermelho, verde e azul.
CorComida = (220, 30, 30)  # Cor vermelha da comida.
CorTexto = (0, 0, 0)  # Cor preta do texto.
Celula = 40  # Cada célula do tabuleiro mede 40 por 40 pixels.
Colunas = 1280 // Celula  # Divisão inteira: o tabuleiro tem 32 colunas.
Linhas = 720 // Celula  # Divisão inteira: o tabuleiro tem 18 linhas.
IntervaloMovimento = 0.1  # A cobra avança uma célula a cada 0,1 segundo.

DESLOCAMENTOS = {  # Dicionário que associa cada direção à mudança nas coordenadas (x, y).
    "DIREITA": (1, 0),  # Para a direita: aumenta x em uma célula.
    "ESQUERDA": (-1, 0),  # Para a esquerda: diminui x em uma célula.
    "CIMA": (0, -1),  # Para cima: diminui y, pois a origem da tela fica no canto superior esquerdo.
    "BAIXO": (0, 1),  # Para baixo: aumenta y em uma célula.
}  # Encerra o dicionário de deslocamentos.

DIRECOES_OPOSTAS = {  # Dicionário usado para impedir uma inversão imediata do movimento.
    "DIREITA": "ESQUERDA",  # O sentido oposto à direita é a esquerda.
    "ESQUERDA": "DIREITA",  # O sentido oposto à esquerda é a direita.
    "CIMA": "BAIXO",  # O sentido oposto a cima é baixo.
    "BAIXO": "CIMA",  # O sentido oposto a baixo é cima.
}  # Encerra o dicionário de direções opostas.

cobra = [(16, 9)]  # Lista das partes da cobra; começa com uma parte na coluna 16 e linha 9. O índice 0 é a cabeça.
direcao = "DIREITA"  # Direção em que a cobra está se movimentando.
proxima_direcao = "DIREITA"  # Direção escolhida pelo teclado, aplicada no próximo movimento.
tempo = 0.0  # Acumulador de tempo, em segundos.
game_over = False  # False significa que a partida ainda não terminou.


def nova_comida():  # Define uma função que encontra uma posição livre para a comida.
    while True:  # Repete o sorteio até encontrar uma célula livre.
        posicao = (random.randrange(Colunas), random.randrange(Linhas))  # Sorteia uma coluna de 0 a 31 e uma linha de 0 a 17, formando uma tupla (x, y).
        if posicao not in cobra:  # Verifica se a posição sorteada não está ocupada pela cobra.
            return posicao  # Devolve a posição livre e encerra a função.


comida = nova_comida()  # Chama a função e guarda a posição da primeira comida.

running = True  # Controla se o programa deve continuar aberto.

while running:  # Laço principal: repete enquanto running for True.
    dt = clock.tick(60) / 1000.0  # Limita a cerca de 60 quadros por segundo e converte o tempo decorrido de milissegundos para segundos.

    for event in pygame.event.get():  # Percorre os eventos pendentes, como teclas pressionadas e pedidos para fechar a janela.
        if event.type == pygame.QUIT:  # Verifica se o sistema pediu para fechar a janela.
            running = False  # Solicita a saída do laço principal.

        if event.type == pygame.KEYDOWN:  # Verifica se o evento é uma tecla sendo pressionada.
            if event.key == pygame.K_ESCAPE:  # Verifica se a tecla pressionada é Esc.
                running = False  # Solicita o encerramento do jogo.
            elif event.key == pygame.K_SPACE and game_over:  # Permite reiniciar com Espaço somente depois de perder.
                cobra = [(16, 9)]  # Recria a cobra com uma única parte na posição inicial.
                direcao = "DIREITA"  # Restaura a direção inicial do movimento.
                proxima_direcao = "DIREITA"  # Restaura também a direção aguardando aplicação.
                comida = nova_comida()  # Sorteia uma comida para a nova partida.
                game_over = False  # Libera novamente o movimento da cobra.
            elif event.key == pygame.K_d and direcao != DIRECOES_OPOSTAS["DIREITA"]:  # Aceita D para ir à direita se a direção atual não for esquerda.
                proxima_direcao = "DIREITA"  # Guarda direita para o próximo movimento.
            elif event.key == pygame.K_a and direcao != DIRECOES_OPOSTAS["ESQUERDA"]:  # Aceita A para ir à esquerda se a direção atual não for direita.
                proxima_direcao = "ESQUERDA"  # Guarda esquerda para o próximo movimento.
            elif event.key == pygame.K_w and direcao != DIRECOES_OPOSTAS["CIMA"]:  # Aceita W para subir se a direção atual não for baixo.
                proxima_direcao = "CIMA"  # Guarda cima para o próximo movimento.
            elif event.key == pygame.K_s and direcao != DIRECOES_OPOSTAS["BAIXO"]:  # Aceita S para descer se a direção atual não for cima.
                proxima_direcao = "BAIXO"  # Guarda baixo para o próximo movimento.

    if not game_over:  # Atualiza o estado da partida somente enquanto ela não terminou.
        tempo += dt  # Soma ao acumulador o tempo decorrido neste quadro.

        if tempo >= IntervaloMovimento:  # Verifica se já passou tempo suficiente para a cobra avançar.
            tempo -= IntervaloMovimento  # Desconta um intervalo, preservando eventual sobra de tempo.
            direcao = proxima_direcao  # Aplica a direção escolhida pelo teclado.

            dx, dy = DESLOCAMENTOS[direcao]  # Obtém o deslocamento horizontal (dx) e vertical (dy) da direção atual.
            x, y = cobra[0]  # Obtém a coluna e a linha da cabeça atual.
            nova_cabeca = ((x + dx) % Colunas, (y + dy) % Linhas)  # Calcula a nova cabeça; o operador % faz a cobra reaparecer no lado oposto ao atravessar uma borda.

            if nova_cabeca in cobra[:-1]:  # Verifica colisão com o corpo, excluindo a última parte, que sairá neste movimento sem comida.
                game_over = True  # Encerra a partida caso a cabeça alcance o próprio corpo.
            else:  # Se não houve colisão, executa o movimento.
                cobra.insert(0, nova_cabeca)  # Insere a nova cabeça no início da lista.

                if nova_cabeca == comida:  # Verifica se a cabeça chegou à posição da comida.
                    comida = nova_comida()  # Sorteia outra comida; como a cauda não é removida, a cobra cresce uma parte.
                else:  # Se a cobra não comeu neste movimento...
                    cobra.pop()  # Remove a última parte, mantendo o comprimento da cobra.

    screen.fill("white")  # Limpa o quadro anterior pintando toda a tela de branco.

    centro = (comida[0] * Celula + Celula // 2, comida[1] * Celula + Celula // 2)  # Converte a posição da comida de células para pixels e encontra o centro da célula.
    pygame.draw.circle(screen, CorComida, centro, Celula // 3)  # Desenha a comida como um círculo vermelho com raio de 13 pixels.

    for x, y in cobra:  # Percorre as coordenadas de todas as partes da cobra.
        pygame.draw.rect(screen, CorCobra, (x * Celula, y * Celula, Celula, Celula))  # Desenha cada parte como um quadrado verde de 40 por 40 pixels.

    if game_over:  # Verifica se a partida terminou para mostrar a mensagem.
        texto = fonte.render("Espcaço para reiniciar", True, CorTexto)  # Cria a imagem do texto; True ativa a suavização das letras.
        screen.blit(texto, texto.get_rect(center=(640, 360)))  # Desenha o texto centralizado no ponto (640, 360), o centro da tela lógica.

    pygame.display.flip()  # Apresenta na tela o quadro que acabou de ser desenhado.

pygame.quit()  # Libera os recursos do Pygame depois que o laço principal termina.
