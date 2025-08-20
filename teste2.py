import pygame
import random
import os

# --- 1. CONFIGURAÇÕES E CONSTANTES ---
LARGURA, ALTURA = 800, 600
FPS = 60 # Frames por segundo, para o jogo rodar de forma consistente

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
COR_PAPEL = (222, 211, 184) # Cor de papel antigo

# Configurações do Jogador
JOGADOR_LARGURA = 50
JOGADOR_ALTURA = 60
JOGADOR_VELOCIDADE = 8

# Configurações do Inimigo (Papel)
PAPEL_LARGURA = 40
PAPEL_ALTURA = 50
PAPEL_VELOCIDADE_MIN = 3
PAPEL_VELOCIDADE_MAX = 7

# --- 2. INICIALIZAÇÃO DO PYGAME ---
pygame.init()
pygame.mixer.init() # Para som, se adicionarmos no futuro
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Candango - Fuga da Papelada")
clock = pygame.time.Clock()
fonte = pygame.font.Font(None, 40)

# --- 3. CARREGAMENTO DE ASSETS ---
try:
    fundo_escritorio = pygame.image.load('fundo_escritorio.png').convert()
    fundo_escritorio = pygame.transform.scale(fundo_escritorio, (LARGURA, ALTURA))
    
    # Imagem do chefe que ficará no topo
    chefe_img = pygame.image.load('chefe_surpreso.png').convert_alpha()
    chefe_img = pygame.transform.scale(chefe_img, (100, 120)) # Tamanho menor para o chefe
except pygame.error as e:
    print(f"Erro ao carregar imagem: {e}. Verifique se os arquivos estão na pasta.")
    pygame.quit()
    exit()

# --- 4. CLASSES DO JOGO ---

class Jogador(pygame.sprite.Sprite):
    """ Classe que representa o estagiário (jogador) """
    def __init__(self):
        super().__init__()
        # Por enquanto, o jogador é um retângulo azul.
        # Podemos substituir por uma imagem do estagiário depois.
        self.image = pygame.Surface((JOGADOR_LARGURA, JOGADOR_ALTURA))
        self.image.fill(AZUL)
        self.rect = self.image.get_rect()
        self.rect.centerx = LARGURA / 2
        self.rect.bottom = ALTURA - 10 # Começa na parte de baixo da tela
        self.velocidade_x = 0

    def update(self):
        """ Atualiza a posição do jogador """
        self.velocidade_x = 0
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.velocidade_x = -JOGADOR_VELOCIDADE
        if teclas[pygame.K_RIGHT]:
            self.velocidade_x = JOGADOR_VELOCIDADE
        
        self.rect.x += self.velocidade_x
        
        # Mantém o jogador dentro da tela
        if self.rect.right > LARGURA:
            self.rect.right = LARGURA
        if self.rect.left < 0:
            self.rect.left = 0

class Papel(pygame.sprite.Sprite):
    """ Classe que representa as pilhas de papel (inimigos) """
    def __init__(self):
        super().__init__()
        # O papel é um retângulo na cor de papel.
        # Podemos substituir pela imagem da pilha de papel monstro.
        self.image = pygame.Surface((PAPEL_LARGURA, PAPEL_ALTURA))
        self.image.fill(COR_PAPEL)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(LARGURA - self.rect.width)
        self.rect.y = random.randrange(-100, -40) # Começa fora da tela, em cima
        self.velocidade_y = random.randrange(PAPEL_VELOCIDADE_MIN, PAPEL_VELOCIDADE_MAX)

    def update(self):
        """ Move o papel para baixo """
        self.rect.y += self.velocidade_y
        # Se o papel sair da tela por baixo, ele volta para cima em uma nova posição
        if self.rect.top > ALTURA + 10:
            self.rect.x = random.randrange(LARGURA - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.velocidade_y = random.randrange(PAPEL_VELOCIDADE_MIN, PAPEL_VELOCIDADE_MAX)

# --- 5. FUNÇÕES DO JOGO ---

def mostrar_tela_game_over():
    """ Exibe a tela de fim de jogo """
    tela.blit(fundo_escritorio, (0,0)) # Fundo para não ficar preto
    texto_surface = fonte.render("FIM DE JOGO", True, VERMELHO)
    texto_rect = texto_surface.get_rect(center=(LARGURA/2, ALTURA/2 - 50))
    
    texto_instrucao = fonte.render("Pressione qualquer tecla para reiniciar", True, BRANCO)
    instrucao_rect = texto_instrucao.get_rect(center=(LARGURA/2, ALTURA/2 + 50))

    tela.blit(texto_surface, texto_rect)
    tela.blit(texto_instrucao, instrucao_rect)
    pygame.display.flip()
    
    esperando = True
    while esperando:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYUP:
                esperando = False

# --- 6. LOOP PRINCIPAL DO JOGO ---
rodando = True
game_over = False
while rodando:
    if game_over:
        mostrar_tela_game_over()
        game_over = False
        # Reinicia o jogo
        todos_sprites = pygame.sprite.Group()
        papeis = pygame.sprite.Group()
        jogador = Jogador()
        todos_sprites.add(jogador)
        for i in range(8): # Cria 8 pilhas de papel
            p = Papel()
            todos_sprites.add(p)
            papeis.add(p)
        pontuacao = 0
        tempo_inicio = pygame.time.get_ticks()

    # Mantém o loop na velocidade certa
    clock.tick(FPS)

    # --- 6.1. Eventos ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    # --- 6.2. Atualização ---
    todos_sprites.update()
    
    # Calcula a pontuação baseada no tempo
    pontuacao = (pygame.time.get_ticks() - tempo_inicio) // 1000

    # Verifica colisão do jogador com os papéis
    colisoes = pygame.sprite.spritecollide(jogador, papeis, False)
    if colisoes:
        game_over = True

    # --- 6.3. Desenho ---
    tela.blit(fundo_escritorio, (0, 0))
    todos_sprites.draw(tela)
    
    # Desenha o chefe no topo, se movendo para simular que ele está jogando
    pos_chefe_x = (LARGURA / 2) + (LARGURA / 3) * ( (pygame.time.get_ticks() / 1000) % 2 - 0.5)
    tela.blit(chefe_img, (pos_chefe_x, 10))
    
    # Desenha a pontuação
    texto_pontuacao = fonte.render(f"Tempo: {pontuacao}", True, BRANCO)
    tela.blit(texto_pontuacao, (10, 10))

    # Atualiza a tela
    pygame.display.flip()

# --- 7. FINALIZAÇÃO ---
pygame.quit()