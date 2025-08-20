# -*- coding: utf-8 -*-

# --- 1. MÓDLOS E BIBLIOTECAS ---
import pygame
import cv2
import mediapipe as mp
import numpy as np
import joblib # Usado para carregar o modelo treinado
import os
import pandas as pd # Importar Pandas para manipulação de dados

# --- 2. CONFIGURAÇÕES E CONSTANTES ---
# Configurações da janela do Pygame
LARGURA, ALTURA = 800, 600
NOME_JANELA_JOGO = "Candango: Neural Ascension"

# Arquivos do Jogo e do Modelo
MODEL_FILE = 'libras_model.pkl'
FUNDO_IMG_FILE = 'fundo_escritorio.png'
CHEFE_IMG_FILE = 'chefe_surpreso.png'

# Configurações da Câmera DENTRO do Jogo
CAM_LARGURA = 240
CAM_ALTURA = 180
CAM_POS_X = LARGURA - CAM_LARGURA - 10
CAM_POS_Y = 10
CAM_POS = (CAM_POS_X, CAM_POS_Y)

# --- NOVO: CONFIGURAÇÕES DA VISUAL NOVEL ---
DIALOGO_POS_Y = 430
DIALOGO_ALTURA = 160
COR_CAIXA_DIALOGO = (0, 0, 50)     # Azul bem escuro
COR_CAIXA_NOME = (50, 0, 0)      # Vermelho bem escuro
COR_TEXTO_DIALOGO = (255, 255, 255) # Branco
COR_TEXTO_NOME = (255, 255, 255)    # Branco

# --- 3. INICIALIZAÇÃO DO PYGAME ---
pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(NOME_JANELA_JOGO)
fonte_dialogo = pygame.font.Font(None, 28) # Fonte para o diálogo
fonte_nome = pygame.font.Font(None, 24)    # Fonte para o nome
fonte_gesto = pygame.font.Font(None, 30)   # Fonte para o texto do gesto
COR_TEXTO_GESTO = (255, 255, 0)

# --- 4. CARREGAMENTO DOS ASSETS (IMAGENS) DO JOGO ---
try:
    fundo_escritorio = pygame.image.load(FUNDO_IMG_FILE).convert()
    fundo_escritorio = pygame.transform.scale(fundo_escritorio, (LARGURA, ALTURA))

    chefe_img_original = pygame.image.load(CHEFE_IMG_FILE).convert_alpha()
    nova_altura_chefe = 450
    largura_original, altura_original = chefe_img_original.get_size()
    proporcao = largura_original / altura_original
    nova_largura_chefe = int(nova_altura_chefe * proporcao)
    chefe_img = pygame.transform.scale(chefe_img_original, (nova_largura_chefe, nova_altura_chefe))
except pygame.error as e:
    print(f"Erro fatal ao carregar uma das imagens do jogo: {e}")
    pygame.quit()
    exit()

# --- 5. CONFIGURAÇÃO DO JOYHANDS ---
# (Nenhuma mudança nesta seção)
mp_hands = mp.solutions.hands
hands = mp.hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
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
    for lm in hand_landmarks.landmark: landmarks.extend([lm.x, lm.y, lm.z])
    return landmarks
def classify_hand_gesture(features):
    if model is None: return "Modelo Nao Carregado"
    if len(features) != 63: return "Desconhecido"
    try: return model.predict(np.array(features).reshape(1, -1))[0]
    except Exception: return "Erro"

# --- NOVO: FUNÇÃO PARA RENDERIZAR TEXTO COM QUEBRA DE LINHA ---
def draw_text_wrapped(surface, text, font, color, rect):
    palavras = text.split(' ')
    linhas = []
    linha_atual = ''
    for palavra in palavras:
        # Testa se a linha atual + a nova palavra cabem no retângulo
        teste_linha = linha_atual + palavra + ' '
        if font.size(teste_linha)[0] < rect.width:
            linha_atual = teste_linha
        else:
            linhas.append(linha_atual)
            linha_atual = palavra + ' '
    linhas.append(linha_atual)

    # Desenha cada linha na tela
    y_offset = 0
    for linha in linhas:
        texto_surface = font.render(linha, True, color)
        surface.blit(texto_surface, (rect.x, rect.y + y_offset))
        y_offset += font.get_height()

# --- 6. ESTADO DO JOGO E SCRIPT ---
# O chefe começa visível para a cena de diálogo
chefe_visivel = True
rodando = True

# --- NOVO: SCRIPT DA VISUAL NOVEL ---
script = [
    {"personagem": "Gerente", "fala": "O meu escritório é o melhor escritório de Brasília."},
    {"personagem": "Gerente", "fala": "Aqui nós trabalhamos duro e alcançamos resultados! É por isso que somos referência na capital."},
    {"personagem": "Candango (pensamento)", "fala": "Eu só queria um café... forte."},
    {"personagem": None, "fala": "Aperte ESPAÇO ou CLIQUE para continuar..."}
]
script_index = 0

# --- 7. LOOP PRINCIPAL DO JOGO ---
while rodando:
    # --- 7.1. LÓGICA DE EVENTOS (PYGAME) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        # --- NOVO: AVANÇAR DIÁLOGO ---
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and script_index < len(script) - 1:
                script_index += 1
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and script_index < len(script) - 1: # Botão esquerdo
                script_index += 1

    # --- 7.2. LÓGICA DO JOYHANDS ---
    # (Nenhuma mudança nesta seção)
    success, frame = cap.read()
    if success:
        frame = cv2.flip(frame, 1)
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)
        recognized_letter = "Nenhuma"
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                features = extract_features(hand_landmarks)
                recognized_letter = classify_hand_gesture(features)

    # --- 7.3. RENDERIZAÇÃO (DESENHO NA TELA) ---
    # 1. Desenha o fundo e o personagem
    tela.blit(fundo_escritorio, (0, 0))
    if chefe_visivel:
        pos_x = (LARGURA - chefe_img.get_width()) / 2
        pos_y = ALTURA - chefe_img.get_height()
        tela.blit(chefe_img, (pos_x, pos_y))

    # --- NOVO: DESENHAR INTERFACE DA VISUAL NOVEL ---
    # 2. Desenha a caixa de diálogo principal
    caixa_dialogo_rect = pygame.Rect(10, DIALOGO_POS_Y, LARGURA - 20, DIALOGO_ALTURA)
    s = pygame.Surface((caixa_dialogo_rect.width, caixa_dialogo_rect.height), pygame.SRCALPHA)
    s.fill((*COR_CAIXA_DIALOGO, 200)) # 200 de alpha para translucidez
    tela.blit(s, caixa_dialogo_rect.topleft)
    pygame.draw.rect(tela, (255,255,255), caixa_dialogo_rect, 2) # Borda branca

    # 3. Desenha o diálogo atual
    if script_index < len(script):
        linha_atual = script[script_index]
        personagem = linha_atual["personagem"]
        fala = linha_atual["fala"]

        # 4. Desenha a caixa e o nome do personagem (se houver)
        if personagem:
            caixa_nome_rect = pygame.Rect(caixa_dialogo_rect.x + 15, caixa_dialogo_rect.y - 30, 200, 30)
            s_nome = pygame.Surface((caixa_nome_rect.width, caixa_nome_rect.height), pygame.SRCALPHA)
            s_nome.fill((*COR_CAIXA_NOME, 220))
            tela.blit(s_nome, caixa_nome_rect.topleft)
            pygame.draw.rect(tela, (255,255,255), caixa_nome_rect, 2) # Borda

            nome_surface = fonte_nome.render(personagem, True, COR_TEXTO_NOME)
            tela.blit(nome_surface, (caixa_nome_rect.x + 10, caixa_nome_rect.y + 5))

        # 5. Desenha o texto da fala com quebra de linha
        texto_rect = pygame.Rect(caixa_dialogo_rect.x + 15, caixa_dialogo_rect.y + 15, caixa_dialogo_rect.width - 30, caixa_dialogo_rect.height - 30)
        draw_text_wrapped(tela, fala, fonte_dialogo, COR_TEXTO_DIALOGO, texto_rect)

    # 6. Desenha a câmera e o texto do gesto por cima de tudo
    if success:
        frame_rgb_cam = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_pygame = np.rot90(frame_rgb_cam)
        cam_surface = pygame.surfarray.make_surface(frame_pygame)
        cam_surface = pygame.transform.scale(cam_surface, (CAM_LARGURA, CAM_ALTURA))
        tela.blit(cam_surface, CAM_POS)
        pygame.draw.rect(tela, (255, 255, 255), (*CAM_POS, CAM_LARGURA, CAM_ALTURA), 3)
        texto_surface = fonte_gesto.render(f"Gesto: {recognized_letter}", True, COR_TEXTO_GESTO)
        tela.blit(texto_surface, (CAM_POS_X, CAM_POS_Y + CAM_ALTURA + 5))

    # 7. Atualiza a tela
    pygame.display.flip()

# --- 8. FINALIZAÇÃO ---
print("Encerrando o jogo...")
cap.release()
pygame.quit()