import pygame
import time
import random
import json
import os

# Globais para controle de tela cheia e superfícies de desenho
tela_cheia_ativa = False
superficie_de_desenho = None  # Superfície interna onde o jogo é renderizado (tamanho de design fixo)
tela_fisica_final = None      # A tela real que é exibida (janela ou tela cheia)

# Configurações de Tela e Jogo (Dimensões de Design)
COBRINHA_TAM = 36 
LARGURA_TELA = 36 * 22 
ALTURA_JOGO = 36 * 16   
ALTURA_HUD = 60      
ALTURA_TOTAL_JANELA = ALTURA_JOGO + ALTURA_HUD 
Title = 'Jogo da Cobrinha - Toy Story Edition'

# Inicialização principal do Pygame
pygame.init()
pygame.joystick.init() 
clock = pygame.time.Clock()

# Inicializa a superfície de desenho interna com as dimensões de design
superficie_de_desenho = pygame.Surface((LARGURA_TELA, ALTURA_TOTAL_JANELA))

# --- NOVAS FUNÇÕES PARA TELA CHEIA ---
def configurar_janela_e_tela():
    """Configura ou reconfigura a janela principal do Pygame (tela física)."""
    global tela_fisica_final, tela_cheia_ativa, LARGURA_TELA, ALTURA_TOTAL_JANELA, Title
    
    flags = pygame.HWSURFACE | pygame.DOUBLEBUF 
    
    if tela_cheia_ativa:
        flags |= pygame.FULLSCREEN
        tela_fisica_final = pygame.display.set_mode((0, 0), flags) # (0,0) usa resolução do desktop
    else:
        tela_fisica_final = pygame.display.set_mode((LARGURA_TELA, ALTURA_TOTAL_JANELA), flags)
    
    pygame.display.set_caption(Title)

def blit_escalado_e_centralizado(origem_surf, destino_surf):
    """
    Escala a origem_surf para caber na destino_surf mantendo a proporção
    e a centraliza, preenchendo o restante com preto.
    """
    orig_largura, orig_altura = origem_surf.get_size()
    dest_largura, dest_altura = destino_surf.get_size()

    if orig_largura == 0 or orig_altura == 0:
        destino_surf.fill((0, 0, 0)) 
        return

    escala_l = dest_largura / orig_largura
    escala_a = dest_altura / orig_altura
    escala = min(escala_l, escala_a)

    nova_largura = int(orig_largura * escala)
    nova_altura = int(orig_altura * escala)

    if nova_largura > 0 and nova_altura > 0:
        surf_escalada = pygame.transform.smoothscale(origem_surf, (nova_largura, nova_altura))
        pos_x = (dest_largura - nova_largura) // 2
        pos_y = (dest_altura - nova_altura) // 2
        
        destino_surf.fill((0, 0, 0)) 
        destino_surf.blit(surf_escalada, (pos_x, pos_y))
    else:
        destino_surf.fill((0,0,0))
# --- FIM DAS NOVAS FUNÇÕES PARA TELA CHEIA ---

# Configura a janela/tela física inicial
configurar_janela_e_tela()


VELOCIDADE_COBRA_BASE = 10

# Tamanho fontes 
font_creditos = pygame.font.SysFont("Comic Sans MS", 20) 
fonts_geral = pygame.font.SysFont('Arial', 32) 
font_pequena = pygame.font.SysFont('Arial', 26) 
font_hud = pygame.font.SysFont('Arial', 26) 
font_recordes_lista = pygame.font.SysFont('Arial', 18)

imagems_folder = "imagems"

# Imagens do jogo - Redimensionadas para as dimensões de design
img_fundo_original = pygame.image.load(os.path.join(imagems_folder, 'fundo.jpg'))
img_fundo = pygame.transform.scale(img_fundo_original, (LARGURA_TELA, ALTURA_JOGO))

menu_fundo_original = pygame.image.load(os.path.join(imagems_folder, "menu.jpg"))
menu_fundo = pygame.transform.scale(menu_fundo_original, (LARGURA_TELA, ALTURA_TOTAL_JANELA))

imagem_morte_original = pygame.image.load(os.path.join(imagems_folder, 'tela_game_over.jpeg'))
imagem_morte = pygame.transform.scale(imagem_morte_original, (LARGURA_TELA, ALTURA_TOTAL_JANELA))

img_cabeca1_original = pygame.image.load(os.path.join(imagems_folder, 'carro_cima1.png'))
img_cabeca1 = pygame.transform.scale(img_cabeca1_original, (COBRINHA_TAM, COBRINHA_TAM))
img_cabeca2_original = pygame.image.load(os.path.join(imagems_folder, 'carro_baixo.png'))
img_cabeca2 = pygame.transform.scale(img_cabeca2_original, (COBRINHA_TAM, COBRINHA_TAM))
img_cabeca3_original = pygame.image.load(os.path.join(imagems_folder, 'carro_bolsonaro.png'))
img_cabeca3 = pygame.transform.scale(img_cabeca3_original, (COBRINHA_TAM, COBRINHA_TAM))
img_cabeca4_original = pygame.image.load(os.path.join(imagems_folder, 'carro_lula.png'))
img_cabeca4 = pygame.transform.scale(img_cabeca4_original, (COBRINHA_TAM, COBRINHA_TAM))

img_boneco1 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'alien.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco2 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'batata.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco3 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'bola.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco4 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'buzz.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco5 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'cachorro.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco6 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'garfo.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco7 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'lotsu.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco8 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'pingim.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco9 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'mamaco.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco10 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'rex.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco11 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'woody.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco12 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'porco_dointer.png')), (COBRINHA_TAM, COBRINHA_TAM))
img_boneco13 = pygame.transform.scale(pygame.image.load(os.path.join(imagems_folder, 'asa_buzz.png')), (COBRINHA_TAM, COBRINHA_TAM)) 
bonecos = [img_boneco1, img_boneco2, img_boneco3, img_boneco4, img_boneco5,
           img_boneco6, img_boneco7, img_boneco8, img_boneco9, img_boneco10,
           img_boneco11, img_boneco12, img_boneco13]
try:
    img_titulo_menu_original = pygame.image.load(os.path.join(imagems_folder, 'sprite_2.png'))
    img_titulo_menu = pygame.transform.scale(img_titulo_menu_original, (440, 200)) 
except pygame.error as e:
    print(f"Erro ao carregar 'sprite_2.png': {e}"); img_titulo_menu = None
try:
    img_placar_recordes_original = pygame.image.load(os.path.join(imagems_folder, 'sprite_5.png'))
    img_placar_recordes = pygame.transform.scale(img_placar_recordes_original, (580, 580)) 
except pygame.error as e:
    print(f"Erro ao carregar 'sprite_5.png': {e}"); img_placar_recordes = None

# Definindo as cores
branco = (255, 255, 255); preto = (0, 0, 0); vermelho = (220, 20, 60); VERDE=(0, 128, 0 ) 
azul = (0, 100, 255); cinza_original = (128, 128, 128); COR_FUNDO_HUD = (40, 40, 60) 
COR_TEXTO_HUD = (230, 230, 250); dourado_escuro = (204, 153, 0); cinza_escuro = (80, 80, 80) 
marrom_claro_bronze = (184, 115, 51); laranja_recorde = (200, 100, 0) 

# ============= SISTEMA DE RECORDES (JÁ MODIFICADO PARA 10) =============
ARQUIVO_RECORDES = "recordes.json"
def carregar_recordes():
    if os.path.exists(ARQUIVO_RECORDES):
        try:
            with open(ARQUIVO_RECORDES, 'r', encoding='utf-8') as f:
                recordes = json.load(f)
                recordes.sort(key=lambda x: x['score'], reverse=True)
                return recordes[:10] 
        except (json.JSONDecodeError, FileNotFoundError): return []
    return []

def salvar_recordes(recordes):
    try:
        with open(ARQUIVO_RECORDES, 'w', encoding='utf-8') as f:
            json.dump(recordes, f, ensure_ascii=False, indent=2)
    except IOError: print("Erro ao salvar recordes.")

def adicionar_recorde(nome, score_val):
    recordes = carregar_recordes() 
    novo_recorde = {"nome": nome, "score": score_val}
    recordes.append(novo_recorde)
    recordes.sort(key=lambda x: x['score'], reverse=True)
    recordes = recordes[:10] 
    salvar_recordes(recordes)

def eh_novo_recorde(score_val):
    recordes = carregar_recordes() 
    if not recordes or len(recordes) < 10: return True
    return score_val > recordes[-1]['score']

def tela_inserir_nome(score_atual):
    global tela_cheia_ativa # Para permitir alternar tela cheia
    nome = ""; inserindo_nome = True; cursor_visivel = True
    tempo_cursor = 0; confirmado = False
    y_offset_base = ALTURA_TOTAL_JANELA // 2 - 150 
    while inserindo_nome:
        tempo_cursor += clock.get_time()
        if tempo_cursor > 500: cursor_visivel = not cursor_visivel; tempo_cursor = 0
        
        superficie_de_desenho.blit(menu_fundo, (0, 0))
        titulo = fonts_geral.render("NOVO RECORDE!", True, VERDE)
        superficie_de_desenho.blit(titulo, titulo.get_rect(center=(LARGURA_TELA//2, y_offset_base)))
        score_text = fonts_geral.render(f"Pontuação: {score_atual}", True, preto)
        superficie_de_desenho.blit(score_text, score_text.get_rect(center=(LARGURA_TELA//2, y_offset_base + 60)))
        instrucao = font_pequena.render("Digite seu nome (3-15 chars):", True, preto)
        superficie_de_desenho.blit(instrucao, instrucao.get_rect(center=(LARGURA_TELA//2, y_offset_base + 120)))
        nome_display = nome + ("_" if cursor_visivel else "")
        nome_text = fonts_geral.render(nome_display, True, preto)
        superficie_de_desenho.blit(nome_text, nome_text.get_rect(center=(LARGURA_TELA//2, y_offset_base + 180)))
        confirma_text_str = "Pressione ENTER ou A para confirmar" if len(nome) >= 3 else "Mínimo 3 caracteres"
        cor_confirma = VERDE if len(nome) >=3 else vermelho
        confirma_text = font_pequena.render(confirma_text_str, True, cor_confirma)
        superficie_de_desenho.blit(confirma_text, confirma_text.get_rect(center=(LARGURA_TELA//2, y_offset_base + 240)))
        esc_text = font_pequena.render("ESC ou B para cancelar (nome será 'JOGADOR')", True, cinza_original)
        superficie_de_desenho.blit(esc_text, esc_text.get_rect(center=(LARGURA_TELA//2, y_offset_base + 290)))
        
        blit_escalado_e_centralizado(superficie_de_desenho, tela_fisica_final)
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11: tela_cheia_ativa = not tela_cheia_ativa; configurar_janela_e_tela()
                elif event.key == pygame.K_RETURN and len(nome) >= 3: inserindo_nome = False; confirmado = True
                elif event.key == pygame.K_BACKSPACE: nome = nome[:-1]
                elif event.key == pygame.K_ESCAPE: inserindo_nome = False; confirmado = False; nome = "JOGADOR"
                elif len(nome) < 15 and event.unicode.isprintable(): nome += event.unicode.upper()
            if event.type == pygame.JOYBUTTONDOWN:
                if pygame.joystick.get_count() > 0:
                    joystick = pygame.joystick.Joystick(event.joy)
                    if joystick.get_button(0) and len(nome) >= 3: inserindo_nome = False; confirmado = True
                    elif joystick.get_button(1): inserindo_nome = False; confirmado = False; nome = "JOGADOR"
        clock.tick(30)
    return nome.strip().upper() if confirmado and nome.strip() else "JOGADOR"

def tela_recordes():
    global tela_cheia_ativa # Para permitir alternar tela cheia
    recordes = carregar_recordes()
    visualizando = True
    y_titulo_texto = ALTURA_TOTAL_JANELA * 0.08 
    placar_x_img_rel = 0; placar_y_img_rel = 0; largura_imagem_placar = 0; altura_imagem_placar = 0
    if img_placar_recordes:
        placar_x_img_rel = LARGURA_TELA // 2 - img_placar_recordes.get_width() // 2
        placar_y_img_rel = int(y_titulo_texto + 40)
        largura_imagem_placar = img_placar_recordes.get_width()
        altura_imagem_placar = img_placar_recordes.get_height()
    
    espacamento_linha_recorde = 25 
    linha_exemplo_str = f"{'99º':<4} {'NOMEMAXIMO':<11} {'9999':>4}" 
    texto_exemplo_render = font_recordes_lista.render(linha_exemplo_str, True, preto)
    largura_texto_exemplo = texto_exemplo_render.get_width()
    offset_lista_x_dentro_placar_rel = (largura_imagem_placar // 2) - (largura_texto_exemplo // 2)
    offset_lista_y_dentro_placar_rel = 140 # Ajustado para começar no topo da área de escrita
    y_voltar = ALTURA_TOTAL_JANELA - 40

    while visualizando:
        superficie_de_desenho.blit(menu_fundo, (0, 0)) 
        titulo_texto_render = fonts_geral.render("MELHORES PONTUAÇÕES", True, VERDE)
        superficie_de_desenho.blit(titulo_texto_render, titulo_texto_render.get_rect(center=(LARGURA_TELA//2, int(y_titulo_texto))))
        if img_placar_recordes:
            superficie_de_desenho.blit(img_placar_recordes, (placar_x_img_rel, placar_y_img_rel))
        
        if recordes:
            for i, recorde_item in enumerate(recordes):
                posicao = f"{i+1}º"; nome_rec = recorde_item['nome'][:10]; score_rec = recorde_item['score']
                cor = preto 
                if i == 0: cor = dourado_escuro
                elif i == 1: cor = cinza_escuro 
                elif i == 2: cor = marrom_claro_bronze
                linha = f"{posicao:<4} {nome_rec:<11} {score_rec:>4}" 
                texto = font_recordes_lista.render(linha, True, cor)
                texto_abs_x = placar_x_img_rel + offset_lista_x_dentro_placar_rel
                texto_abs_y = placar_y_img_rel + offset_lista_y_dentro_placar_rel + (i * espacamento_linha_recorde) 
                superficie_de_desenho.blit(texto, texto.get_rect(topleft=(texto_abs_x, texto_abs_y)))
        elif img_placar_recordes: 
            sem_recordes_msg = "Nenhum recorde ainda!"
            sem_recordes = font_recordes_lista.render(sem_recordes_msg, True, preto)
            centro_x_msg = placar_x_img_rel + (largura_imagem_placar // 2)
            centro_y_msg = placar_y_img_rel + (altura_imagem_placar // 2)
            superficie_de_desenho.blit(sem_recordes, sem_recordes.get_rect(center=(centro_x_msg, centro_y_msg)))
        else: 
            sem_recordes = font_recordes_lista.render("Nenhum recorde ainda!", True, preto)
            superficie_de_desenho.blit(sem_recordes, sem_recordes.get_rect(center=(LARGURA_TELA//2, ALTURA_TOTAL_JANELA//2)))

        voltar_text = font_pequena.render("Pressione ESC ou B para voltar ao menu", True, VERDE)
        superficie_de_desenho.blit(voltar_text, voltar_text.get_rect(center=(LARGURA_TELA//2, y_voltar)))
        
        blit_escalado_e_centralizado(superficie_de_desenho, tela_fisica_final)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11: tela_cheia_ativa = not tela_cheia_ativa; configurar_janela_e_tela()
                elif event.key == pygame.K_ESCAPE: visualizando = False
            if event.type == pygame.JOYBUTTONDOWN:
                if pygame.joystick.get_count() > 0:
                    joystick = pygame.joystick.Joystick(event.joy)
                    if joystick.get_button(1): visualizando = False
        clock.tick(30)

controle = None
def configurar_controle():
    global controle; joystick_count = pygame.joystick.get_count()
    if joystick_count > 0:
        try: controle = pygame.joystick.Joystick(0); controle.init(); print(f"Controle detectado: {controle.get_name()}")
        except pygame.error as e: print(f"Erro ao inicializar joystick: {e}"); controle = None
    else: controle = None; print("Nenhum controle detectado.")

configurar_controle()

def menu_inicial():
    global tela_cheia_ativa # Para permitir alternar tela cheia
    menu_ativo = True; opcao_selecionada = 0
    y_titulo_img = ALTURA_TOTAL_JANELA * 0.25 
    altura_titulo = img_titulo_menu.get_height() if img_titulo_menu else 100 
    y_offset_base = int(y_titulo_img + altura_titulo // 2 + 80)

    while menu_ativo:
        superficie_de_desenho.blit(menu_fundo, (0, 0))
        if img_titulo_menu:
            superficie_de_desenho.blit(img_titulo_menu, img_titulo_menu.get_rect(center=(LARGURA_TELA//2, int(y_titulo_img))))
        else: 
            titulo_fallback = fonts_geral.render("JOGO DA COBRINHA!", True, VERDE)
            superficie_de_desenho.blit(titulo_fallback, titulo_fallback.get_rect(center=(LARGURA_TELA//2, int(y_titulo_img))))
        
        cor_jogar = vermelho if opcao_selecionada == 0 else preto
        cor_recordes = vermelho if opcao_selecionada == 1 else preto
        jogar_text = fonts_geral.render("1 - JOGAR", True, cor_jogar)
        superficie_de_desenho.blit(jogar_text, jogar_text.get_rect(center=(LARGURA_TELA//2, y_offset_base )))
        recordes_text = fonts_geral.render("2 - RECORDES", True, cor_recordes)
        superficie_de_desenho.blit(recordes_text, recordes_text.get_rect(center=(LARGURA_TELA//2, y_offset_base + 60)))
        instrucoes = font_pequena.render("Setas/D-pad: Navegar | ENTER/A: Selecionar", True, preto)
        superficie_de_desenho.blit(instrucoes, instrucoes.get_rect(center=(LARGURA_TELA//2, y_offset_base + 130))) 
        
        controle_info_str = f"Controle: {controle.get_name()}" if controle else "Controle desconectado"
        cor_controle = preto
        if controle:
            try: controle.get_name() # Verifica se o controle ainda está ativo
            except pygame.error: controle_info_str = "Controle desconectado"; configurar_controle() # Tenta reconfigurar
        
        controle_info = font_creditos.render(controle_info_str, True, cor_controle)
        superficie_de_desenho.blit(controle_info, controle_info.get_rect(center=(LARGURA_TELA//2, y_offset_base + 190)))
        creditos = font_creditos.render("Jogo by: Dani, Mota, Paulo", False, branco)
        superficie_de_desenho.blit(creditos, creditos.get_rect(center=(LARGURA_TELA//2, ALTURA_TOTAL_JANELA - 35)))
        
        blit_escalado_e_centralizado(superficie_de_desenho, tela_fisica_final)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11: tela_cheia_ativa = not tela_cheia_ativa; configurar_janela_e_tela()
                elif event.key == pygame.K_UP: opcao_selecionada = 0
                elif event.key == pygame.K_DOWN: opcao_selecionada = 1
                elif event.key == pygame.K_1: return "JOGAR"
                elif event.key == pygame.K_2: tela_recordes(); 
                elif event.key == pygame.K_RETURN:
                    if opcao_selecionada == 0: return "JOGAR"
                    else: tela_recordes(); 
                elif event.key == pygame.K_ESCAPE: pygame.quit(); quit()
            if controle and event.type == pygame.JOYHATMOTION:
                if event.value[1] == 1: opcao_selecionada = 0
                elif event.value[1] == -1: opcao_selecionada = 1
            if controle and event.type == pygame.JOYBUTTONDOWN:
                try:
                    if controle.get_button(0):
                        if opcao_selecionada == 0: return "JOGAR"
                        else: tela_recordes(); 
                except pygame.error: configurar_controle()
        clock.tick(30)

def desenhar_hud(pontos):
    pygame.draw.rect(superficie_de_desenho, COR_FUNDO_HUD, [0, 0, LARGURA_TELA, ALTURA_HUD])
    value = font_hud.render("Toys Pegos: " + str(pontos), True, COR_TEXTO_HUD)
    superficie_de_desenho.blit(value, [15, ALTURA_HUD / 2 - value.get_height() / 2])
    pygame.draw.line(superficie_de_desenho, cinza_original, (0, ALTURA_HUD -1), (LARGURA_TELA, ALTURA_HUD-1), 1)

def morte_texto_func(): # Desenha na superficie_de_desenho
    value = fonts_geral.render("Você perdeu Háhá!", False, vermelho)
    superficie_de_desenho.blit(value, value.get_rect(center=(LARGURA_TELA//2, ALTURA_TOTAL_JANELA * 0.35))) 

def regame_texto_func(): # Desenha na superficie_de_desenho
    value = fonts_geral.render("Aperte [ESPAÇO] ou [A] para jogar de novo", False, branco)
    superficie_de_desenho.blit(value, value.get_rect(center=(LARGURA_TELA//2, ALTURA_TOTAL_JANELA * 0.65))) 

def credito_texto_func(): # Desenha na superficie_de_desenho
    credito_val = font_creditos.render("Jogo by: Dani, Mota, Paulo", False, laranja_recorde) 
    superficie_de_desenho.blit(credito_val, credito_val.get_rect(center=(LARGURA_TELA//2, ALTURA_TOTAL_JANELA * 0.9))) 

def desenhar_cobra(snake_block_size, snake_list, head_orientation_direction, corpo_bonecos_imgs):
    for i, pos in enumerate(snake_list[:-1]):
        img_corpo = corpo_bonecos_imgs[i] if i < len(corpo_bonecos_imgs) else None
        if img_corpo: superficie_de_desenho.blit(img_corpo, (pos[0], pos[1]))
        else: pygame.draw.rect(superficie_de_desenho, preto, [pos[0], pos[1], snake_block_size, snake_block_size])
    if snake_list:
        head = snake_list[-1]
        cabecas = {"CIMA": img_cabeca1, "BAIXO": img_cabeca2, "DIREITA": img_cabeca3, "ESQUERDA": img_cabeca4}
        cabeca_atual = cabecas.get(head_orientation_direction, img_cabeca1) # Padrão para cima se não especificado
        superficie_de_desenho.blit(cabeca_atual, (head[0], head[1]))

def escolher_novo_boneco():
    if random.random() < 0.1: return img_boneco13
    outros_bonecos = [b for b in bonecos if b != img_boneco13]
    return random.choice(outros_bonecos) if outros_bonecos else random.choice(bonecos)

def posicao_dentro_cobra(x, y, snake_list, block_size):
    for segmento in snake_list:
        if (x < segmento[0] + block_size and x + block_size > segmento[0] and
            y < segmento[1] + block_size and y + block_size > segmento[1]):
            return True
    return False

def gameLoop():
    global tela_cheia_ativa # Para permitir alternar tela cheia
    game_over_flag = False; game_close_flag = False 
    snake_planned_direction = "NENHUM"; snake_actual_direction = "NENHUM"
    x1 = round((LARGURA_TELA / 2) / COBRINHA_TAM) * COBRINHA_TAM
    y1 = round((ALTURA_JOGO / 2) / COBRINHA_TAM) * COBRINHA_TAM + ALTURA_HUD
    snake_list = []; length_of_snake = 1; corpo_bonecos = []
    velocidade_atual = VELOCIDADE_COBRA_BASE; efeito_velocidade_ativo = False
    foodx = random.randrange(0, LARGURA_TELA // COBRINHA_TAM) * COBRINHA_TAM
    foody = random.randrange(0, ALTURA_JOGO // COBRINHA_TAM) * COBRINHA_TAM + ALTURA_HUD
    boneco_atual = random.choice(bonecos)

    while not game_over_flag: 
        while game_close_flag: 
            pontuacao_final = length_of_snake - 1; novo_recorde_salvo = False
            if eh_novo_recorde(pontuacao_final) and pontuacao_final > 0:
                nome_jogador = tela_inserir_nome(pontuacao_final)
                if nome_jogador: adicionar_recorde(nome_jogador, pontuacao_final); novo_recorde_salvo = True
            
            esperando_decisao_final = True
            y_offset_gameover_base = ALTURA_TOTAL_JANELA // 2 - 100 
            while esperando_decisao_final:
                superficie_de_desenho.blit(imagem_morte, (0, 0))
                score_final_txt = fonts_geral.render(f"Toys Pegos: {pontuacao_final}", True, dourado_escuro) 
                superficie_de_desenho.blit(score_final_txt, score_final_txt.get_rect(center=(LARGURA_TELA//2, y_offset_gameover_base - 40))) 
                morte_texto_func(); regame_texto_func() 
                exit_text = font_pequena.render("Pressione [ESC] ou [B] para Menu", False, branco)
                superficie_de_desenho.blit(exit_text, exit_text.get_rect(center=(LARGURA_TELA//2, int(ALTURA_TOTAL_JANELA * 0.75)))) 
                credito_texto_func() 
                if novo_recorde_salvo:
                    recorde_msg = font_pequena.render("NOVO RECORDE SALVO!", True, dourado_escuro) 
                    superficie_de_desenho.blit(recorde_msg, recorde_msg.get_rect(center=(LARGURA_TELA//2, int(ALTURA_TOTAL_JANELA * 0.85)))) 
                
                blit_escalado_e_centralizado(superficie_de_desenho, tela_fisica_final)
                pygame.display.flip()
                
                for event in pygame.event.get():
                    if event.type == pygame.QUIT: pygame.quit(); quit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_F11: tela_cheia_ativa = not tela_cheia_ativa; configurar_janela_e_tela()
                        elif event.key == pygame.K_ESCAPE: esperando_decisao_final = False; game_close_flag = False; game_over_flag = True   
                        elif event.key == pygame.K_SPACE: gameLoop(); return    
                    if controle and event.type == pygame.JOYBUTTONDOWN:
                        try:
                            if controle.get_button(0): gameLoop(); return 
                            elif controle.get_button(1): esperando_decisao_final = False; game_close_flag = False; game_over_flag = True
                        except pygame.error: configurar_controle()
                clock.tick(15) 
            if not game_over_flag: game_over_flag = True # Sai do loop game_close se não for jogar de novo

        # Loop principal do jogo
        for event in pygame.event.get():
            if event.type == pygame.QUIT: game_over_flag = True 
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11: tela_cheia_ativa = not tela_cheia_ativa; configurar_janela_e_tela()
            # Lógica de input da cobra (sem alterações diretas de `dis`)
            input_direction_candidate = "NENHUM"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a or event.key == pygame.K_LEFT: input_direction_candidate = "ESQUERDA"
                elif event.key == pygame.K_d or event.key == pygame.K_RIGHT: input_direction_candidate = "DIREITA"
                elif event.key == pygame.K_w or event.key == pygame.K_UP: input_direction_candidate = "CIMA"
                elif event.key == pygame.K_s or event.key == pygame.K_DOWN: input_direction_candidate = "BAIXO"
            if controle and event.type == pygame.JOYHATMOTION:
                dpad_x, dpad_y = event.value
                if dpad_x == -1: input_direction_candidate = "ESQUERDA"
                elif dpad_x == 1: input_direction_candidate = "DIREITA"
                elif dpad_y == 1: input_direction_candidate = "CIMA"
                elif dpad_y == -1: input_direction_candidate = "BAIXO"
            
            if input_direction_candidate != "NENHUM":
                can_accept_input = False
                if snake_actual_direction == "NENHUM": can_accept_input = True
                elif input_direction_candidate == "ESQUERDA" and snake_actual_direction != "DIREITA": can_accept_input = True
                elif input_direction_candidate == "DIREITA" and snake_actual_direction != "ESQUERDA": can_accept_input = True
                elif input_direction_candidate == "CIMA" and snake_actual_direction != "BAIXO": can_accept_input = True
                elif input_direction_candidate == "BAIXO" and snake_actual_direction != "CIMA": can_accept_input = True
                if can_accept_input: snake_planned_direction = input_direction_candidate
            
            if event.type == pygame.USEREVENT: 
                if efeito_velocidade_ativo:
                    velocidade_atual = VELOCIDADE_COBRA_BASE
                    efeito_velocidade_ativo = False
                    pygame.time.set_timer(pygame.USEREVENT, 0) 

        current_x_change = 0; current_y_change = 0
        if snake_planned_direction == "ESQUERDA": current_x_change = -COBRINHA_TAM
        elif snake_planned_direction == "DIREITA": current_x_change = COBRINHA_TAM
        elif snake_planned_direction == "CIMA": current_y_change = -COBRINHA_TAM
        elif snake_planned_direction == "BAIXO": current_y_change = COBRINHA_TAM

        if snake_planned_direction != "NENHUM": x1 += current_x_change; y1 += current_y_change

        if x1 < 0 or x1 > LARGURA_TELA - COBRINHA_TAM or \
           y1 < ALTURA_HUD or y1 > ALTURA_TOTAL_JANELA - COBRINHA_TAM: 
            game_close_flag = True; 
        if game_close_flag: continue 

        superficie_de_desenho.blit(img_fundo, (0, ALTURA_HUD)) 
        superficie_de_desenho.blit(boneco_atual, (foodx, foody)) 

        snake_head = [x1, y1]
        if current_x_change != 0 or current_y_change != 0 or length_of_snake == 1:
            snake_list.append(snake_head)
            if len(snake_list) > length_of_snake: del snake_list[0] 

        for x_segment in snake_list[:-1]:
            if x_segment == snake_head: game_close_flag = True; break 
        if game_close_flag: continue 
        
        desenhar_cobra(COBRINHA_TAM, snake_list, snake_planned_direction, corpo_bonecos)
        desenhar_hud(length_of_snake - 1) 
        
        blit_escalado_e_centralizado(superficie_de_desenho, tela_fisica_final)
        pygame.display.flip() 

        if current_x_change != 0 or current_y_change != 0: snake_actual_direction = snake_planned_direction

        if x1 == foodx and y1 == foody:
            if boneco_atual == img_boneco13 and not efeito_velocidade_ativo:
                velocidade_atual = VELOCIDADE_COBRA_BASE + 7; efeito_velocidade_ativo = True
                pygame.time.set_timer(pygame.USEREVENT, 3000)
            elif boneco_atual != img_boneco13 and not efeito_velocidade_ativo : 
                velocidade_atual = VELOCIDADE_COBRA_BASE
            valid_position = False
            while not valid_position:
                foodx = random.randrange(0, LARGURA_TELA // COBRINHA_TAM) * COBRINHA_TAM
                foody = random.randrange(0, ALTURA_JOGO // COBRINHA_TAM) * COBRINHA_TAM + ALTURA_HUD
                valid_position = not posicao_dentro_cobra(foodx, foody, snake_list, COBRINHA_TAM)
            length_of_snake += 1; 
            corpo_bonecos.insert(0, boneco_atual); boneco_atual = escolher_novo_boneco() 
        clock.tick(velocidade_atual) 

def main():
    while True:
        acao = menu_inicial()
        if acao == "JOGAR":
            gameLoop()

if __name__ == '__main__':
    main()
    pygame.quit() 
    quit()