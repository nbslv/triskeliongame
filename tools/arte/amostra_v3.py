"""Direção de arte V3 (referências da autora: cabeção redondo, corpo pequeno, olhos simples e grandes,
contorno escuro, cor chapada com uma sombra, pixel grosso). Só inspiração de estilo; nada copiado.
Amostra do Ícaro para aprovação: docs/arte/capturas/amostra_v3_icaro.png. NÃO troca assets do jogo.

Uso: python3 tools/arte/amostra_v3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont
from px import C, RAIZ, col, mix, mul, rnd

CAP = os.path.join(RAIZ, 'docs', 'arte', 'capturas')
_VT = os.path.join(RAIZ, 'node_modules', '@fontsource', 'vt323', 'files', 'vt323-latin-400-normal.woff')
ESC = '#4a2a3a'                    # contorno escuro único (nunca preto puro)
PAL = dict(o=ESC, Y='#f6cc4e', y='#d99a2e', L='#fff2a6', S='#ffdcb4', s='#f2b088', E='#3a2236', W='#ffffff',
           P='#ff9aa6', M='#c4505c', C='#f8eed4', c='#dccaa4', V='#8e5634', v='#683c26', B='#5c8ad0', b='#3f64a6',
           R='#a8d0f0', N='#6a3c2a', K='#ff8cb4')
F = 20                              # quadro 20×30: cabeça 18 de altura (~60%), corpo 10


def art(k, x, y, linhas, flip=False):
    for j, l in enumerate(linhas):
        assert len(l) == F, (l, len(l))
        for i, ch in enumerate(l):
            if ch != '.':
                k.px((F - 1 - i) if flip else i, y + j, PAL[ch])


def contorno(c, k=0.85):
    src = c.im.copy().load()
    for y in range(c.h):
        for x in range(c.w):
            if src[x, y][3] == 0:
                for i, j in ((x, y + 1), (x - 1, y), (x + 1, y), (x, y - 1)):
                    if 0 <= i < c.w and 0 <= j < c.h and src[i, j][3] > 200:
                        c.p[x, y] = mix(mul(src[i, j], 0.4), ESC, k)
                        break
    return c


CORPO = {
    'down': ["......oVCCCCVo......", ".....oVVCKKCVVo.....", "....oCVVCCCCVvCo....", "....oCVVCCCCVvCo....",
             "....oSoVVVVVVoSo....", "......oBBBBBBo......"],
    'up': ["......oVVVVVVo......", ".....oVVVVVVVVo.....", "....oCVVVVVVVvCo....", "....oCVVVVVVVvCo....",
           "....oSoVVVVVVoSo....", "......oBBBBBBo......"],
    'right': [".......oVVCCo.......", "......oVVVCCCo......", "......oVVcCCCo......", "......oVVcCCCo......",
              "......oVVSCCCo......", "......oBBBBBBo......"],
}
PERNAS = {
    ('front', 0): ["......oBBRbbbo......", "......oBBobbbo......", ".....oNNNooNNNo.....", "......ooo..ooo......"],
    ('front', 1): ["......oBBRbbbo......", "......oBBobNNNo.....", ".....oNNNo.ooo......", "......ooo..........."],
    ('front', 3): ["......oBBRbbbo......", ".....oNNNoBbbo......", "......ooo.oNNNo.....", "...........ooo......"],
    ('right', 0): [".......oBBbbo.......", ".......oBBbbo.......", ".......oNNNNNo......", "........ooooo......."],
    ('right', 1): ["......oBBobbbo......", ".....oBBo.obbo......", "....oNNNo..oNNNo....", ".....ooo....ooo....."],
}
PERNAS[('right', 3)] = PERNAS[('right', 1)]


def cabeca(d, oy):
    """Cabeça 20×18 desenhada virada para baixo/direita/cima."""
    h = C(F, 30)
    cy = 10.5 + oy
    lock = [0, 1, 2, 1]
    def dentro(x, y, rx=9.6, ry=8.6, dx=0, dy=0):
        return ((x + 0.5 - 10 - dx) / rx) ** 2 + ((y + 0.5 - cy - dy) / ry) ** 2 <= 1
    for y in range(30):
        for x in range(F):
            if dentro(x, y):
                h.px(x, y, PAL['S'] if dentro(x, y, 9.6, 8.6, -1.2, -1.2) else PAL['s'])
    for y in range(30):
        for x in range(F):
            if not dentro(x, y, 10, 9, 0, -0.6):
                continue
            yy = y - oy
            if d == 'up':
                ok = yy <= 17 - lock[x % 4] // 2
            elif d == 'right':
                ok = yy <= 6 + lock[x % 4] or (x <= 8 and yy <= 15 - (x % 3 == 1)) or (x <= 10 and yy <= 9)
            else:
                ok = yy <= 6 + lock[x % 4] + (1 if 7 <= x <= 12 else 0) or ((x <= 1 or x >= 18) and yy <= 13)
            if ok:
                sombra = not dentro(x, y, 10, 9, -1.6, -2.2)
                h.px(x, y, PAL['y'] if sombra else PAL['Y'])
    for (bx, alt, inc) in [(4, 3, -1), (8, 3, 0), (12, 3, 1)]:        # três mechas espetadas no topo
        for t in range(alt):
            h.rect(bx + inc * t - (alt - t) // 2 + 1, 2 - t + oy, max(1, alt - t), 1, PAL['Y'])
    if d != 'up':
        h.px(0, 8 + oy, PAL['Y']).px(19, 8 + oy, PAL['y']).px(19, 9 + oy, PAL['y'])  # pontinhas dos lados
    for (x, y) in ([(7, 5), (8, 6), (12, 4), (13, 5), (15, 6), (3, 7)] if d != 'up' else [(5, 8), (6, 9), (10, 6), (11, 7), (14, 10), (15, 11), (8, 13)]):
        h.px(x, y + oy, PAL['y'])                                      # fios de cabelo
    for (x, y) in [(5, 4), (6, 3), (7, 3), (8, 3), (4, 5)]:
        h.px(x, y + oy, PAL['L'])
    if d == 'right':
        h.px(8, 11 + oy, PAL['S']).px(8, 12 + oy, PAL['s']).px(9, 12 + oy, PAL['S'])   # orelha
    contorno(h)
    if d in ('down', 'right'):
        ey = 10 + oy
        for ex in ([5, 13] if d == 'down' else [14]):
            h.rect(ex, ey, 2, 3, PAL['E']).px(ex, ey, PAL['W'])
        for bx in ([3, 15] if d == 'down' else [16]):
            h.rect(bx, ey + 3, 2, 1, PAL['P'])
        if d == 'down':
            h.px(9, ey + 4, PAL['M']).px(10, ey + 4, PAL['M'])
        else:
            h.px(18, ey + 4, PAL['M'])
    return h


def icaro(d='down', q=0):
    c = C(F, 30)
    oy = -1 if q in (1, 3) else 0
    dd = 'right' if d in ('left', 'right') else d
    flip = d == 'left'
    corpo = C(F, 30)
    art(corpo, 0, 18 + oy, CORPO[dd], flip)
    if oy:
        art(corpo, 0, 23, [CORPO[dd][-1]], flip)
    pernas = PERNAS[('right' if dd == 'right' else 'front', q if q in (1, 3) else 0)]
    if dd == 'up':
        pernas = [l.replace('R', 'B') for l in pernas]
    art(corpo, 0, 24, pernas, flip)
    c.blit(corpo)
    h = cabeca(dd, oy)
    c.blit(h.flip() if flip else h)
    c.sombra_chao(10, 28.5, 7, 1.5, '#3a3a6a55')
    return c


def retrato_icaro():
    """32×32 desenhado em pixel grosso e ampliado 2× para 64×64 (contorno de 2px, como nas referências)."""
    c = C(32, 32)
    for y in range(32):
        for x in range(32):
            c.p[x, y] = col(mix('#fff4c4', '#f6dc94', min(1, ((x - 15) ** 2 + (y - 12) ** 2) ** 0.5 / 20)))
    k = C(32, 32)
    k.ell(16, 34, 13, 7, PAL['C']).ell(5, 34, 6, 7, PAL['V']).ell(27, 34, 6, 7, PAL['v'])
    k.rect(13, 25, 6, 4, PAL['s'])
    k.px(15, 30, PAL['K']).px(16, 30, PAL['K']).px(14, 29, mul(PAL['K'], 0.8)).px(17, 29, mul(PAL['K'], 0.8))
    c.blit(contorno(k))
    k = C(32, 32)
    lock = [0, 1, 2, 3, 2, 1]
    def dentro(x, y, rx, ry, cx=16, cy=15):
        return ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1
    for y in range(32):
        for x in range(32):
            if dentro(x, y, 12.5, 11.5):
                k.px(x, y, PAL['S'] if dentro(x, y, 12.5, 11.5, 14.8, 13.6) else PAL['s'])
    k.ell(3.5, 17, 2, 2.5, PAL['S']).ell(28.5, 17, 2, 2.5, PAL['s'])
    for y in range(32):
        for x in range(32):
            if dentro(x, y, 13.5, 12.5, 16, 14) and (y <= 9 + lock[x % 6] + (1 if 12 <= x <= 19 else 0) or
                                                     ((x <= 4 or x >= 27) and y <= 16)):
                k.px(x, y, PAL['Y'] if dentro(x, y, 13.5, 12.5, 14.2, 12) else PAL['y'])
    for (bx, alt, inc) in [(8, 4, -1), (14, 5, 0), (20, 4, 1)]:
        for t in range(alt):
            k.rect(bx + inc * t - (alt - t) // 2 + 1, 3 - t, max(1, alt - t), 1, PAL['Y'])
    k.rect(3, 15, 2, 5, PAL['Y']).rect(27, 15, 2, 5, PAL['y'])         # mechas do lado do rosto
    for (x, y) in [(11, 7), (12, 8), (17, 6), (18, 7), (22, 8), (6, 10), (25, 10)]:
        k.px(x, y, PAL['y'])
    for (x, y) in [(8, 5), (9, 4), (10, 4), (11, 4), (7, 6)]:
        k.px(x, y, PAL['L'])
    c.blit(contorno(k))
    for ex in (8, 20):                              # olhos grandes e simples
        c.rect(ex, 14, 4, 5, PAL['E']).px(ex, 14, PAL['S']).px(ex + 3, 14, PAL['S']).px(ex, 18, PAL['S']).px(ex + 3, 18, PAL['S'])
        c.rect(ex + 1, 15, 2, 2, PAL['W']) if False else c.rect(ex, 15, 2, 2, PAL['W'])
        c.rect(ex, 12, 4, 1, PAL['y'])
    c.rect(6, 20, 3, 1, PAL['P']).rect(23, 20, 3, 1, PAL['P'])
    c.px(16, 19, PAL['s'])
    c.px(14, 21, PAL['M']).px(17, 21, PAL['M']).px(15, 22, PAL['M']).px(16, 22, PAL['M'])
    g = c.scale(2)
    for y in range(64):                             # cantos arredondados
        for x in range(64):
            cx = 5 if x < 5 else (58 if x > 58 else x)
            cy = 5 if y < 5 else (58 if y > 58 else y)
            if (x - cx) ** 2 + (y - cy) ** 2 > 25:
                g.p[x, y] = (0, 0, 0, 0)
    return g


def folha():
    W, H = 370, 210
    c = C(W, H)
    for y in range(H):
        for x in range(W):
            r = rnd(x // 2, y // 2, 3)
            c.p[x, y] = col('#7cc05a' if r > 0.12 else ('#6aac4c' if r < 0.08 else '#94d070'))
    d = ImageDraw.Draw(c.im)
    d.fontmode = '1'
    fnt = ImageFont.truetype(_VT, 16)
    d.rounded_rectangle((4, 4, 160, 206), 6, fill=col('#fbf0d8'))
    d.rounded_rectangle((166, 4, 366, 206), 6, fill=col('#fbf0d8'))
    d.text((10, 6), 'ANTES', font=fnt, fill=col('#5a3a2a'))
    d.text((172, 6), 'NOVO (V3)', font=fnt, fill=col('#5a3a2a'))
    velho = Image.open(os.path.join(RAIZ, 'assets', 'sprites', 'icaro.png')).convert('RGBA')
    for i in range(4):
        c.im.alpha_composite(velho.crop((0, i * 24, 16, i * 24 + 24)).resize((32, 48), Image.NEAREST), (10 + i * 37, 28))
    quadros = [icaro('down'), icaro('up'), icaro('left'), icaro('right'), icaro('down', 1), icaro('right', 1)]
    for i, q in enumerate(quadros[:4]):
        c.blit(q.scale(2), 170 + i * 48, 22)
    for i, q in enumerate(quadros):
        c.blit(q, 178 + i * 30, 86)
    for i in range(4):
        c.im.alpha_composite(velho.crop((0, i * 24, 16, i * 24 + 24)), (14 + i * 24, 92))
    d.text((10, 118), 'retrato', font=fnt, fill=col('#5a3a2a'))
    d.text((172, 118), 'retrato', font=fnt, fill=col('#5a3a2a'))
    c.im.alpha_composite(Image.open(os.path.join(RAIZ, 'assets', 'portraits', 'icaro_neutro.png')).convert('RGBA'), (50, 134))
    c.blit(retrato_icaro(), 234, 134)
    return c


def main():
    f = folha()
    f.scale(3).save(os.path.join(CAP, 'amostra_v3_icaro.png'))
    print('amostra v3 ok')


if __name__ == '__main__':
    main()
