import os
from random import choice, randint
from sys import exit
import pygame
from pygame.locals import *

pygame.init()

# Diretório base do script (garante funcionamento independente de onde o terminal foi aberto)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Sons (com fallback caso os arquivos de áudio não estejam na pasta assets)
barulho_colisao = None
try:
    pygame.mixer.init()
    caminho_musica = os.path.join(ASSETS_DIR, "BoxCat Games - CPU Talk.mp3")
    caminho_moeda = os.path.join(ASSETS_DIR, "smw_coin.wav")

    if os.path.exists(caminho_musica):
        pygame.mixer.music.set_volume(0.1)
        pygame.mixer.music.load(caminho_musica)
        pygame.mixer.music.play(-1)

    if os.path.exists(caminho_moeda):
        barulho_colisao = pygame.mixer.Sound(caminho_moeda)
except pygame.error:
    pass

# Configurações da tela
largura = 640
altura = 480
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Snake Game")

# Configurações iniciais
velocidade = 6
x_cobra, y_cobra = largura // 2, altura // 2
x_maca, y_maca = randint(40, 600), randint(50, 430)
pontos = 0
fonte = pygame.font.SysFont("bahnschrift", 25, False, False)
relogio = pygame.time.Clock()
x_controle, y_controle = velocidade, 0
lista_cobra = []
comprimento_inicial = 5
morreu = False

# Inimigos
inimigo_visivel = False
inimigo_timer = 0
intervalo_inimigo = 30
x_inimigo, y_inimigo = randint(40, 600), randint(50, 430)
inimigo_direcao = (0, 0)

inimigo_parado_visivel = False
inimigo_parado_timer = 0
intervalo_inimigo_parado = 60
x_inimigo_parado, y_inimigo_parado = randint(40, 600), randint(50, 430)


def aumenta_cobra(lista_cobra):
    for XeY in lista_cobra[1:]:
        pygame.draw.circle(tela, (0, 255, 0), (XeY[0] + 10, XeY[1] + 10), 10)


def desenha_cabeca_cobra(posicao):
    pygame.draw.circle(tela, (0, 255, 0), (posicao[0] + 10, posicao[1] + 10), 10)
    pygame.draw.circle(tela, (250, 255, 0), (posicao[0] + 5, posicao[1] + 5), 3)
    pygame.draw.circle(tela, (250, 255, 0), (posicao[0] + 15, posicao[1] + 5), 3)


def reiniciar_jogo():
    global pontos, comprimento_inicial, x_cobra, y_cobra, lista_cobra, x_maca, y_maca
    global x_controle, y_controle, morreu, inimigo_visivel, inimigo_timer
    global inimigo_parado_visivel, inimigo_parado_timer

    pontos = 0
    comprimento_inicial = 5
    x_cobra, y_cobra = largura // 2, altura // 2
    x_controle, y_controle = velocidade, 0
    lista_cobra.clear()
    x_maca, y_maca = randint(40, 600), randint(50, 430)

    inimigo_visivel = False
    inimigo_timer = 0
    inimigo_parado_visivel = False
    inimigo_parado_timer = 0
    morreu = False


# Loop principal do jogo
while True:
    relogio.tick(15)
    tela.fill((0, 0, 0))

    # Exibe pontuação
    mensagem = f"Pontos: {pontos}"
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255))
    tela.blit(texto_formatado, (450, 40))

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        if event.type == KEYDOWN:
            if event.key in (K_a, K_LEFT) and x_controle != velocidade:
                x_controle, y_controle = -velocidade, 0
            if event.key in (K_d, K_RIGHT) and x_controle != -velocidade:
                x_controle, y_controle = velocidade, 0
            if event.key in (K_w, K_UP) and y_controle != velocidade:
                y_controle, x_controle = -velocidade, 0
            if event.key in (K_s, K_DOWN) and y_controle != -velocidade:
                y_controle, x_controle = velocidade, 0

    # Movimenta a cobra
    x_cobra += x_controle
    y_cobra += y_controle

    # Teletransporte nas bordas
    if x_cobra >= largura:
        x_cobra = 0
    elif x_cobra < 0:
        x_cobra = largura
    if y_cobra >= altura:
        y_cobra = 0
    elif y_cobra < 0:
        y_cobra = altura

    # Crescimento da cobra
    lista_cabeca = [x_cobra, y_cobra]
    lista_cobra.append(lista_cabeca)
    if len(lista_cobra) > comprimento_inicial:
        del lista_cobra[0]

    # Desenha cobra e maçã
    aumenta_cobra(lista_cobra)
    desenha_cabeca_cobra(lista_cobra[-1])
    pygame.draw.circle(tela, (255, 0, 0), (x_maca + 10, y_maca + 10), 10)

    # Colisão com a maçã
    if pygame.Rect(x_cobra, y_cobra, 20, 20).colliderect((x_maca, y_maca, 20, 20)):
        x_maca, y_maca = randint(40, 600), randint(50, 430)
        pontos += 1
        if barulho_colisao:
            barulho_colisao.play()
        comprimento_inicial += 1

    # Lógica do inimigo em movimento (a partir de 10 pontos)
    if pontos >= 10:
        inimigo_timer += 1
        if inimigo_timer >= intervalo_inimigo:
            inimigo_visivel = not inimigo_visivel
            inimigo_timer = 0
            if inimigo_visivel:
                x_inimigo = randint(40, 600)
                y_inimigo = randint(50, 430)
                inimigo_direcao = choice([
                    (velocidade // 2, 0),
                    (-velocidade // 2, 0),
                    (0, velocidade // 2),
                    (0, -velocidade // 2),
                ])

        if inimigo_visivel:
            x_inimigo += inimigo_direcao[0]
            y_inimigo += inimigo_direcao[1]

            if x_inimigo >= largura or x_inimigo < 0:
                inimigo_direcao = (-inimigo_direcao[0], inimigo_direcao[1])
            if y_inimigo >= altura or y_inimigo < 0:
                inimigo_direcao = (inimigo_direcao[0], -inimigo_direcao[1])

            pygame.draw.circle(tela, (255, 182, 193), (x_inimigo + 10, y_inimigo + 10), 10)

    # Lógica do inimigo parado (a partir de 25 pontos)
    if pontos >= 25:
        inimigo_parado_timer += 1
        if inimigo_parado_timer >= intervalo_inimigo_parado:
            inimigo_parado_visivel = not inimigo_parado_visivel
            inimigo_parado_timer = 0
            if inimigo_parado_visivel:
                x_inimigo_parado = randint(40, 600)
                y_inimigo_parado = randint(50, 430)

        if inimigo_parado_visivel:
            pygame.draw.circle(tela, (255, 182, 193), (x_inimigo_parado + 10, y_inimigo_parado + 10), 10)

    # Colisões com inimigos ou com o próprio corpo
    if inimigo_visivel and pygame.Rect(x_cobra, y_cobra, 20, 20).colliderect((x_inimigo, y_inimigo, 20, 20)):
        morreu = True
    if inimigo_parado_visivel and pygame.Rect(x_cobra, y_cobra, 20, 20).colliderect((x_inimigo_parado, y_inimigo_parado, 20, 20)):
        morreu = True
    if lista_cobra.count(lista_cabeca) > 1:
        morreu = True

    # Tela de Game Over
    if morreu:
        fonte_game_over = pygame.font.SysFont("bahnschrift", 30, True, True)
        mensagem_game_over = "Game Over! Pressione R para reiniciar"
        texto_game_over = fonte_game_over.render(mensagem_game_over, True, (255, 0, 0))
        ret_texto = texto_game_over.get_rect(center=(largura // 2, altura // 2))

        while morreu:
            tela.fill((0, 0, 0))
            tela.blit(texto_game_over, ret_texto)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    exit()
                if event.type == KEYDOWN and event.key == K_r:
                    reiniciar_jogo()

    pygame.display.update()