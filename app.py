import pygame
import random

pygame.init()

#configuração da janela do jogo
LARGURA_TELA = 1280
ALTURA_TELA = 720
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Acerte o Alvo")

#configuração das cores rgb
PRETO =(0,0,0)
BRANCO =(255,255,255)
VERMELHO =(255,0,0)

#fluxo principlal base
relogio = pygame.time.Clock()
rodando = True

#CONFIGURAÇÃO DO ALVO
TAMANHO_ALVO = 25
alvo_rect = pygame.Ret(375, 275, TAMANHO_ALVO, TAMANHO_ALVO)


#configuração de fonte de exibição
pontos = 0
fonte = pygame.font.SysFont("bahnschrift", 35)

while rodando:
    #capturar um evento
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando =False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if alvo_rect.collidepoint(event.pos):
                alvo_rect.x = random.randrange(0, LARGURA_TELA - TAMANHO_ALVO)
                alvo_rect.y = random.randrange(0, ALTURA_TELA - TAMANHO_ALVO)
                pontos += 50
            else:
                pontos -= 50

    #n2 criação da logica



    #etapa 3 desenho da tela
    tela.fill(PRETO)

    #novo
    pygame.draw.rect(tela, VERMELHO, alvo_rect)

    texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    tela.blit(texto_pontos, (10, 10))


    #4 atualizações
    pygame.display.flip()
    relogio.tick(60)

pygame.quit()