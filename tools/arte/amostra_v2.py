"""Direção de arte V2, Fase 1: amostras para aprovação. NÃO substitui nenhum asset do jogo.

Gera em docs/arte/capturas/:
  amostra_v2.png (640×360) e amostra_v2_2x.png: praça de Valesol de manhã, Ícaro, Dona Custódia,
  a Pamonha e a caixa de diálogo nova;
  amostra_v2_personagens.png: Ícaro 16×32 nas 4 direções + caminhada e retratos antes/depois.

Uso: python3 tools/arte/amostra_v2.py      (regras em docs/arte/GUIA_DE_ESTILO_V2.md)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont
from px import C, RAIZ, col, mix, mul, rnd

CAP = os.path.join(RAIZ, 'docs', 'arte', 'capturas')
_VT = os.path.join(RAIZ, 'node_modules', '@fontsource', 'vt323', 'files', 'vt323-latin-400-normal.woff')

# ---------------------------------------------------------------- paleta V2 (59 cores; ver GUIA_DE_ESTILO_V2.md)
P = dict(
    # neutros e luz/sombra (nada de preto puro)
    contorno='#4a3040', contorno2='#6b4a5a', sombra='#3d3a6e', luz='#fff4c8', branco='#f8f4ec', texto='#5a3a2a',
    # grama e folhagem (sombras puxadas para o azul)
    g0='#2f5a52', g1='#4a8048', g2='#6fa24c', g3='#94c058', g4='#c4dc78',
    f0='#2a4a4a', f1='#3a6a4a', f2='#559048', f3='#80b450', f4='#b4d470',
    # terra e pedra
    t0='#8c6a50', t1='#b88e64', t2='#d4ae7c', t3='#ecd2a0',
    p0='#615d7a', p1='#85839c', p2='#a8a6b8', p3='#d0ccd8',
    # madeira
    m0='#5a3634', m1='#7a4a3a', m2='#9c6444', m3='#c08858', m4='#e0b07c',
    # telhado terracota e telhado azul
    r1='#94403e', r2='#bc5a46', r3='#da7c58', r4='#f0a474',
    a1='#3c5878', a2='#4c7898', a3='#6c9ab8', a4='#a0c4d8',
    # reboco
    w1='#cdb49c', w2='#ead8bc', w3='#f8eed8',
    # água
    h1='#3a80b0', h2='#58a6d0', h3='#8ccfe4', h4='#e0f6f8',
    # flores e acentos
    rosa='#f08aa0', amarelo='#f8d860', lilas='#b89ae0', vermelho='#e05a5a', laranja='#f09a50',
    vidro='#ffe6a0', vidro2='#f4c070',
    # interface
    perg='#fbf0d8', perg2='#f0deb8', perg3='#dcc49a', placa='#c8905c',
)


def sombra_de(b, k=0.78):
    return mix(mul(b, k), P['sombra'], 0.22)


def luz_de(b, k=0.35):
    return mix(b, P['luz'], k)


def contorno(c, escuro=P['contorno'], k=0.55):
    """Contorno colorido: cada pixel de borda é a cor vizinha escurecida e puxada para o ameixa."""
    src = c.im.copy().load()
    for y in range(c.h):
        for x in range(c.w):
            if src[x, y][3] == 0:
                for i, j in ((x, y + 1), (x - 1, y), (x + 1, y), (x, y - 1)):
                    if 0 <= i < c.w and 0 <= j < c.h and src[i, j][3] > 200:
                        c.p[x, y] = mix(mul(src[i, j], 0.5), escuro, k)
                        break
    return c


def fonte(tam=16):
    try:
        return ImageFont.truetype(_VT, tam)
    except OSError:
        return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', tam - 5)


def escreve(c, x, y, t, cor, tam=16):
    d = ImageDraw.Draw(c.im)
    d.fontmode = '1'
    d.text((x, y), t, font=fonte(tam), fill=col(cor))


# ---------------------------------------------------------------- personagens 16×32
ICARO = dict(pele='#f6cba4', cabelo='#ecc35c', estilo='despenteado', olho='#7a5038', camisa='#f3e6c8',
             colete='#8a5a3c', calca='#5b80aa', sapato='#6b4232', remendo='#9cc0d8', colar='#e89ab0')
CUSTODIA = dict(pele='#f2c4a4', cabelo='#e2dcec', estilo='coque', olho='#6a5080', camisa='#efe0c8',
                xale='#b9a3e3', vestido='#8a78ae', sapato='#5a3a34', velha=True)


def personagem(f, d='down', q=0):
    """Quadro 16×32, proporção chibi: cabeça redonda de 15px (~47%), corpo largo e curto.
    q: 0 parado, 1-4 caminhada (1 e 3 com bounce de 1px e passo)."""
    c, k = C(16, 32), C(16, 32)
    oy = -1 if q in (1, 3) else 0
    passo = {1: 1, 3: -1}.get(q, 0)
    lado = d in ('left', 'right')
    esp = (lambda x: 15 - x) if d == 'left' else (lambda x: x)       # desenha virado à direita e espelha
    pele, pS = f['pele'], sombra_de(f['pele'], 0.84)
    cab, cS, cL = f['cabelo'], sombra_de(f['cabelo']), luz_de(f['cabelo'], 0.45)
    vest, sap = f.get('vestido'), f['sapato']
    R = lambda x, y, w, h, cor: [k.px(esp(i), j, cor) for j in range(y, y + h) for i in range(x, x + w)]
    # pés e pernas
    if lado:
        if vest:
            R(9 + passo, 28, 3, 2, sap); R(5 - passo, 28, 3, 2, sombra_de(sap))
        else:
            R(5 - passo, 23 + oy, 3, 5 - oy, sombra_de(f['calca'])); R(8 + passo, 23 + oy, 3, 5 - oy, f['calca'])
            R(4 - passo, 28, 4, 2, sombra_de(sap)); R(8 + passo, 28, 4, 2, sap)
    else:
        le, ld = (1 if passo < 0 else 0), (1 if passo > 0 else 0)
        if not vest:
            R(4, 23 + oy, 4, 5 - oy - le, f['calca']); R(8, 23 + oy, 4, 5 - oy - ld, sombra_de(f['calca']))
            if f.get('remendo') and d == 'down':
                R(9, 24 + oy, 2, 2, f['remendo'])
        R(4, 28 - le, 4, 2, sap); R(8, 28 - ld, 4, 2, sombra_de(sap))
    # tronco e braços
    ty = 15 + oy
    if vest:
        vs = sombra_de(vest)
        for j in range(10):
            w = (8 if lado else 9) + j // 3
            x0 = 8 - w // 2
            R(x0, ty + 4 + j, w, 1, vest); R(x0 + w - 2, ty + 4 + j, 2, 1, vs)
        xa, xw = (3, 10) if lado else (2, 12)
        R(xa, ty, xw, 4, f['xale']); R(xa, ty + 3, xw, 1, sombra_de(f['xale']))
        R(6, ty + 4, 5 if lado else 4, 2, f['xale']); R(7, ty + 6, 2, 1, f['xale'])
        k.clear(esp(xa) if not lado else 0, ty, 1, 1)
        if lado:
            R(9, ty + 6, 2, 1, pele)
        else:
            R(2, ty + 4, 1, 1, pele); R(13, ty + 4, 1, 1, pS)
    else:
        cam, cv = f['camisa'], f['colete']
        if lado:
            R(4, ty, 8, 8, cam); R(4, ty, 3, 8, cv); R(11, ty, 1, 8, sombra_de(cam))
            ax = 7 + passo
            R(ax, ty + 1, 2, 5, sombra_de(cam)); R(ax, ty + 6, 2, 1, pele)
        elif d == 'up':
            R(3, ty, 10, 8, cv); R(7, ty, 2, 1, cam)
            R(2, ty + 1 - passo, 1, 6, cam); R(13, ty + 1 + passo, 1, 6, sombra_de(cam))
            R(2, ty + 7 - passo, 1, 1, pele); R(13, ty + 7 + passo, 1, 1, pS)
        else:
            R(3, ty, 10, 8, cam); R(3, ty, 3, 8, cv); R(10, ty, 3, 8, sombra_de(cv))
            R(7, ty, 2, 1, pele)
            if f.get('colar'):
                R(7, ty + 2, 2, 1, f['colar']); R(6, ty + 1, 1, 1, mul(f['colar'], 0.8)); R(9, ty + 1, 1, 1, mul(f['colar'], 0.8))
            R(2, ty + 1 + passo, 1, 6, cam); R(13, ty + 1 - passo, 1, 6, sombra_de(cam))
            R(2, ty + 7 + passo, 1, 1, pele); R(13, ty + 7 - passo, 1, 1, pS)
        k.clear(3, ty, 1, 1).clear(12, ty, 1, 1)
    # cabeça (desenhada virada à direita)
    hy = 8.5 + oy
    h = C(16, 32)
    h.ell(8, hy, 7, 7, pele)
    if not lado and d != 'up':
        h.px(0, int(hy) + 1, pele).px(15, int(hy) + 1, pele)
    for y in range(32):
        for x in range(16):
            if h.get(x, y)[3] and ((x + 0.5 - 7) / 7) ** 2 + ((y + 0.5 - hy + 1) / 7) ** 2 > 1:
                h.px(x, y, pS)
    # cabelo
    def dentro(x, y, r=7.6):
        return ((x + 0.5 - 8) / r) ** 2 + ((y + 0.5 - hy + 0.6) / r) ** 2 <= 1
    bang = [7, 7, 6, 5, 6, 5, 5, 6, 5, 5, 6, 5, 6, 7, 7, 7]
    for y in range(18):
        for x in range(16):
            if not dentro(x, y):
                continue
            yy = y - oy
            if d == 'up':
                ok = yy <= 13 - (x % 3 == 1)
            elif lado:
                ok = yy <= (5 if x >= 9 else 6) - (x % 2 if x >= 9 else 0) or (x <= 5 and yy <= 12 - (x % 3 == 2)) or (x <= 7 and yy <= 8)
            else:
                ok = yy <= bang[x] - 1 or ((x <= 1 or x >= 14) and yy <= 11) or ((x == 2 or x == 13) and yy <= 9)
            if f['estilo'] == 'coque' and not lado and d != 'up':
                ok = yy <= (4 + (abs(x - 7.5) > 3) + (abs(x - 7.5) > 5) * 3) and not (x in (7, 8) and yy > 2) or ((x <= 1 or x >= 14) and yy <= 10)
            if ok:
                h.px(x, y, cab)
    if f['estilo'] == 'despenteado':
        for (x, y) in [(5, 0), (6, 0), (10, 0), (11, 1), (3, 1), (13, 2)]:
            h.px(x, y + oy, cab)
    else:
        h.ell(8 if not lado else 6, 1.5 + oy, 3, 2.2, cab)
    for y in range(18):
        for x in range(16):
            if h.get(x, y)[:3] == col(cab)[:3] and ((x + 0.5 - 6.6) / 7.2) ** 2 + ((y + 0.5 - hy + 2.2) / 6.8) ** 2 > 1:
                h.px(x, y, cS)
    for x in range(4, 8):
        h.px(x, int(3 + oy - (x in (5, 6))), cL)
    if lado:
        h.px(6, int(hy) + 1, pele).px(6, int(hy) + 2, pS).px(5, int(hy) + 1, pS)
    if d == 'left':
        h = h.flip()
    k.blit(h)
    c.blit(k)
    contorno(c)
    # rosto
    if d != 'up':
        ey = int(hy) - 1
        olhos = [(4, ey), (10, ey)] if not lado else [(11, ey)]
        for (ex, yy) in olhos:
            ex = esp(ex) - (1 if d == 'left' else 0)
            if f.get('velha'):
                c.px(ex, yy + 2, P['contorno']).px(ex + 1, yy + 2, P['contorno']).px(ex, yy + 1, mix(pele, P['contorno'], 0.5))
            else:
                c.rect(ex, yy, 2, 3, P['contorno']).px(ex + 1, yy + 2, f['olho']).px(ex, yy, P['branco'])
        for x in ([3, 12] if not lado else [12]):
            c.px(esp(x), ey + 3, mix(pele, P['rosa'], 0.6))
        mx = [7, 8] if not lado else [13]
        for x in mx:
            c.px(esp(x), ey + 4, mix(pele, '#a04a4a', 0.6))
    c.sombra_chao(8, 30.5, 6, 1.6, '#3d3a6e60')
    return c


def pamonha(q=0):
    c = C(14, 14)
    k = C(14, 14)
    k.ell(7, 8, 5, 4, P['branco']).ell(4, 5, 3, 3, P['branco']).ell(10, 6, 2.2, 2.6, P['branco'])
    k.rect(3, 1, 1, 2, P['vermelho']).rect(4, 0, 1, 3, P['vermelho']).rect(5, 1, 1, 2, P['vermelho'])
    k.rect(0, 5, 2, 1, P['laranja']).px(2, 7, P['vermelho'])
    k.rect(6, 11, 1, 2, P['laranja']).rect(9, 11, 1, 2, P['laranja'])
    for (x, y) in [(6, 9), (7, 10), (8, 10), (9, 9), (11, 9)]:
        k.px(x, y, sombra_de(P['branco'], 0.88))
    c.blit(k)
    contorno(c)
    c.px(3, 4, P['contorno'])
    c.sombra_chao(7, 13, 5, 1, '#3d3a6e60')
    return c


# ---------------------------------------------------------------- retratos 64×64 V2
def moldura_v2(fundo):
    c = C(64, 64)
    for y in range(64):
        for x in range(64):
            dd = ((x - 30) ** 2 + (y - 26) ** 2) ** 0.5
            v = mix(luz_de(fundo, 0.5), fundo, min(1, dd / 34))
            if (x + y) % 2 and 0.55 < dd / 34 < 0.62:
                v = col(fundo)
            c.p[x, y] = v
    for y in range(44, 64):
        for x in range(64):
            if (x // 4 + y // 4) % 2 == 0:
                c.p[x, y] = mix(c.p[x, y], P['branco'], 0.12)
    return c


def recorta(c, r=5):
    for y in range(64):
        for x in range(64):
            cx = r if x < r else (63 - r if x > 63 - r else x)
            cy = r if y < r else (63 - r if y > 63 - r else y)
            if (x - cx) ** 2 + (y - cy) ** 2 > r * r:
                c.p[x, y] = (0, 0, 0, 0)
    return c


def retrato_v2(f, expr, fundo):
    c = moldura_v2(fundo)
    pele, pS = f['pele'], sombra_de(f['pele'], 0.84)
    cab, cS, cL = f['cabelo'], sombra_de(f['cabelo']), luz_de(f['cabelo'], 0.5)
    # cabelo de trás
    k = C(64, 64)
    if f['estilo'] == 'coque':
        k.ell(32, 8, 9, 7, cab).ell(30, 6, 4, 2, cL)
        k.ell(32, 30, 23, 22, cab)
    else:
        k.ell(32, 30, 24, 22, cab)
    c.blit(contorno(k))
    # ombros
    k = C(64, 64)
    if f.get('xale'):
        k.ell(32, 70, 28, 18, f['vestido']).ell(32, 62, 27, 11, f['xale'])
        k.ell(32, 55, 7, 4, pS)
        for x in range(8, 58, 6):
            k.px(x, 66, sombra_de(f['xale'])).px(x + 1, 67, sombra_de(f['xale']))
        k.ell(32, 60, 4, 3, f['camisa'])
    else:
        k.ell(32, 70, 27, 17, f['camisa']).rect(27, 50, 10, 8, pS)
        k.ell(13, 68, 10, 14, f['colete']).ell(51, 68, 10, 14, sombra_de(f['colete']))
        k.line(26, 54, 32, 61, mul(f['colar'], 0.7)).line(38, 54, 32, 61, mul(f['colar'], 0.7))
        k.ell(32, 62, 2.2, 2.2, f['colar']).px(31, 61, P['branco'])
    c.blit(contorno(k))
    # cabeça
    k = C(64, 64)
    k.ell(32, 33, 20, 19, pele)
    k.ell(12, 36, 4, 5, pele).ell(52, 36, 4, 5, pS)
    for y in range(64):
        for x in range(64):
            if k.get(x, y)[:3] == col(pele)[:3] and ((x - 29.5) / 20) ** 2 + ((y - 30.5) / 19) ** 2 > 1:
                k.p[x, y] = col(pS)
    c.blit(contorno(k))
    # olhos grandes
    feliz = expr == 'sorriso'
    for ex in (23, 41):
        if feliz and f.get('velha'):
            for t in range(-4, 5):
                c.px(ex + t, 36 - (2 - abs(t) // 2 if abs(t) < 4 else 0), P['contorno'])
                c.px(ex + t, 37 - (2 - abs(t) // 2 if abs(t) < 4 else 0), P['contorno']) if abs(t) < 3 else None
            c.px(ex + (5 if ex > 32 else -5), 38, pS).px(ex + (6 if ex > 32 else -6), 39, pS)      # pés de galinha
        else:
            c.ell(ex, 36, 4.2, 5.5, P['contorno'])
            c.ell(ex, 37.5, 3.2, 3.6, f['olho'])
            c.ell(ex, 38.5, 1.6, 2, mul(f['olho'], 0.55))
            c.rect(ex - 3, 32, 3, 3, P['branco']).px(ex + 2, 40, P['branco']).px(ex + 1, 40, luz_de(f['olho'], 0.6))
            c.rect(ex - 5, 30, 10, 1, P['contorno'])
            c.px(ex + (5 if ex > 32 else -6), 29, P['contorno'])
        # sobrancelhas
        sb = mul(cab, 0.62) if not f.get('velha') else mix(cab, P['contorno'], 0.45)
        for t in range(-3, 4):
            c.px(ex + t, 25 + (1 if abs(t) == 3 else 0), sb)
    # bochechas, nariz, boca
    for bx in (16, 48):
        k = C(64, 64)
        k.ell(bx, 44, 4.5, 2.4, P['rosa'])
        k.map(lambda v, x, y: v[:3] + (110,))
        c.blit(k)
    c.px(32, 41, pS).px(33, 42, pS)
    bc = '#9c4a52'
    if feliz:
        c.ell(32, 46.5, 5, 3.5, bc).rect(26, 42, 13, 4, pele).rect(28, 46, 9, 1, P['branco']) if False else None
        c.ell(32, 47, 4.5, 3.6, bc)
        c.rect(27, 43, 11, 4, pele)
        c.ell(32, 49, 2.5, 1.4, '#e88a90')
        c.px(27, 46, bc).px(37, 46, bc)
    else:
        c.rect(30, 47, 5, 1, bc).px(29, 46, bc).px(35, 46, bc)
    # franja / cabelo da frente
    k = C(64, 64)
    if f['estilo'] == 'coque':
        for y in range(10, 34):
            for x in range(10, 55):
                dd = ((x - 32) / 21.5) ** 2 + ((y - 31) / 21) ** 2
                lim = 20 + abs(x - 32) // 2 + (3 if abs(x - 32) > 14 else 0)
                if dd <= 1 and (y < lim and not (31 <= x <= 32 and y > 14)):
                    k.px(x, y, cab)
        k.rect(11, 26, 4, 12, cab).rect(49, 26, 4, 12, cab)
        for t in range(10):
            k.px(20 + t, 15 - t // 3, cL).px(36 + t, 13 + t // 3, cL)
    else:
        bord = lambda x: 22 + int((3 - abs((x - 1) % 7 - 3)) * 1.4) + (2 if 24 <= x <= 30 else 0)
        for y in range(6, 40):
            for x in range(8, 57):
                dd = ((x - 32) / 23) ** 2 + ((y - 30) / 22.5) ** 2
                if dd <= 1 and (y < bord(x) or ((x < 14 or x > 50) and y < 38)):
                    k.px(x, y, cab)
        for (x0, y0, x1, y1, xm, ym) in [(28, 10, 37, 2, 30, 1), (36, 10, 44, 6, 42, 3)]:     # redemoinhos
            for i in range(13):
                t = i / 12
                x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * xm + t * t * x1
                y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * ym + t * t * y1
                k.rect(int(x), int(y), 3 - int(t * 2), 3 - int(t * 2), cab)
        for t in range(14):                        # brilho em arco
            k.px(18 + t, 14 - int(3 * math.sin(t / 13 * math.pi)), cL).px(18 + t, 15 - int(3 * math.sin(t / 13 * math.pi)), cL)
    for y in range(64):
        for x in range(64):
            if k.get(x, y)[:3] == col(cab)[:3] and ((x - 28.5) / 23) ** 2 + ((y - 27) / 22) ** 2 > 1:
                k.p[x, y] = col(cS)
    c.blit(contorno(k))
    return recorta(c)


# ---------------------------------------------------------------- cenário
def grama(c):
    for y in range(c.h):
        for x in range(c.w):
            n = math.sin(x / 41.0 + math.sin(y / 29.0) * 1.7) * 0.5 + math.sin(y / 23.0 + x / 67.0) * 0.5 + (rnd(x, y, 1) - 0.5) * 0.45
            b = P['g2'] if n < 0.35 else P['g3']
            if n < -0.6:
                b = P['g1']
            r = rnd(x, y, 2)
            if r < 0.05:
                b = P['g1'] if b != P['g1'] else P['g0']
            elif r > 0.975:
                b = P['g4'] if b == P['g3'] else P['g3']
            c.p[x, y] = col(b)


def tufo(c, x, y, s=0):
    for (dx, dy, k) in [(0, 0, 'g0'), (-1, -1, 'g1'), (1, -1, 'g1'), (-2, -2, 'g3'), (0, -2, 'g1'), (2, -3, 'g4'), (-1, -3, 'g4'), (0, -1, 'g1')]:
        c.px(x + dx, y + dy, P[k])


def flor(c, x, y, cor, miolo=None):
    c.px(x, y + 2, P['g0'])
    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
        c.px(x + dx, y + dy, cor)
    c.px(x, y, miolo or P['amarelo'])


def dist_seg(px_, py_, a, b):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    t = max(0, min(1, ((px_ - x1) * dx + (py_ - y1) * dy) / float(dx * dx + dy * dy or 1)))
    return math.hypot(px_ - x1 - t * dx, py_ - y1 - t * dy)


def caminho(c, pts, w):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    for y in range(max(0, min(ys) - w - 3), min(c.h, max(ys) + w + 3)):
        for x in range(max(0, min(xs) - w - 3), min(c.w, max(xs) + w + 3)):
            d = min(dist_seg(x, y, pts[i], pts[i + 1]) for i in range(len(pts) - 1))
            d += math.sin(x * 0.31 + y * 0.17) * 1.2 + (rnd(x, y, 7) - 0.5) * 1.4
            if d < w:
                v = P['t2']
                if d > w - 2.2:
                    v = P['t1']
                r = rnd(x, y, 8)
                if r < 0.06:
                    v = P['t1']
                elif r > 0.95:
                    v = P['t3']
                c.p[x, y] = col(v)
            elif d < w + 1.2 and c.p[x, y][:3] != col(P['t2'])[:3]:
                c.p[x, y] = col(P['g1'])
    for i in range(len(pts) - 1):                  # pedrinhas
        for t in range(0, 12):
            a, b = pts[i], pts[i + 1]
            x = int(a[0] + (b[0] - a[0]) * rnd(i, t, 9) + (rnd(i, t, 10) - 0.5) * w)
            y = int(a[1] + (b[1] - a[1]) * rnd(i, t, 9) + (rnd(i, t, 11) - 0.5) * w)
            if c.get(x, y)[:3] in (col(P['t2'])[:3], col(P['t1'])[:3]):
                c.px(x, y, P['t0']).px(x - 1, y - 1, P['t3'])


def praca(c, cx, cy, rx, ry):
    for y in range(int(cy - ry - 3), int(cy + ry + 3)):
        for x in range(int(cx - rx - 3), int(cx + rx + 3)):
            dd = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + (rnd(x // 3, y // 3, 12) - 0.5) * 0.06
            if dd > 1:
                if dd < 1.05:
                    c.p[x, y] = col(P['g1'])
                continue
            row = y // 7
            off = (row % 2) * 5
            ccol = (x + off) // 10
            lx, ly = (x + off) % 10, y % 7
            if lx == 0 or ly == 0 or (lx in (1, 9) and ly in (1, 6)):
                v = P['p0'] if dd < 0.9 else P['t0']
            else:
                r = rnd(ccol, row, 13)
                v = P['p1'] if r < 0.25 else (P['p3'] if r > 0.85 else P['p2'])
                if dd > 0.86:
                    v = mix(v, P['t1'], 0.35)
                if ly == 1 and lx < 8:
                    v = luz_de(v, 0.3)
                elif ly == 6 or lx == 9:
                    v = sombra_de(v, 0.88)
            c.p[x, y] = col(v)


def camada_sombras(c, polys, elipses):
    s = Image.new('RGBA', c.im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    for p in polys:
        d.polygon(p, fill=(61, 58, 110, 70))
    for (x, y, rx, ry) in elipses:
        d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=(61, 58, 110, 70))
    c.im.alpha_composite(s)


def janela_casa(k, x, y, venez):
    k.rect(x - 5, y - 1, 5, 18, venez).rect(x + 18, y - 1, 5, 18, venez)
    for j in range(y + 1, y + 17, 3):
        k.rect(x - 4, j, 3, 1, sombra_de(venez)).rect(x + 19, j, 3, 1, sombra_de(venez))
    k.rect(x, y, 18, 16, P['m3'])
    for j in range(y + 2, y + 14):
        k.rect(x + 2, j, 14, 1, mix(P['vidro'], P['vidro2'], (j - y) / 14))
    k.rect(x + 8, y + 2, 2, 12, P['m3']).rect(x + 2, y + 7, 14, 2, P['m3'])
    k.px(x + 3, y + 3, P['branco']).px(x + 4, y + 3, P['branco']).px(x + 3, y + 4, P['branco']).px(x + 12, y + 10, P['luz'])
    k.rect(x - 2, y + 16, 22, 5, P['m2']).rect(x - 2, y + 16, 22, 1, P['m4'])            # floreira
    for i in range(7):
        cor = [P['rosa'], P['amarelo'], P['branco'], P['vermelho'], P['lilas']][i % 5]
        k.ell(x + 1 + i * 3, y + 14, 1.8, 1.8, P['f2'] if i % 2 else P['f3'])
        k.px(x + 1 + i * 3, y + 13 - i % 2, cor)


def casa(x0, y0, W, telha, venez, porta, chamine=True):
    """Casa em 3/4: telhado com fileiras de telha e beiral, parede de reboco com madeira, base de pedra."""
    t1, t2, t3, t4 = telha
    H = 112
    k = C(W + 16, H)
    ox = 8
    rh = 54
    # telhado
    for y in range(6, rh):
        t = (y - 6) / (rh - 6)
        xl, xr = int(ox + 6 - 6 * t), int(ox + W - 6 + 6 * t)
        fil = (y - 6) // 6
        for x in range(xl, xr):
            lx = (x + (fil % 2) * 4) % 8
            ly = (y - 6) % 6
            v = t3 if t < 0.35 else t2
            if ly >= 4 and (lx in (0, 7) or ly == 5):
                v = t1
            elif ly == 0 and 1 <= lx <= 4:
                v = t4 if t < 0.5 else t3
            if x > xr - 5:
                v = sombra_de(v, 0.85)
            k.px(x, y, v)
    k.rect(ox + 4, 4, W - 8, 3, t4).rect(ox + 4, 7, W - 8, 1, t3)                     # cumeeira
    if chamine:
        k.rect(ox + W - 34, 0, 14, 20, P['p2']).rect(ox + W - 36, 0, 18, 4, P['p3']).rect(ox + W - 23, 4, 3, 16, P['p1'])
        for j in range(7, 20, 4):
            k.rect(ox + W - 34, j, 11, 1, P['p1'])
    k.rect(ox - 1, rh, W + 2, 3, P['m3']).rect(ox - 1, rh + 2, W + 2, 1, P['m1'])      # beiral
    # parede
    wy = rh + 3
    k.rect(ox + 2, wy, W - 4, H - wy - 8, P['w2'])
    for y in range(wy, H - 8):
        for x in range(ox + 2, ox + W - 2):
            r = rnd(x, y, 21)
            if r < 0.06:
                k.px(x, y, P['w1'])
            elif r > 0.96:
                k.px(x, y, P['w3'])
    k.rect(ox + 2, wy, W - 4, 4, mix(P['w2'], P['sombra'], 0.3))                       # sombra do beiral
    k.rect(ox + 2, wy, 4, H - wy - 8, P['m2']).rect(ox + W - 6, wy, 4, H - wy - 8, P['m1'])
    k.rect(ox + W - 10, wy + 4, 4, H - wy - 12, mix(P['w2'], P['sombra'], 0.12))
    # base de pedra
    for y in range(H - 8, H):
        for x in range(ox + 1, ox + W - 1):
            lx, ly = (x + ((y - H) // 4 % 2) * 3) % 7, (y - H + 8) % 4
            k.px(x, y, P['p0'] if lx == 0 or ly == 0 else (P['p2'] if rnd(x // 7, y // 4, 3) > 0.4 else P['p1']))
    # porta
    px_ = ox + porta
    k.rect(px_ - 1, H - 37, 20, 29, P['m1'])
    k.ell(px_ + 9, H - 35, 10, 5, P['m1'])
    k.rect(px_ + 1, H - 35, 16, 27, P['m3'])
    k.ell(px_ + 9, H - 34, 8, 4, P['m3'])
    for x in range(px_ + 1, px_ + 17, 4):
        k.rect(x, H - 36, 1, 28, P['m2'])
    k.rect(px_ + 5, H - 32, 8, 5, P['vidro']).rect(px_ + 8, H - 32, 2, 5, P['m2'])
    k.ell(px_ + 14, H - 20, 1, 1, P['amarelo'])
    k.rect(px_ - 3, H - 8, 24, 3, P['p3']).rect(px_ - 3, H - 5, 24, 2, P['p1'])
    # janelas
    for jx in [j for j in (14, W - 40) if abs(j - porta) > 24] + ([W // 2 - 9] if abs(W // 2 - 9 - porta) > 26 else []):
        janela_casa(k, ox + jx, wy + 12, venez)
    # lanterna
    k.rect(px_ + 22, H - 34, 4, 6, P['m1']).rect(px_ + 23, H - 33, 2, 4, P['vidro'])
    contorno(k)
    return k, (x0 - ox, y0)


def arvore():
    k = C(120, 140)
    k.rect(54, 88, 12, 40, P['m2']).rect(54, 88, 3, 40, P['m3']).rect(63, 88, 3, 40, P['m1'])
    k.ell(60, 128, 10, 4, P['m2']).ell(49, 127, 5, 2, P['m2']).ell(71, 127, 5, 2, P['m1'])
    for j in range(92, 126, 5):
        k.px(58 + (j % 3), j, P['m1']).px(59 + (j % 3), j + 1, P['m1'])
    blobs = [(60, 40, 30), (34, 56, 22), (86, 56, 22), (48, 76, 20), (74, 78, 20), (60, 64, 26), (40, 34, 16), (82, 32, 16)]
    for (x, y, r) in blobs:
        k.ell(x, y + 2, r, r * 0.9, P['f1'])
    for (x, y, r) in blobs:
        k.ell(x - 3, y - 2, r * 0.8, r * 0.72, P['f2'])
    for (x, y, r) in blobs:
        k.ell(x - 7, y - 6, r * 0.5, r * 0.42, P['f3'])
    for (x, y, r) in blobs[:3] + blobs[6:]:
        k.ell(x - 10, y - 10, r * 0.22, r * 0.18, P['f4'])
    for y in range(140):                           # folhinhas
        for x in range(120):
            v = k.get(x, y)
            if v[3] and y < 100 and v[:3] != col(P['m2'])[:3]:
                r = rnd(x, y, 31)
                if r < 0.07:
                    k.px(x, y, P['f1'] if v[:3] != col(P['f1'])[:3] else P['f0'])
                elif r > 0.95:
                    k.px(x, y, P['f3'])
    for (x, y) in [(40, 60), (78, 44), (66, 80), (30, 46), (88, 66)]:     # frutinhas
        k.ell(x, y, 1.6, 1.6, P['laranja']).px(x - 1, y - 1, P['amarelo'])
    return contorno(k, P['f0'], 0.6)


def chafariz():
    k = C(96, 80)
    cx = 48
    k.ell(cx, 54, 42, 18, P['p2'])                         # aro de fora
    k.rect(6, 54, 84, 10, P['p1'])
    k.ell(cx, 63, 42, 14, P['p1'])
    for x in range(8, 90, 10):
        k.rect(x, 56, 1, 14, P['p0'])
    k.ell(cx, 52, 37, 14, P['h1'])
    k.ell(cx, 51, 34, 12, P['h2'])
    for (x, y) in [(28, 48), (64, 56), (40, 58), (70, 46)]:
        k.rect(x, y, 6, 1, P['h3']).rect(x + 2, y + 1, 3, 1, P['h4'])
    k.ell(cx, 37, 3, 3, P['p2'])
    k.rect(cx - 4, 22, 8, 32, P['p2']).rect(cx - 4, 22, 2, 32, P['p3']).rect(cx + 2, 22, 2, 32, P['p1'])
    k.ell(cx, 22, 16, 6, P['p2']).ell(cx, 24, 16, 5, P['p1']).ell(cx, 21, 13, 4, P['h2'])
    k.ell(cx, 8, 2.5, 6, P['h3']).px(cx, 3, P['h4'])
    for t in range(8):                              # jatos
        k.px(cx - 6 - t, 14 + t * t // 6, P['h3']).px(cx + 6 + t, 14 + t * t // 6, P['h3'])
        k.px(cx - 14 - t, 26 + t * 2, P['h4'] if t % 2 else P['h3']).px(cx + 14 + t, 26 + t * 2, P['h4'] if t % 2 else P['h3'])
    k.ell(cx - 15, 44, 3, 1, P['h4']).ell(cx + 16, 44, 3, 1, P['h4'])
    k.rect(cx - 28, 41, 6, 1, P['p3']).rect(cx + 18, 40, 8, 1, P['p3'])
    return contorno(k)


def banco():
    k = C(36, 20)
    k.rect(2, 2, 32, 3, P['m3']).rect(2, 6, 32, 3, P['m3']).rect(2, 10, 32, 4, P['m2'])
    k.rect(2, 2, 32, 1, P['m4']).rect(2, 10, 32, 1, P['m4'])
    k.rect(4, 14, 3, 5, P['m1']).rect(29, 14, 3, 5, P['m1'])
    return contorno(k)


def poste():
    k = C(12, 46)
    k.rect(5, 10, 2, 34, P['contorno2']).rect(3, 42, 6, 3, P['contorno2'])
    k.rect(1, 2, 10, 9, P['contorno2']).rect(3, 4, 6, 6, P['vidro']).rect(2, 0, 8, 2, P['contorno2'])
    k.px(4, 5, P['branco'])
    return contorno(k)


def caixotes():
    k = C(44, 34)
    def cx(x, y, w, h):
        k.rect(x, y, w, h, P['m3']).rect(x, y, w, 2, P['m4'])
        for j in range(y + 4, y + h, 4):
            k.rect(x, j, w, 1, P['m2'])
        k.line(x, y + 2, x + w - 1, y + h - 1, P['m2'])
    cx(0, 16, 18, 16); cx(14, 22, 16, 11); cx(2, 3, 14, 13)
    k.ell(37, 20, 6, 3, P['m3']).rect(31, 20, 13, 12, P['m2']).ell(37, 32, 6, 2, P['m2'])  # barril
    k.rect(31, 23, 13, 1, P['p1']).rect(31, 29, 13, 1, P['p1']).ell(37, 20, 5, 2, P['m1'])
    k.ell(8, 2, 3, 2, P['vermelho']).ell(12, 2, 3, 2, P['laranja']).ell(6, 1, 2, 1.5, P['amarelo'])   # frutas
    return contorno(k)


def lenha():
    k = C(30, 22)
    for j, row in enumerate([5, 4, 3]):
        for i in range(row):
            x, y = 1 + i * 6 + j * 3, 15 - j * 6
            k.ell(x + 3, y + 3, 3, 3, P['m2']).ell(x + 3, y + 3, 1.8, 1.8, P['m4']).px(x + 3, y + 3, P['m3'])
    return contorno(k)


def moita(flores=True, w=22):
    k = C(w + 2, 18)
    for (x, y, r) in [(6, 10, 6), (12, 8, 7), (w - 5, 10, 6)]:
        k.ell(x, y, r, r * 0.85, P['f1'])
    for (x, y, r) in [(6, 9, 4), (12, 6, 5), (w - 5, 9, 4)]:
        k.ell(x - 1, y - 1, r, r * 0.8, P['f2'])
    k.ell(9, 4, 3, 2, P['f3'])
    if flores:
        for (x, y) in [(5, 8), (12, 4), (17, 9), (9, 12)]:
            k.px(x, y, P['rosa']).px(x + 1, y, P['branco'])
    contorno(k, P['f0'], 0.6)
    return k


def cerca(n):
    k = C(n * 12 + 4, 18)
    k.rect(0, 5, n * 12 + 4, 2, P['m3']).rect(0, 11, n * 12 + 4, 2, P['m2'])
    for i in range(n + 1):
        k.rect(i * 12, 1, 4, 16, P['m3']).rect(i * 12, 1, 1, 16, P['m4']).px(i * 12 + 1, 0, P['m3']).px(i * 12 + 2, 0, P['m3'])
    return contorno(k)


def vaso(cor):
    k = C(12, 16)
    k.ell(6, 5, 5, 4, P['f2']).ell(5, 4, 3, 2, P['f3'])
    k.px(3, 3, cor).px(7, 2, cor).px(9, 5, cor)
    k.rect(2, 8, 8, 7, P['r2']).rect(1, 8, 10, 2, P['r3']).rect(8, 10, 2, 5, P['r1'])
    return contorno(k)


def canteiro(w=84, h=40):
    k = C(w, h + 8)
    k.rect(0, 4, w, h, P['t1'])
    for j in range(8, h, 8):
        k.rect(3, j, w - 6, 3, P['t0']).rect(3, j + 3, w - 6, 1, P['t2'])
        for i in range(6, w - 6, 9):
            cor = [P['f3'], P['f2'], P['rosa'], P['amarelo']][(i // 9 + j // 8) % 4]
            k.ell(i, j - 1, 3, 2.2, P['f2'] if cor in (P['rosa'], P['amarelo']) else cor)
            k.px(i - 1, j - 2, cor if cor in (P['rosa'], P['amarelo']) else P['f4'])
    for i in range(0, w, 6):                       # cerquinha de bambu
        k.rect(i, 0, 2, 8, P['m4']).rect(i, h + 1, 2, 7, P['m4'])
    k.rect(0, 2, w, 1, P['m3']).rect(0, h + 3, w, 1, P['m3'])
    k.rect(0, 0, 2, h + 8, P['m4']).rect(w - 2, 0, 2, h + 8, P['m4'])
    return contorno(k)


def fumaca(c, x, y):
    for i, (dx, dy, r) in enumerate([(0, 0, 3), (3, -7, 4), (-1, -15, 5), (4, -24, 4)]):
        k = C(14, 14)
        k.ell(7, 7, r, r * 0.85, P['branco']).ell(6, 6, r * 0.5, r * 0.4, P['luz'])
        k.map(lambda v, xx, yy, i=i: v[:3] + (200 - i * 40,))
        c.blit(k, x + dx - 7, y + dy - 7)


def varal():
    k = C(60, 34)
    k.rect(1, 2, 2, 31, P['m2']).rect(57, 2, 2, 31, P['m2'])
    k.line(3, 5, 57, 7, P['contorno2'])
    for (x, w, h, cor) in [(8, 10, 12, P['a3']), (22, 12, 9, P['branco']), (38, 9, 13, P['rosa'])]:
        y = 6 + (x * 2) // 57
        k.rect(x, y, w, h, cor).rect(x, y + h - 1, w, 1, sombra_de(cor)).px(x + 1, y - 1, P['m3']).px(x + w - 2, y - 1, P['m3'])
    return contorno(k)


def capim_alto(k, x, y, n=7):
    for i in range(n):
        h = 6 + int(rnd(i, x, 41) * 6)
        xx = x + i * 2
        for t in range(h):
            k.px(xx + (t // 4) * (1 if i % 2 else -1), y - t, P['g1'] if t < h // 2 else P['g3'])
        k.px(xx + (h // 4) * (1 if i % 2 else -1), y - h, P['g4'])


# ---------------------------------------------------------------- interface macia
def caixa_dialogo(c, nome, linhas, ret):
    x0, y0, w, h = 10, 270, 620, 82
    k = C(640, 360)
    d = ImageDraw.Draw(k.im)
    d.rounded_rectangle((x0, y0, x0 + w - 1, y0 + h - 1), 9, fill=col(P['m1']))
    d.rounded_rectangle((x0 + 1, y0 + 1, x0 + w - 2, y0 + h - 2), 8, fill=col(P['m3']))
    d.rounded_rectangle((x0 + 4, y0 + 4, x0 + w - 5, y0 + h - 5), 6, fill=col(P['perg']))
    d.rectangle((x0 + 8, y0 + h - 9, x0 + w - 9, y0 + h - 6), fill=col(P['perg2']))
    for x in range(x0 + 12, x0 + w - 12, 3):
        k.px(x, y0 + 2, P['m4'])
    # moldura de madeira do retrato
    d.rounded_rectangle((18, 276, 89, 346), 6, fill=col(P['m1']))
    d.rounded_rectangle((19, 277, 88, 345), 5, fill=col(P['m3']))
    k.blit(ret, 22, 280)
    k.rect(21, 279, 66, 1, P['m2'])
    # plaquinha do nome
    d.rounded_rectangle((98, 258, 186, 278), 6, fill=col(P['m1']))
    d.rounded_rectangle((99, 259, 185, 277), 5, fill=col(P['placa']))
    k.rect(103, 260, 78, 1, P['m4'])
    c.blit(k)
    escreve(c, 108, 260, nome, P['m0'])
    escreve(c, 107, 259, nome, P['perg'])
    for i, l in enumerate(linhas):
        escreve(c, 104, 284 + i * 18, l, P['texto'])
    for t in range(5):                              # setinha "continua"
        c.rect(608 + t, 333 + t, 9 - 2 * t, 1, P['m2'] if t else P['m1'])


def botao(c, x, y, r, rotulo):
    k = C(2 * r + 4, 2 * r + 6)
    k.ell(r + 2, r + 4, r, r, P['m1'])
    k.ell(r + 2, r + 2, r, r, P['m3'])
    k.ell(r + 2, r + 2, r - 3, r - 3, P['perg'])
    k.ell(r - 1, r - 2, r * 0.35, r * 0.2, P['branco'])
    contorno(k, P['m0'], 0.4)
    c.blit(k, x - r - 2, y - r - 2)
    if rotulo == 'menu':
        for j in (-4, 0, 4):
            c.rect(x - 5, y + j - 1, 10, 2, P['texto'])
    else:
        escreve(c, x - 3, y - 9, rotulo, P['texto'], 18)


def luz_manha(c):
    for y in range(c.h):
        for x in range(c.w):
            t = max(0.0, 0.16 - math.hypot(x - 40, y + 60) / 3800)
            raio = 0.05 if int((x + y * 0.8) / 46) % 3 == 0 and y < 200 else 0
            a = t + raio * max(0, 1 - y / 220)
            if a > 0:
                c.p[x, y] = mix(c.p[x, y], P['luz'], a)


def cena():
    c = C(640, 360)
    grama(c)
    for i in range(520):
        x, y = int(rnd(i, 1, 5) * 640), int(rnd(i, 2, 5) * 360)
        tufo(c, x, y)
    praca(c, 340, 192, 150, 66)
    caminho(c, [(143, 128), (160, 160), (205, 186)], 9)
    caminho(c, [(489, 136), (482, 160), (468, 176)], 9)
    caminho(c, [(330, 250), (322, 300), (330, 360)], 11)
    caminho(c, [(0, 214), (90, 206), (196, 200)], 10)
    for i in range(70):                             # flores soltas
        x, y = int(rnd(i, 3, 6) * 640), int(rnd(i, 4, 6) * 360)
        if c.get(x, y)[:3] in (col(P['g2'])[:3], col(P['g3'])[:3]) and not (180 < x < 500 and 120 < y < 262):
            for j in range(3):
                flor(c, x + int(rnd(i, j, 7) * 10) - 5, y + int(rnd(j, i, 7) * 6) - 3,
                     [P['rosa'], P['amarelo'], P['branco'], P['lilas']][(i + j) % 4])
    # sombras projetadas (luz da manhã vindo do alto à esquerda)
    camada_sombras(c, [[(186, 76), (212, 92), (212, 140), (186, 140)], [(596, 86), (618, 100), (618, 148), (596, 148)]],
                   [(268, 152, 34, 9), (343, 214, 44, 9), (402, 152, 16, 3), (452, 140, 22, 4), (212, 168, 5, 2),
                    (22, 154, 12, 3), (604, 160, 12, 3), (566, 240, 12, 3), (210, 116, 14, 3)])
    # profundidade: desenha do fundo para a frente
    objs = []
    k, (x, y) = casa(36, 22, 150, (P['r1'], P['r2'], P['r3'], P['r4']), P['a2'], 96)
    objs.append((134, k, x, y))
    k, (x, y) = casa(452, 30, 144, (P['a1'], P['a2'], P['a3'], P['a4']), P['r2'], 26)
    objs.append((142, k, x, y))
    objs.append((116, lenha(), 196, 98))
    objs.append((142, caixotes(), 404, 108))
    objs.append((150, arvore(), 208, 14))
    objs.append((154, banco(), 384, 134))
    objs.append((168, poste(), 206, 124))
    objs.append((210, chafariz(), 295, 140))
    objs.append((154, moita(), 10, 138))
    objs.append((160, moita(False, 24), 592, 146))
    objs.append((242, moita(), 556, 226))
    objs.append((130, vaso(P['rosa']), 112, 118))
    objs.append((136, vaso(P['amarelo']), 506, 124))
    objs.append((244, cerca(6), 0, 228))
    objs.append((96, canteiro(), 330, 40))
    objs.append((112, varal(), 380, 0))
    objs.append((40, moita(), 300, 4))
    objs.append((60, moita(False, 26), 440, 2))
    objs.append((210, moita(), 612, 196))
    objs.append((150, vaso(P['lilas']), 160, 128))
    icaro, cust, gal = personagem(ICARO, 'right', 0), personagem(CUSTODIA, 'left', 0), pamonha()
    objs.append((251, icaro, 300, 220))
    objs.append((251, cust, 334, 220))
    objs.append((252, gal, 352, 238))
    for _, k, x, y in sorted(objs, key=lambda o: o[0]):
        c.blit(k, x, y)
    fumaca(c, 158, 18)
    fumaca(c, 569, 26)
    capim = C(640, 360)
    capim_alto(capim, 0, 262, 10)
    capim_alto(capim, 618, 262, 10)
    capim_alto(capim, 520, 252, 8)
    c.blit(capim)
    for (x, y, cor) in [(250, 196, P['branco']), (452, 214, P['amarelo'])]:    # borboletas
        c.px(x, y, cor).px(x + 2, y, cor).px(x + 1, y + 1, P['contorno2'])
    luz_manha(c)
    caixa_dialogo(c, 'Custódia', ['Bom dia, Ícaro! A Pamonha botou um ovo hoje cedinho.',
                                  'Leva pro teu pai, que ele anda magrinho que só.'],
                  retrato_v2(CUSTODIA, 'sorriso', '#ddd0f0'))
    botao(c, 612, 26, 13, 'menu')
    botao(c, 606, 228, 15, 'A')
    botao(c, 570, 244, 12, 'B')
    return c


def folha_personagens():
    W, H = 420, 230
    c = C(W, H, fill=P['perg'])
    d = ImageDraw.Draw(c.im)
    d.rectangle((0, 0, W - 1, H - 1), outline=col(P['m3']), width=2)
    escreve(c, 8, 2, 'ANTES  (16×24)', P['texto'], 14)
    escreve(c, 172, 2, 'DEPOIS  (16×32 · V2)', P['texto'], 14)
    d.line((164, 4, 164, H - 6), fill=col(P['perg3']), width=1)
    velho = Image.open(os.path.join(RAIZ, 'assets', 'sprites', 'icaro.png')).convert('RGBA')
    meta_dirs = [0, 1, 2, 3]
    for i in meta_dirs:                            # 4 primeiras linhas da folha atual: baixo, cima, esq, dir (1º quadro)
        q = velho.crop((0, i * 24, 16, i * 24 + 24)) if velho.size[1] >= 96 else velho.crop((i * 16, 0, i * 16 + 16, 24))
        c.im.alpha_composite(q.resize((32, 48), Image.NEAREST), (8 + i * 38, 38))
    quadros = [personagem(ICARO, dd, 0) for dd in ('down', 'up', 'left', 'right')] + [personagem(ICARO, 'right', 1), personagem(ICARO, 'down', 1)]
    for i, q in enumerate(quadros):
        c.blit(q.scale(2), 170 + i * 41, 22)
    escreve(c, 172, 88, 'baixo  cima  esq.  dir.  passo  passo', P['contorno2'], 14)
    escreve(c, 8, 88, '(2× para comparar)', P['contorno2'], 14)
    for i, n in enumerate(['icaro_neutro', 'custodia_sorriso' if os.path.exists(os.path.join(RAIZ, 'assets', 'portraits', 'custodia_sorriso.png')) else 'custodia_neutro']):
        c.im.alpha_composite(Image.open(os.path.join(RAIZ, 'assets', 'portraits', n + '.png')).convert('RGBA'), (10 + i * 74, 118))
    c.blit(retrato_v2(ICARO, 'neutro', '#f6dfa8'), 196, 118)
    c.blit(retrato_v2(CUSTODIA, 'sorriso', '#ddd0f0'), 290, 118)
    escreve(c, 10, 186, 'Ícaro neutro   Custódia neutro', P['contorno2'], 14)
    escreve(c, 196, 186, 'Ícaro neutro   Custódia sorrindo', P['contorno2'], 14)
    escreve(c, 10, 206, 'Contorno colorido · sombra azulada · luz amarelada · olhos grandes', P['texto'], 14)
    return c


def main():
    c = cena()
    c.save(os.path.join(CAP, 'amostra_v2.png'))
    c.scale(2).save(os.path.join(CAP, 'amostra_v2_2x.png'))
    folha_personagens().scale(3).save(os.path.join(CAP, 'amostra_v2_personagens.png'))
    print('amostra v2 ok')


if __name__ == '__main__':
    main()
