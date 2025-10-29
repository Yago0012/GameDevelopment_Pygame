import pygame
import random

# INICIALIZAR A BIBLIOTECA E CONFIGURAR O TAMANHO DA NOSSA TELA!
pygame.init()

#configuração da janela
LARGURA_TELA =800
ALTURA_TELA = 600

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Pong!")

# cores

PRETO = (0, 0, 40)
BRANCO = (255, 255, 0)

#-------- constantes do jogo -----
LARGURA_RAQUETE = 15
ALTURA_RAQUETE = 100
VELOCIDADE_RAQUETE = 13


RAIO_BOLA = 10
VELOCIDADE_BOLA_X = 4
VELOCIDADE_BOLA_Y = 4
pontos_j1 = 0
pontos_j2 = 0
pontos_para_vencer = 5
fonte_pontos = pygame.font.SysFont(None, 75)



# ----- CLASSES DO JOGO ------
class Raquete:
    def __init__(self, x, y):
        
    # O 'rect' armazena a posição (x,y) eo tamanho
        self.rect = pygame.Rect(x, y, LARGURA_RAQUETE, ALTURA_RAQUETE)
    #metodo utilizado para desenhar a requete
    def desenhar(self, tela):
        pygame.draw.rect(tela, BRANCO, self.rect)
        
    def mover(self, tecla_cima, tecla_baixo):
        #captura um dicionario de todas as teclas que estão pressionadas
        teclas = pygame.key.get_pressed()
        
        #verificar se a tecla foi pressionada
        if teclas[tecla_cima] and self.rect.top > 0:
            self.rect.y -= VELOCIDADE_RAQUETE
            
            
        if teclas[tecla_baixo] and self.rect.bottom < ALTURA_TELA:
            self.rect.y += VELOCIDADE_RAQUETE
            
class Bola:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - RAIO_BOLA, y - RAIO_BOLA, RAIO_BOLA * 2, RAIO_BOLA * 2)
        
        #Velocidades/direção para X e Y
        self.vel_x = VELOCIDADE_BOLA_X * random.choice((1, -1))
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))
        
    def desenhar(self, tela):
        pygame.draw.rect(tela, BRANCO, self.rect) # desenha um circulo
        
    def mover(self):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
    def verificar_solisao(self, raquete1, raquete2):
        #verificação da colisão com as paredes
        
        
        
        if self.rect.top <= 0 or self.rect.bottom >= ALTURA_TELA:
            self.vel_y *= -1 # inverter a direção da variavel minha_bola
            
            #colisao com as raquetes
        if self.rect.colliderect(raquete1) or self.rect.colliderect(raquete2):
            self.vel_x *= -1 #inverter a direção x
            self.vel_x *= 1.1
            
            
        
    def resetar(self):
        #mover a bola de volta para o centro
        self.rect.x = LARGURA_TELA / 2 - RAIO_BOLA
        self.rect.y = ALTURA_TELA / 2 - RAIO_BOLA
        
        self.vel_x *= -1
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))
        pygame.time.delay(500)       
        
# criando a raquete 01 a partir da classe raquete
# posição 10 pixels  esquerda, e centralizada na altura

raquete1 = Raquete(5, ALTURA_TELA / 2 - ALTURA_RAQUETE / 2)
raquete2 = Raquete(780, ALTURA_TELA / 2 - ALTURA_RAQUETE / 2)

minha_bola = Bola(LARGURA_TELA / 2, ALTURA_TELA / 2)


    #CRIAR O FLUXO PRINCIPAL
relogio = pygame.time.Clock()

rodando = True



while rodando:
    #-----1. eventos ----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
            
        #-------2. tela ---------
        # criação da tela ( preto)
    tela.fill(PRETO)

    
    
    #------ 2.1 primeira raquete -----
    raquete1.desenhar(tela)
    raquete2.desenhar(tela)
    minha_bola.desenhar(tela)
    texto_j1 = fonte_pontos.render(str(pontos_j1), True, BRANCO)
    tela.blit(texto_j1, (LARGURA_TELA / 4, 20))
    
    texto_j2 = fonte_pontos.render(str(pontos_j2), True, BRANCO)
    tela.blit(texto_j2, (LARGURA_TELA * 3/4 - texto_j2.get_width(), 20))
    
    #-------3. ATUALIZAÇÃO DA TELA ------
    pygame.display.flip()
    relogio. tick(60)
    
    
    
    # --------- MOVENDO do objeto -----------
    raquete1.mover(pygame.K_w, pygame.K_s)
    raquete2.mover(pygame.K_UP, pygame.K_DOWN)
    minha_bola.mover()
    
    #----- verificar colisões -----
    minha_bola.verificar_solisao(raquete1.rect, raquete2.rect)
    
    
    if minha_bola.rect.left < 0:
        pontos_j2 +=1
        pontos_para_vencer += 1
        minha_bola.resetar()
        
    if minha_bola.rect.right > LARGURA_TELA:
        pontos_para_vencer += 1
        pontos_j1+= 1
        minha_bola.resetar()
pygame.quit()