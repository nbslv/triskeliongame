# Guia de estilo V2 (Fase 1, aguardando aprovação da autora)

Direção: cenário com pixel art detalhada e quente; personagens redondos e fofos; interface macia, de madeira
clara e pergaminho. É **inspiração de estilo**: nenhum sprite, tile, personagem ou elemento de interface de
outro jogo é copiado. Tudo continua gerado por código em `tools/arte/`.

Amostras: `docs/arte/capturas/amostra_v2.png` (640×360), `amostra_v2_2x.png` e `amostra_v2_personagens.png`
(antes/depois). Gerador: `python3 tools/arte/amostra_v2.py`. **Nenhum asset do jogo foi trocado ainda.**

## 1. Tamanhos

| Item | V1 (atual) | V2 |
|---|---|---|
| Tela | 640×360 | 640×360 (igual) |
| Tile | 16×16 | 16×16 (igual) |
| Personagem (quadro) | 16×24 | **16×32** (âncora nos pés: centro x=8, y=29; sombra em y 30-31) |
| Retrato | 64×64 | 64×64 (redesenhado) |
| Zoom de objeto | 96×96 | 96×96 |
| Caixa de diálogo | caixa preta de borda dourada | 620×82 em (10, 270), madeira + pergaminho |

## 2. Proporções do personagem (16×32)

- Cabeça redonda de 15 px de altura e 14-16 de largura (~47% do quadro), linhas 1-15.
- Tronco largo e curto (10 px, linhas 15-22), braços de 1 px colados ao corpo, mãos de 1 px de pele.
- Pernas de 4 px (linhas 23-27), sapatos 4×2 (linhas 28-29). Vestido é um trapézio que alarga para baixo.
- Rosto: olhos 2×3 com brilho branco no canto de cima e a cor da íris embaixo; bochecha rosada de 1 px; boca de 2 px.
  Gente idosa: olhos em risquinho (arco).
- Caminhada: 4 quadros (parado, passo A, parado, passo B). Nos passos o corpo sobe 1 px (bounce), um pé
  levanta 1 px e os braços balançam ao contrário das pernas.
- Direções: baixo, cima, direita; esquerda é o espelho da direita.

## 3. Contorno, sombra e luz

- **Nunca preto puro.** Contorno colorido: cada pixel de borda é a cor vizinha a 50%, misturada com `contorno`
  (#4a3040). Folhagem usa `f0` como base do contorno.
- Luz da manhã vem do alto à esquerda. Sombra = cor ×0,78 puxada 22% para `sombra` (#3d3a6e, azul-arroxeado);
  luz = cor puxada 35% para `luz` (#fff4c8, amarelo). Cada material tem 3 tons, no máximo 5.
- Volume das formas redondas (cabeça, cabelo, copa): elipse deslocada para o alto à esquerda; o que fica fora dela é sombra.
- Sombra no chão: elipse/polígono `sombra` a ~27% de opacidade, projetada para baixo e à direita. Árvores e
  personagens têm sombra oval.
- Tarde e noite: derivar por rampa (tarde: luz puxada para laranja `#f09a50`, sombras mais longas; noite: tudo
  multiplicado por azul `#3d3a6e` a 55%, janelas e lampiões ficam emissivos `vidro`/`vidro2`).

## 4. Paleta (59 cores)

| Grupo | Cores |
|---|---|
| Neutros, luz e sombra | `contorno` #4a3040 `contorno2` #6b4a5a `sombra` #3d3a6e `luz` #fff4c8 `branco` #f8f4ec `texto` #5a3a2a |
| Grama | `g0` #2f5a52 `g1` #4a8048 `g2` #6fa24c `g3` #94c058 `g4` #c4dc78 |
| Folhagem | `f0` #2a4a4a `f1` #3a6a4a `f2` #559048 `f3` #80b450 `f4` #b4d470 |
| Terra | `t0` #8c6a50 `t1` #b88e64 `t2` #d4ae7c `t3` #ecd2a0 |
| Pedra | `p0` #615d7a `p1` #85839c `p2` #a8a6b8 `p3` #d0ccd8 |
| Madeira | `m0` #5a3634 `m1` #7a4a3a `m2` #9c6444 `m3` #c08858 `m4` #e0b07c |
| Telhado terracota | `r1` #94403e `r2` #bc5a46 `r3` #da7c58 `r4` #f0a474 |
| Telhado azul | `a1` #3c5878 `a2` #4c7898 `a3` #6c9ab8 `a4` #a0c4d8 |
| Reboco | `w1` #cdb49c `w2` #ead8bc `w3` #f8eed8 |
| Água | `h1` #3a80b0 `h2` #58a6d0 `h3` #8ccfe4 `h4` #e0f6f8 |
| Flores e acentos | `rosa` #f08aa0 `amarelo` #f8d860 `lilas` #b89ae0 `vermelho` #e05a5a `laranja` #f09a50 `vidro` #ffe6a0 `vidro2` #f4c070 |
| Interface | `perg` #fbf0d8 `perg2` #f0deb8 `perg3` #dcc49a `placa` #c8905c |

Roupas e cabelos de personagem podem usar tons próprios, mas sombra e luz sempre seguem a regra do item 3.

## 5. Cenário

- Grama em 2-3 tons com manchas grandes e suaves, ruído miúdo, tufos em "v" e flores de 5 px em grupos de 3.
  Capim alto nas bordas da tela e junto às cercas.
- Caminhos de terra com borda orgânica (borda ondulada, faixa `t1` na margem, risco `g1` na grama) e pedrinhas.
  No jogo: autotile de 47 peças ou máscara 4-bit gerada pelo mesmo algoritmo.
- Praça de paralelepípedos: pedras 10×7 em fiadas desencontradas, cantos arredondados, borda que se mistura com a terra.
- Casas em 3/4: telhado em fileiras de telha com cumeeira clara e beiral de madeira; faixa de sombra do beiral na
  parede; reboco com textura; madeira nos cantos; base de pedra; porta em arco com degrau; janelas com luz quente,
  venezianas e floreira; chaminé com fumaça; sombra projetada à direita.
- Árvores grandes: copa em camadas (escura, média, clara, brilho) feita de vários círculos, folhinhas salpicadas,
  frutinhas, sombra no chão.
- Densidade: toda construção ganha 3-5 enfeites por perto (vasos, caixotes, barril, lenha, varal, canteiro, moita, lampião).

## 6. Interface

- Caixa de diálogo: retângulo arredondado (raio 9) com borda `m1` de 1 px, moldura de madeira `m3` de 3 px e miolo
  de pergaminho `perg`, com uma faixa `perg2` embaixo. Texto em VT323 16 px, cor `texto` (#5a3a2a), 2-3 linhas
  a partir de (104, 284), entrelinha de 18.
- Retrato à esquerda, numa moldura de madeira arredondada de 72×71 em (18, 276).
- Plaquinha do nome em madeira `placa`, 88×20 em (98, 258), saindo da borda de cima; nome em `perg` com sombra `m0`.
- Setinha de continuar: triângulo `m2` no canto de baixo à direita.
- Botões da tela (A, B, menu): círculos de madeira com miolo de pergaminho, brilho no alto à esquerda e letra em `texto`.

## 7. Retratos 64×64

Fundo com degradê suave e brilho atrás da cabeça; rosto grande e redondo (raio de ~20 px); olhos grandes (8×11)
com íris colorida, dois brilhos e cílio de cima; bochechas rosadas translúcidas; cabelo em mechas com brilho em
arco; contorno colorido em cada camada; cantos arredondados (raio 5).

## 8. Fase 2 (depois da aprovação)

Refazer sprites (16×32), tilesets, retratos, zooms e interface com estas regras; o motor precisa ajustar o tamanho
do quadro e a âncora dos personagens (16×24 → 16×32).
