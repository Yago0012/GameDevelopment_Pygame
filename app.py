import pygame
import random

pygame.init()
pygame.mixer.init()


#configurança da janela do jogo
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Acerte o alvo")
som_acerto = pygame.mixer.Sound("acerto.wav.wav")

#configuraçao das cores
PRETO = (0, 0, 100)
BRANCO =(255, 255, 255)
VERMELHO = (255, 255, 0)

# FLUXO PRINCIPAL BASICO
relogio = pygame.time.Clock()
rodando = True

# configuração do alvo

TAMANHO_ALVO = 50
alvo_rect = pygame.Rect(375, 275, TAMANHO_ALVO, TAMANHO_ALVO) # (x, y largura, altura)



#configuranção da fonte de exibição
pontos = 0
fonte = pygame.font.SysFont("bahnschrift", 35)
while rodando:
    #capturar um evento
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
            #2. CRIAÇÃO DA LOGICA
        # verifica se o evento foi um clique do mouse    
        if event.type == pygame.MOUSEBUTTONDOWN:
        # event.pos -> coordenada (x, y) do mouse
        #collidepoint verifica se o ponto esta dentro do rect
            if alvo_rect.collidepoint(event.pos):
                # calcula a nova posição x aleatoria
                alvo_rect.x = random.randrange(0, LARGURA_TELA - TAMANHO_ALVO)
                alvo_rect.y = random.randrange(0, ALTURA_TELA - TAMANHO_ALVO)
                
                pontos += 50
                som_acerto.play()
            else:
                pontos -= 2
            if pontos < 0: pontos = 0
    
    #2. CRIAÇÃO DA LOGICA
    
    
    
    
    #3. DESENHO 
    tela.fill(PRETO)
    
    #novo 
    pygame.draw.rect(tela, VERMELHO, alvo_rect)
    
    #Renderizar o texto dentro da tela
    
    
    texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    tela.blit(texto_pontos, (10, 10))
    
    #ATUALIZAÇÕES 
    pygame.display.flip()
    relogio.tick(60)
    
    
pygame.quit()