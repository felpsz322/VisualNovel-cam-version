# -*- coding: utf-8 -*-

# --- 1. MÓulos E BIBLIOTECAS ---
import pygame
import cv2
import mediapipe as mp
import numpy as np
import joblib
import os

# --- 2. CONFIGURAÇÕES E CONSTANTES ---
# Configurações da janela do Pygame
LARGURA, ALTURA = 1200, 800
NOME_JANELA_JOGO = "Candango: Neural Ascension"
FPS = 60 # Para controlar a velocidade da transição

# Arquivos do Jogo e do Modelo
MODEL_FILE = 'libras_model.pkl'
FUNDO_CENA1_IMG_FILE = 'fundo_escritorio.png'
FUNDO_CENA2_IMG_FILE = 'cenario_escritorio_semanas_depois.png'
CHEFE_IMG_FILE = 'chefe_surpreso.png'
CHEFE_TRISTE_IMG_FILE = 'chefe_triste-removebg-preview.png'
INIMIGO_IMG_FILE = 'pixel_art_tarefa_inimigo-removebg-preview.png'
ESTAGIARIO_CHORANDO_IMG_FILE = 'estagiario_chorando.png'
MUSICA_CENA3_FILE = 'floresta noite lua.mp3'
MUSICA_CENA7_FILE = '363_short2_the-east-garden_0029_preview.mp3'
FUNDO_QUEIMADA_IMG_FILE = 'pixel_art_queimadas.png'
MACACO_TRISTE_IMG_FILE = 'macaco_triste-removebg-preview.png'
MUSICA_CENA10_FILE = 'floresta pegando fogo.mp3'
CORUJA_IMG_FILE = 'coruja_em_duvida-removebg-preview.png'
MACACO_SURPRESO_IMG_FILE = 'macaco_surpreso-removebg-preview.png'
ESTAGIARIO_CONFUSO_IMG_FILE = 'estágiario_confuso.png'
CORUJA_FELIZ_IMG_FILE = 'coruja_feliz.png'
SUPER_NEURAL_IMG_FILE = 'superneural.png'

# Configurações da Câmera DENTRO do Jogo
CAM_LARGURA = 240
CAM_ALTURA = 180
CAM_POS_X = LARGURA - CAM_LARGURA - 10
CAM_POS_Y = 10
CAM_POS = (CAM_POS_X, CAM_POS_Y)

# Configurações da Caixa de Diálogo
DIALOGO_ALTURA = 200
DIALOGO_POS_Y = ALTURA - DIALOGO_ALTURA
DIALOGO_COR_FUNDO = (0, 0, 0)
DIALOGO_ALPHA = 180
DIALOGO_COR_BORDA = (255, 255, 255)

# --- 3. INICIALIZAÇÃO DO PYGAME ---
pygame.init()
pygame.mixer.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(NOME_JANELA_JOGO)
relogio = pygame.time.Clock()
# Fontes
fonte_gesto = pygame.font.Font(None, 30)
fonte_dialogo = pygame.font.Font(None, 52)
fonte_inimigo = pygame.font.Font(None, 80)
fonte_final = pygame.font.Font(None, 100)
COR_TEXTO_GESTO = (255, 255, 0)
COR_TEXTO_DIALOGO = (255, 255, 255)
COR_TEXTO_INIMIGO = (255, 0, 0)

# --- 4. CARREGAMENTO DOS ASSETS (IMAGENS E SOM) ---
try:
    fundo_cena1 = pygame.image.load(FUNDO_CENA1_IMG_FILE).convert()
    fundo_cena1 = pygame.transform.scale(fundo_cena1, (LARGURA, ALTURA))
    fundo_cena2 = pygame.image.load(FUNDO_CENA2_IMG_FILE).convert()
    fundo_cena2 = pygame.transform.scale(fundo_cena2, (LARGURA, ALTURA))
    fundo_queimada = pygame.image.load(FUNDO_QUEIMADA_IMG_FILE).convert()
    fundo_queimada = pygame.transform.scale(fundo_queimada, (LARGURA, ALTURA))
    chefe_img_original = pygame.image.load(CHEFE_IMG_FILE).convert_alpha()
    nova_altura_chefe = 650
    largura_original_chefe, altura_original_chefe = chefe_img_original.get_size()
    proporcao_chefe = largura_original_chefe / altura_original_chefe
    nova_largura_chefe = int(nova_altura_chefe * proporcao_chefe)
    chefe_img = pygame.transform.scale(chefe_img_original, (nova_largura_chefe, nova_altura_chefe))
    chefe_triste_img_original = pygame.image.load(CHEFE_TRISTE_IMG_FILE).convert_alpha()
    nova_altura_chefe_triste = 650
    largura_original_chefe_triste, altura_original_chefe_triste = chefe_triste_img_original.get_size()
    proporcao_chefe_triste = largura_original_chefe_triste / altura_original_chefe_triste
    nova_largura_chefe_triste = int(nova_altura_chefe_triste * proporcao_chefe_triste)
    chefe_triste_img = pygame.transform.scale(chefe_triste_img_original, (nova_largura_chefe_triste, nova_altura_chefe_triste))
    inimigo_img_original = pygame.image.load(INIMIGO_IMG_FILE).convert_alpha()
    nova_altura_inimigo = 700
    largura_original_inimigo, altura_original_inimigo = inimigo_img_original.get_size()
    proporcao_inimigo = largura_original_inimigo / altura_original_inimigo
    nova_largura_inimigo = int(nova_altura_inimigo * proporcao_inimigo)
    inimigo_img = pygame.transform.scale(inimigo_img_original, (nova_largura_inimigo, nova_altura_inimigo))
    estagiario_img_original = pygame.image.load(ESTAGIARIO_CHORANDO_IMG_FILE).convert_alpha()
    nova_altura_estagiario = 650
    largura_original_estagiario, altura_original_estagiario = estagiario_img_original.get_size()
    proporcao_estagiario = largura_original_estagiario / altura_original_estagiario
    nova_largura_estagiario = int(nova_altura_estagiario * proporcao_estagiario)
    estagiario_img = pygame.transform.scale(estagiario_img_original, (nova_largura_estagiario, nova_altura_estagiario))
    macaco_img_original = pygame.image.load(MACACO_TRISTE_IMG_FILE).convert_alpha()
    nova_altura_macaco = 650
    largura_original_macaco, altura_original_macaco = macaco_img_original.get_size()
    proporcao_macaco = largura_original_macaco / altura_original_macaco
    nova_largura_macaco = int(nova_altura_macaco * proporcao_macaco)
    macaco_img = pygame.transform.scale(macaco_img_original, (nova_largura_macaco, nova_altura_macaco))
    coruja_img_original = pygame.image.load(CORUJA_IMG_FILE).convert_alpha()
    nova_altura_coruja = 650
    largura_original_coruja, altura_original_coruja = coruja_img_original.get_size()
    proporcao_coruja = largura_original_coruja / altura_original_coruja
    nova_largura_coruja = int(nova_altura_coruja * proporcao_coruja)
    coruja_img = pygame.transform.scale(coruja_img_original, (nova_largura_coruja, nova_altura_coruja))
    macaco_surpreso_img_original = pygame.image.load(MACACO_SURPRESO_IMG_FILE).convert_alpha()
    nova_altura_macaco_surpreso = 650
    largura_original_macaco_surpreso, altura_original_macaco_surpreso = macaco_surpreso_img_original.get_size()
    proporcao_macaco_surpreso = largura_original_macaco_surpreso / altura_original_macaco_surpreso
    nova_largura_macaco_surpreso = int(nova_altura_macaco_surpreso * proporcao_macaco_surpreso)
    macaco_surpreso_img = pygame.transform.scale(macaco_surpreso_img_original, (nova_largura_macaco_surpreso, nova_altura_macaco_surpreso))
    estagiario_confuso_img_original = pygame.image.load(ESTAGIARIO_CONFUSO_IMG_FILE).convert_alpha()
    nova_altura_estagiario_confuso = 650
    largura_original_estagiario_confuso, altura_original_estagiario_confuso = estagiario_confuso_img_original.get_size()
    proporcao_estagiario_confuso = largura_original_estagiario_confuso / altura_original_estagiario_confuso
    nova_largura_estagiario_confuso = int(nova_altura_estagiario_confuso * proporcao_estagiario_confuso)
    estagiario_confuso_img = pygame.transform.scale(estagiario_confuso_img_original, (nova_largura_estagiario_confuso, nova_altura_estagiario_confuso))
    coruja_feliz_img_original = pygame.image.load(CORUJA_FELIZ_IMG_FILE).convert_alpha()
    nova_altura_coruja_feliz = 650
    largura_original_coruja_feliz, altura_original_coruja_feliz = coruja_feliz_img_original.get_size()
    proporcao_coruja_feliz = largura_original_coruja_feliz / altura_original_coruja_feliz
    nova_largura_coruja_feliz = int(nova_altura_coruja_feliz * proporcao_coruja_feliz)
    coruja_feliz_img = pygame.transform.scale(coruja_feliz_img_original, (nova_largura_coruja_feliz, nova_altura_coruja_feliz))
    super_neural_img_original = pygame.image.load(SUPER_NEURAL_IMG_FILE).convert_alpha()
    nova_altura_super_neural = 700
    largura_original_super_neural, altura_original_super_neural = super_neural_img_original.get_size()
    proporcao_super_neural = largura_original_super_neural / altura_original_super_neural
    nova_largura_super_neural = int(nova_altura_super_neural * proporcao_super_neural)
    super_neural_img = pygame.transform.scale(super_neural_img_original, (nova_largura_super_neural, nova_altura_super_neural))
except pygame.error as e:
    print(f"Erro fatal ao carregar uma das imagens do jogo: {e}")
    pygame.quit()
    exit()
except FileNotFoundError as e:
    print(f"Erro: Arquivo não encontrado. Verifique o nome e o caminho: {e}")
    pygame.quit()
    exit()

# --- 5. CONFIGURAÇÃO DO JOYHANDS (OPENCV E MEDIAPIPE) ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils
model = None
if os.path.exists(MODEL_FILE):
    try:
        model = joblib.load(MODEL_FILE)
        print(f"Modelo de gestos '{MODEL_FILE}' carregado com sucesso.")
    except Exception as e:
        print(f"Erro ao carregar o modelo '{MODEL_FILE}': {e}")
else:
    print(f"AVISO: Arquivo do modelo '{MODEL_FILE}' não encontrado.")
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Erro: Não foi possível abrir a câmera.")
    pygame.quit()
    exit()

def extract_features(hand_landmarks):
    landmarks = []
    for lm in hand_landmarks.landmark:
        landmarks.extend([lm.x, lm.y, lm.z])
    return landmarks
def classify_hand_gesture(features):
    if model is None: return "Modelo Nao Carregado"
    if len(features) != 63: return "Desconhecido"
    try:
        prediction = model.predict(np.array(features).reshape(1, -1))
        return prediction[0]
    except Exception: return "Erro"

# --- FUNÇÕES DE TRANSIÇÃO E DIÁLOGO ---
def fade_out(largura, altura):
    fade = pygame.Surface((largura, altura))
    fade.fill((0,0,0))
    for alpha in range(0, 255, 5):
        fade.set_alpha(alpha)
        tela.blit(fade, (0,0))
        pygame.display.update()
        pygame.time.delay(5)
def fade_in(largura, altura):
    fade = pygame.Surface((largura, altura))
    fade.fill((0,0,0))
    for alpha in range(255, 0, -5):
        fade.set_alpha(alpha)
        desenhar_cena(cena_atual)
        tela.blit(fade, (0,0))
        pygame.display.update()
        pygame.time.delay(5)
def desenhar_caixa_de_dialogo(surface, linhas_de_texto, fonte, cor_texto):
    caixa_surface = pygame.Surface((LARGURA, DIALOGO_ALTURA))
    caixa_surface.set_alpha(DIALOGO_ALPHA)
    caixa_surface.fill(DIALOGO_COR_FUNDO)
    surface.blit(caixa_surface, (0, DIALOGO_POS_Y))
    pygame.draw.rect(surface, DIALOGO_COR_BORDA, (0, DIALOGO_POS_Y, LARGURA, DIALOGO_ALTURA), 2)
    altura_total_texto = sum(fonte.get_height() for _ in linhas_de_texto) + (len(linhas_de_texto) - 1) * 10
    pos_y_inicial = DIALOGO_POS_Y + (DIALOGO_ALTURA - altura_total_texto) / 2
    for i, linha in enumerate(linhas_de_texto):
        texto_surface = fonte.render(linha, True, cor_texto)
        pos_x = (LARGURA - texto_surface.get_width()) / 2
        pos_y = pos_y_inicial + i * (fonte.get_height() + 10)
        surface.blit(texto_surface, (pos_x, pos_y))
def desenhar_cena(cena):
    if cena == 1:
        tela.blit(fundo_cena1, (0, 0))
    elif cena in range(2, 10):
        tela.blit(fundo_cena2, (0, 0))
        if cena == 2 or cena == 4:
            pos_y_chefe = ALTURA - chefe_img.get_height() - (DIALOGO_ALTURA if cena != 1 else -50) + 50
            pos_x_chefe = (LARGURA - chefe_img.get_width()) / 2
            tela.blit(chefe_img, (pos_x_chefe, pos_y_chefe))
        elif cena in [3, 5, 6, 7]:
            pos_y_inimigo = ALTURA - inimigo_img.get_height() - (DIALOGO_ALTURA if cena != 1 else -50) + 50
            pos_x_inimigo = (LARGURA - inimigo_img.get_width()) / 2
            tela.blit(inimigo_img, (pos_x_inimigo, pos_y_inimigo))
        elif cena == 8:
            pos_y_chefe = ALTURA - chefe_triste_img.get_height() - (DIALOGO_ALTURA if cena != 1 else -50) + 50
            pos_x_chefe = (LARGURA - chefe_triste_img.get_width()) / 2
            tela.blit(chefe_triste_img, (pos_x_chefe, pos_y_chefe))
        elif cena == 9:
            pos_y_estagiario = ALTURA - estagiario_img.get_height() - (DIALOGO_ALTURA if cena != 1 else -50) + 50
            pos_x_estagiario = (LARGURA - estagiario_img.get_width()) / 2
            tela.blit(estagiario_img, (pos_x_estagiario, pos_y_estagiario))
    elif cena in [10, 11, 12, 13, 14, 15, 16, 17]:
        tela.blit(fundo_queimada, (0, 0))
        if cena == 10:
            pos_y_macaco = ALTURA - macaco_img.get_height() - DIALOGO_ALTURA + 50
            pos_x_macaco = (LARGURA - macaco_img.get_width()) / 2
            tela.blit(macaco_img, (pos_x_macaco, pos_y_macaco))
        elif cena == 11 or cena == 13:
            pos_y_coruja = ALTURA - coruja_img.get_height() - DIALOGO_ALTURA + 50
            pos_x_coruja = (LARGURA - coruja_img.get_width()) / 2
            tela.blit(coruja_img, (pos_x_coruja, pos_y_coruja))
        elif cena == 12:
            pos_y_macaco = ALTURA - macaco_surpreso_img.get_height() - DIALOGO_ALTURA + 50
            pos_x_macaco = (LARGURA - macaco_surpreso_img.get_width()) / 2
            tela.blit(macaco_surpreso_img, (pos_x_macaco, pos_y_macaco))
        elif cena == 14 or cena == 16:
            pos_y_estagiario = ALTURA - estagiario_confuso_img.get_height() - DIALOGO_ALTURA + 50
            pos_x_estagiario = (LARGURA - estagiario_confuso_img.get_width()) / 2
            tela.blit(estagiario_confuso_img, (pos_x_estagiario, pos_y_estagiario))
        elif cena == 15:
            pos_y_coruja = ALTURA - coruja_feliz_img.get_height() - DIALOGO_ALTURA + 50
            pos_x_coruja = (LARGURA - coruja_feliz_img.get_width()) / 2
            tela.blit(coruja_feliz_img, (pos_x_coruja, pos_y_coruja))
        elif cena == 17:
            pos_y_super = ALTURA - super_neural_img.get_height() - DIALOGO_ALTURA + 50
            pos_x_super = (LARGURA - super_neural_img.get_width()) / 2
            tela.blit(super_neural_img, (pos_x_super, pos_y_super))
    elif cena == 18:
        tela.fill((0,0,0)) # Fundo preto
    if cena == 2:
        desenhar_caixa_de_dialogo(tela, ["Que bagunça que você fez ESTAGIÁRIO!!"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 3 or cena == 7:
        desenhar_caixa_de_dialogo(tela, ["HAHAHAHAHA"], fonte_inimigo, COR_TEXTO_INIMIGO)
    elif cena == 4:
        desenhar_caixa_de_dialogo(tela, ["QUEM É VOCÊ??"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 5:
        desenhar_caixa_de_dialogo(tela, ["EU SOU O RELATÓRIO!!"], fonte_inimigo, COR_TEXTO_INIMIGO)
    elif cena == 6:
        desenhar_caixa_de_dialogo(tela, ["você tem 24 horas para", "salvar o cerrado de brasilia"], fonte_dialogo, COR_TEXTO_INIMIGO)
    elif cena == 8:
        desenhar_caixa_de_dialogo(tela, ["E agora o que faremos? vou ter", "que enviar o Estagiário"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 9:
        desenhar_caixa_de_dialogo(tela, ["por queeee eu?"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 10 and dialogo_macaco_visivel:
        desenhar_caixa_de_dialogo(tela, ["minha casa..."], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 11:
        desenhar_caixa_de_dialogo(tela, ["..."], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 12:
        desenhar_caixa_de_dialogo(tela, ["Coruja sábia?!"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 13:
        desenhar_caixa_de_dialogo(tela, ["Precisamos usar o poder do Cerrado,", "mas é muito poder..."], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 14:
        desenhar_caixa_de_dialogo(tela, ["como vim parar aqui?"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 15:
        desenhar_caixa_de_dialogo(tela, ["O escolhido! O cerrado te trouxe para nos salvar,", "agora você tem o poder Neural.", "Basta dizer \"Neural\" e você ativará seu poder."], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 16:
        desenhar_caixa_de_dialogo(tela, ["Neural?"], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 17:
        desenhar_caixa_de_dialogo(tela, ["eu irei salvar o cerrado de Brasília..."], fonte_dialogo, COR_TEXTO_DIALOGO)
    elif cena == 18:
        texto_final_surface = fonte_final.render("Continua...", True, COR_TEXTO_DIALOGO)
        pos_x = (LARGURA - texto_final_surface.get_width()) / 2
        pos_y = (ALTURA - texto_final_surface.get_height()) / 2
        tela.blit(texto_final_surface, (pos_x, pos_y))

# --- 6. ESTADO DO JOGO E LOOP PRINCIPAL ---
cena_atual = 1
rodando = True
cena_10_inicio_tempo = 0
dialogo_macaco_visivel = False
# --- NOVO: Variável para controlar a visibilidade da câmera ---
camera_visivel = True

while rodando:
    relogio.tick(FPS)
    # --- 6.1. LÓGICA DE EVENTOS (PYGAME) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        # --- NOVO: Adiciona um evento para a tecla 'c' ---
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c: # Se a tecla 'C' for pressionada
                camera_visivel = not camera_visivel # Inverte o valor (True -> False, False -> True)

    # --- 6.2. LÓGICA DO JOYHANDS (CÂMERA E RECONHECIMENTO) ---
    recognized_letter = "Nenhuma"
    
    # --- MODIFICADO: Só processa a câmera se ela estiver visível e não for a cena final ---
    if camera_visivel and cena_atual != 18:
        success, frame = cap.read()
        if success:
            frame = cv2.flip(frame, 1)
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(frame_rgb)
            
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                    features = extract_features(hand_landmarks)
                    recognized_letter = classify_hand_gesture(features)
        else:
            # Se a leitura do frame falhar, informamos no status
            recognized_letter = "Erro Camera"
    elif not camera_visivel:
        recognized_letter = "Camera OFF" # Informa ao jogador que a câmera está desligada
    
    # --- 6.3. LÓGICA DO JOGO (ATUALIZAÇÃO DE ESTADO) ---
    proxima_cena = -1
    if cena_atual == 1 and recognized_letter.strip().upper() == 'A': proxima_cena = 2
    elif cena_atual == 2 and recognized_letter.strip().upper() == 'B': proxima_cena = 3
    elif cena_atual == 3 and recognized_letter.strip().upper() == 'C': proxima_cena = 4
    elif cena_atual == 4 and recognized_letter.strip().upper() == 'D': proxima_cena = 5
    elif cena_atual == 5 and recognized_letter.strip().upper() == 'E': proxima_cena = 6
    elif cena_atual == 6 and recognized_letter.strip().upper() == 'F': proxima_cena = 7
    elif cena_atual == 7 and recognized_letter.strip().upper() == 'G': proxima_cena = 8
    elif cena_atual == 8 and recognized_letter.strip().upper() == 'H': proxima_cena = 9
    elif cena_atual == 9 and recognized_letter.strip().upper() == 'I': proxima_cena = 10
    elif cena_atual == 10 and recognized_letter.strip().upper() == 'J': proxima_cena = 11
    elif cena_atual == 11 and recognized_letter.strip().upper() == 'L': proxima_cena = 12
    elif cena_atual == 12 and recognized_letter.strip().upper() == 'M': proxima_cena = 13
    elif cena_atual == 13 and recognized_letter.strip().upper() == 'N': proxima_cena = 14
    elif cena_atual == 14 and recognized_letter.strip().upper() == 'O': proxima_cena = 15
    elif cena_atual == 15 and recognized_letter.strip().upper() == 'R': proxima_cena = 16
    elif cena_atual == 16 and recognized_letter.strip().upper() == 'U': proxima_cena = 17
    elif cena_atual == 17 and recognized_letter.strip().upper() == 'W': proxima_cena = 18

    if proxima_cena != -1:
        if cena_atual == 9 and proxima_cena == 10:
            fade_out(LARGURA, ALTURA)
            cena_atual = proxima_cena
            pygame.mixer.music.load(MUSICA_CENA10_FILE)
            pygame.mixer.music.play(-1)
            cena_10_inicio_tempo = pygame.time.get_ticks()
            dialogo_macaco_visivel = False
            fade_in(LARGURA, ALTURA)
        elif proxima_cena == 18:
            fade_out(LARGURA, ALTURA)
            cena_atual = proxima_cena
            pygame.mixer.music.stop()
        else:
            cena_atual = proxima_cena
            if cena_atual == 3:
                pygame.mixer.music.load(MUSICA_CENA3_FILE)
                pygame.mixer.music.play(-1)
            elif cena_atual == 8:
                pygame.mixer.music.load(MUSICA_CENA7_FILE)
                pygame.mixer.music.play(-1)
    
    if cena_atual == 10 and not dialogo_macaco_visivel:
        if pygame.time.get_ticks() - cena_10_inicio_tempo > 2000:
            dialogo_macaco_visivel = True

    # --- 6.4. RENDERIZAÇÃO (DESENHO NA TELA) ---
    desenhar_cena(cena_atual)

    # --- MODIFICADO: Desenha a câmera e o texto SÓ se a variável permitir ---
    if camera_visivel and cena_atual != 18:
        # Verifica se a variável 'frame' foi criada (evita erro se a câmera falhar no primeiro loop)
        if 'frame' in locals() and success:
            frame_rgb_cam = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame_pygame = np.rot90(frame_rgb_cam)
            cam_surface = pygame.surfarray.make_surface(frame_pygame)
            cam_surface = pygame.transform.scale(cam_surface, (CAM_LARGURA, CAM_ALTURA))
            tela.blit(cam_surface, CAM_POS)
            
            pygame.draw.rect(tela, (255, 255, 255), (*CAM_POS, CAM_LARGURA, CAM_ALTURA), 3)

            texto_gesto_surface = fonte_gesto.render(f"Gesto: {recognized_letter}", True, COR_TEXTO_GESTO)
            tela.blit(texto_gesto_surface, (CAM_POS_X, CAM_POS_Y + CAM_ALTURA + 5))
    # --- NOVO: Adiciona um aviso se a câmera estiver desligada ---
    elif not camera_visivel and cena_atual != 18:
        aviso_texto = fonte_gesto.render("Pressione 'C' para ligar", True, COR_TEXTO_GESTO)
        aviso_rect = aviso_texto.get_rect(center=(CAM_POS_X + CAM_LARGURA / 2, CAM_POS_Y + CAM_ALTURA / 2))
        pygame.draw.rect(tela, (0,0,0), (CAM_POS_X, CAM_POS_Y, CAM_LARGURA, CAM_ALTURA)) # Fundo preto
        pygame.draw.rect(tela, (255, 255, 255), (*CAM_POS, CAM_LARGURA, CAM_ALTURA), 3) # Borda branca
        tela.blit(aviso_texto, aviso_rect)


    pygame.display.flip()

# --- 7. FINALIZAÇÃO ---
print("Encerrando o jogo...")
cap.release()
pygame.mixer.music.stop()
pygame.quit()