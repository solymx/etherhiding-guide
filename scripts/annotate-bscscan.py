#!/usr/bin/env python3
"""把 BscScan 截圖裁切、遮蓋廣告／不該點的按鈕／Minted 文字，並標上 ①②③ 編號。
輸入：/workspace/etherhiding-guide-shots/bscscan/*.png（原圖含賭博廣告，不放進 repo）
輸出：public/images/bscscan/*.webp
座標以「Read 看到的縮圖座標」(disp) 表示：1920 寬的圖縮放 1.875 倍，01 為 1280 原尺寸。
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC = Path('/workspace/etherhiding-guide-shots/bscscan')
OUT = Path(__file__).resolve().parent.parent / 'public/images/bscscan'
OUT.mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
RED = (225, 29, 72)
AD = 'AD'      # 廣告遮蓋
NOCLICK = 'NC'  # 不要點
TEXT = 'TX'    # Minted 文字遮蓋

def font(sz): return ImageFont.truetype(FONT, int(sz), index=3)

def render(name, src, s, crop, masks, marks, out_w=1400, upscale=1.0):
    im = Image.open(SRC / src).convert('RGB')
    d = ImageDraw.Draw(im)
    # 1) 遮蓋
    for kind, (x0, y0, x1, y1) in masks:
        box = [x0 * s, y0 * s, x1 * s, y1 * s]
        if kind == AD: fill, label, fg = (205, 205, 205), '廣告已遮蓋（賭博網站廣告）', (70, 70, 70)
        elif kind == 'WH': fill, label, fg = (255, 255, 255), '', (0, 0, 0)
        elif kind == NOCLICK: fill, label, fg = (255, 226, 160), '不要點', (120, 53, 15)
        else: fill, label, fg = (205, 205, 205), '（內容已省略，不要解碼）', (70, 70, 70)
        d.rectangle(box, fill=fill, outline=None if kind == 'WH' else (120, 120, 120), width=max(1, int(s)))
        h = box[3] - box[1]; w = box[2] - box[0]
        fs = min(h * 0.62, w / max(len(label), 1) * 1.05, 34 * s)
        f = font(max(fs, 9))
        tb = d.textbbox((0, 0), label, font=f)
        d.text((box[0] + (w - (tb[2] - tb[0])) / 2 - tb[0], box[1] + (h - (tb[3] - tb[1])) / 2 - tb[1]), label, font=f, fill=fg)
    # 2) 方框與編號
    cx0, cy0, cx1, cy1 = [v * s for v in crop]
    out_scale = (out_w / (cx1 - cx0)) if (cx1 - cx0) > out_w else upscale
    r = 13 / out_scale  # 圓圈在輸出圖上的半徑 ≈13px
    nf = font(r * 1.35)
    for m in marks:
        n, (x0, y0, x1, y1) = m[0], m[1]
        pos = m[2] if len(m) > 2 else 'l'
        b = [x0 * s, y0 * s, x1 * s, y1 * s]
        d.rectangle(b, outline=RED, width=max(2, int(2 / out_scale)))
        if pos == 'l':   c = (b[0] - r - 3 / out_scale, (b[1] + b[3]) / 2)
        elif pos == 'r': c = (b[2] + r + 3 / out_scale, (b[1] + b[3]) / 2)
        elif pos == 't': c = ((b[0] + b[2]) / 2, b[1] - r - 2 / out_scale)
        elif pos == 'b': c = ((b[0] + b[2]) / 2, b[3] + r + 2 / out_scale)
        elif pos == 'tl': c = (b[0], b[1] - r * 0.2)
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=RED, outline='white', width=max(1, int(1.5 / out_scale)))
        t = str(n); tb = d.textbbox((0, 0), t, font=nf)
        d.text((c[0] - (tb[2] - tb[0]) / 2 - tb[0], c[1] - (tb[3] - tb[1]) / 2 - tb[1]), t, font=nf, fill='white')
    im = im.crop((int(cx0), int(cy0), int(cx1), int(cy1)))
    im = im.resize((int(im.width * out_scale), int(im.height * out_scale)), Image.LANCZOS)
    p = OUT / f'{name}.webp'
    im.save(p, 'WEBP', quality=80, method=6)
    print(name, im.size, p.stat().st_size // 1024, 'KB')

S = 1920 / 1024
BTN = (NOCLICK, (948, 143, 1090, 166))  # 01 的 Buy/Play/Gaming
CFG = {}

def job(name, *a, **k): CFG[name] = (name, *a); CFG[name + '_k'] = k

# ---- 01 頁面頂部與三張卡片（1280 原尺寸）----
job('bsc-01a-top', '01-overview.png', 1.0, (170, 58, 1100, 410),
    [(AD, (180, 187, 645, 205)), (NOCLICK, (948, 143, 1090, 166)), (AD, (803, 322, 1017, 389))],
    [(1, (635, 64, 997, 88), 'l'), (2, (180, 68, 372, 84), 'r'), (3, (180, 144, 497, 164), 'r'),
     (4, (181, 220, 236, 237), 'r'), (5, (183, 246, 1088, 404), 't')], out_w=1100)
job('bsc-01b-cards', '01-overview.png', 1.0, (170, 240, 1100, 410),
    [(AD, (803, 322, 1017, 389))],
    [(1, (190, 278, 300, 306), 'r'), (2, (190, 320, 250, 345), 'r'), (3, (497, 296, 548, 310), 'r'),
     (4, (497, 322, 750, 350), 'b'), (5, (497, 376, 650, 396), 'r'), (6, (803, 274, 918, 290), 'b')],
    out_w=1100, upscale=1.15)
job('bsc-01c-tabs', '01-overview.png', 1.0, (170, 418, 1100, 490),
    [], [(1, (182, 426, 245, 446), 'b'), (2, (249, 426, 358, 446), 'b'), (3, (362, 426, 444, 446), 'b'),
         (4, (448, 426, 497, 446), 'b'), (5, (503, 426, 539, 446), 'b'), (6, (550, 426, 579, 446), 'b'),
         (7, (591, 426, 645, 446), 'b')], out_w=1100, upscale=1.15)
job('bsc-01d-txlist', '01-overview.png', 1.0, (170, 463, 1100, 772),
    [('WH', (170, 463, 1100, 491))], [(1, (193, 527, 211, 547), 'l'), (2, (221, 497, 320, 517), 't'), (3, (358, 497, 412, 517), 't'),
         (4, (420, 497, 466, 517), 't'), (5, (493, 497, 512, 517), 't'), (6, (586, 497, 628, 517), 't'),
         (7, (726, 527, 746, 547), 't'), (8, (753, 497, 790, 517), 't'),
         (9, (962, 497, 994, 517), 't'), (10, (1015, 497, 1048, 517), 't')], out_w=1100, upscale=1.15)
# ---- 02 Contract 分頁 ----
job('bsc-02-contract-code', '02-contract-code.png', S, (145, 72, 872, 600),
    [], [(1, (157, 107, 296, 123), 't'), (2, (160, 141, 285, 156), 'r'), (3, (160, 171, 235, 194), 'b'),
         (4, (255, 171, 352, 194), 'b'), (5, (392, 171, 482, 194), 'b'), (6, (604, 171, 642, 194), 'b'),
         (7, (156, 257, 288, 536), 'b'), (8, (291, 267, 856, 546), 'tl'), (9, (156, 565, 293, 596), 'r')])
job('bsc-02b-abi-bytecode', '02b-contract-abi.png', S, (145, 72, 872, 600),
    [], [(1, (156, 106, 236, 120), 't'), (2, (156, 255, 248, 268), 't'), (3, (690, 255, 782, 269), 't'),
         (4, (156, 400, 232, 413), 't'), (5, (156, 549, 270, 562), 't')])
job('bsc-03-read-contract', '03-read-contract.png', S, (145, 72, 872, 410),
    [], [(1, (157, 108, 296, 123), 't'), (2, (156, 135, 217, 148), 'r'), (3, (636, 134, 704, 149), 'b'),
         (4, (711, 134, 758, 149), 'b'), (5, (156, 158, 860, 355), 'tl'), (6, (156, 368, 860, 384), 'l'),
         (7, (155, 392, 630, 404), 'r'), (8, (840, 160, 858, 174), 'b')])
job('bsc-04-events', '04-events.png', S, (145, 100, 872, 420),
    [(TEXT, (527, 263, 856, 420))],
    [(1, (156, 112, 860, 128), 'tl'), (2, (160, 138, 262, 151), 'r'), (3, (164, 171, 224, 183), 't'),
     (4, (232, 171, 270, 183), 't'), (5, (285, 171, 303, 183), 't'), (6, (341, 171, 366, 183), 't'),
     (7, (452, 171, 480, 183), 't'), (8, (341, 195, 444, 209), 'l'), (9, (344, 221, 446, 233), 'b'),
     (10, (452, 193, 672, 205), 't'), (11, (458, 248, 552, 259), 'l'), (12, (458, 263, 530, 274), 'l')])
job('bsc-05-token-transfers', '05-token-transfers.png', S, (140, 326, 872, 590),
    [], [(1, (198, 341, 286, 356), 't'), (2, (146, 364, 868, 382), 'tl'), (3, (440, 481, 576, 512), 'r')])
# ---- 06 交易明細 ----
ADS06 = [(NOCLICK, (760, 111, 872, 132)), (AD, (145, 143, 465, 157)), (AD, (334, 347, 724, 397))]
job('bsc-06-tx-detail', '06-tx-detail.png', S, (140, 108, 872, 612), ADS06,
    [(1, (146, 171, 250, 186), 'r'), (2, (155, 198, 410, 223), 'tl'), (3, (335, 246, 640, 259), 'l'),
     (4, (335, 267, 376, 281), 'l'), (5, (335, 289, 462, 302), 'l'), (6, (335, 312, 522, 326), 'l'),
     (7, (335, 410, 520, 423), 'l'), (8, (335, 431, 555, 445), 'l'), (9, (335, 487, 770, 501), 'l'),
     (10, (335, 518, 396, 532), 'l'), (11, (335, 540, 436, 553), 'l'), (12, (335, 559, 440, 573), 'l')])
job('bsc-06b-tx-more', '06b-tx-detail-more.png', S, (140, 72, 872, 500),
    [(TEXT, (338, 377, 856, 396))],
    [(1, (335, 199, 388, 212), 'l'), (2, (335, 219, 452, 232), 'l'), (3, (335, 239, 466, 253), 'l'),
     (4, (335, 273, 434, 287), 'l'), (5, (335, 297, 858, 396), 'tl'), (6, (336, 400, 392, 413), 'b'),
     (7, (402, 400, 480, 413), 'b'), (8, (612, 400, 742, 413), 'b')])
# ---- 07 Creator ----
job('bsc-07-creator', '07-creator.png', S, (140, 108, 872, 612),
    [(NOCLICK, (760, 111, 872, 132)), (AD, (145, 150, 425, 163)), (AD, (642, 244, 813, 299))],
    [(1, (146, 115, 396, 131), 'b'), (2, (153, 220, 345, 233), 'r'), (3, (153, 287, 346, 303), 'r'),
     (4, (398, 252, 572, 265), 'b'), (5, (398, 285, 490, 298), 'b'), (6, (154, 363, 310, 377), 'tl'),
     (7, (294, 412, 346, 427), 't'), (8, (606, 413, 633, 427), 't'), (9, (638, 413, 716, 427), 't'),
     (10, (760, 413, 788, 427), 't')])

if __name__ == '__main__':
    only = sys.argv[1:]
    for k, v in CFG.items():
        if k.endswith('_k'): continue
        if only and k not in only: continue
        render(*v, **CFG[k + '_k'])
