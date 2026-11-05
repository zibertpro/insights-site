"""
Карусель 005 · 10 слайдов · Instagram 1080x1350
AI Native Conf 2026 → онлайн-митап 5 ноября
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1350
OUT = os.path.dirname(os.path.abspath(__file__))

RED       = (192, 57, 43)
GOLD      = (244, 196, 48)
DARK      = (42, 42, 42)
WHITE     = (255, 255, 255)
GREY      = (170, 170, 170)
MID_GREY  = (120, 120, 120)
DARK_GREY = (74, 74, 74)
LBG       = (249, 249, 249)

FS_B  = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FS    = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FS_I  = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
F_S   = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SB  = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SC  = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"

PHOTO = os.path.join(OUT, 'vr_cover.jpg')
TOTAL = 10

TBANK_YLW = (255, 221, 45)

def font(p, s): return ImageFont.truetype(p, s)
def text(d, xy, s, f, fill, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)
def rect(d, xy, wh, fill):
    x,y = xy; w,h = wh
    d.rectangle([x,y,x+w,y+h], fill=fill)
def multiline(d, xy, lines, f, fill, line_spacing=1.15):
    x,y = xy
    lh = int(f.size * line_spacing)
    for ln in lines:
        d.text((x,y), ln, font=f, fill=fill); y += lh
    return y

def header_slide(d, n, label):
    rect(d, (60, 80), (6, 60), RED)
    text(d, (90, 85), label, font(F_SB, 26), RED)
    text(d, (W-60, 95), f"{n:02d} / {TOTAL:02d}", font(F_S, 28), MID_GREY, anchor="ra")

def footer_slide(d, swipe='ЛИСТАЙ  →'):
    text(d, (W-60, H-50), swipe, font(F_SB, 26), RED, anchor="ra")
    text(d, (60, H-50), 'ИНСАЙТЫ', font(F_SB, 28), MID_GREY)

def lbg_slide():
    img = Image.new("RGB", (W, H), LBG)
    return img, ImageDraw.Draw(img)

# ─── Логотипы банков ───
def _paste_square_logo(img, path, x, y, size, bg=None, radius_frac=0.14):
    from PIL import Image as PI
    logo = PI.open(path).convert('RGBA')
    lw, lh = logo.size
    if bg is not None:
        base = PI.new('RGBA', (size, size), bg + (255,))
        mask = PI.new('L', (size, size), 0)
        md = ImageDraw.Draw(mask)
        md.rounded_rectangle([(0,0),(size, size)], radius=int(size*radius_frac), fill=255)
        inner = int(size*0.78)
        logo_r = logo.resize((inner, int(inner*lh/lw)) if lw>=lh else (int(inner*lw/lh), inner), PI.LANCZOS)
        ox = (size - logo_r.size[0])//2
        oy = (size - logo_r.size[1])//2
        base.paste(logo_r, (ox, oy), logo_r)
        base.putalpha(mask)
        img.paste(base, (x, y), base)
    else:
        s = min(lw, lh)
        cx, cy = lw//2, lh//2
        logo_sq = logo.crop((cx-s//2, cy-s//2, cx+s//2, cy+s//2))
        logo_r = logo_sq.resize((size, size), PI.LANCZOS)
        mask = PI.new('L', (size, size), 0)
        md = ImageDraw.Draw(mask)
        md.rounded_rectangle([(0,0),(size, size)], radius=int(size*radius_frac), fill=255)
        img.paste(logo_r, (x, y), mask)

def draw_sber(img, x, y, size):
    _paste_square_logo(img, os.path.join(OUT, 'logo_tbank.jpg'), x, y, size, bg=WHITE)
def draw_tbank(img, x, y, size):
    _paste_square_logo(img, os.path.join(OUT, 'logo_sber.jpg'), x, y, size, bg=WHITE)
def draw_raif(img, x, y, size):
    _paste_square_logo(img, os.path.join(OUT, 'logo_raif.jpg'), x, y, size)
def draw_otp(img, x, y, size):
    _paste_square_logo(img, os.path.join(OUT, 'logo_otp.webp'), x, y, size)

def bank_label(d, x, y, size, name):
    f_lbl = font(F_SB, 26)
    bb = d.textbbox((0,0), name, font=f_lbl)
    d.text((x+size/2-(bb[2]-bb[0])/2, y+size+12), name, font=f_lbl, fill=WHITE)

# ═══════════════════════════════════════════
# SLIDE 1 · COVER
# ═══════════════════════════════════════════
def slide1():
    img = Image.open(PHOTO).convert("RGB")
    iw, ih = img.size
    scale = max(W/iw, H/ih)
    nw, nh = int(iw*scale), int(ih*scale)
    img = img.resize((nw, nh), Image.LANCZOS)
    left = (nw-W)//2; top = (nh-H)//2
    img = img.crop((left, top, left+W, top+H))

    overlay = Image.new('RGBA', (W, H), (0,0,0,0))
    od = ImageDraw.Draw(overlay)
    for i in range(560):
        a = int(200 * ((560-i)/560)**1.6)
        od.rectangle([(0, i),(W, i+1)], fill=(0,0,0,a))
    for i in range(400):
        a = int(220 * (i/400)**1.4)
        od.rectangle([(0, H-400+i),(W, H-400+i+1)], fill=(0,0,0,a))
    img = Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB')
    d = ImageDraw.Draw(img)

    rect(d, (60, 75), (6, 80), RED)
    text(d, (90, 80), 'ИНСАЙТЫ  ·  AI NATIVE CONF 2026', font(F_SB, 26), RED)
    text(d, (90, 115), 'РЕПОРТАЖ · МОСКВА · 20 ОКТЯБРЯ', font(F_S, 17), WHITE)

    multiline(d, (60, 170), [
        'ГЛАВНАЯ AI-КОНФА РФ',
        'ПО ИИ-АГЕНТАМ ДЛЯ IT',
        'РАЗБОР ИНСАЙТЫ',
    ], font(F_SC, 62), GOLD, line_spacing=1.08)

    text(d, (60, 920), 'ЧТО СКАЗАЛИ ЛИДЕРЫ ИИ-НАПРАВЛЕНИЙ', font(F_SB, 26), GOLD)
    y_logo, size, gap = 970, 150, 32
    total_w = size*4 + gap*3
    sx = (W - total_w)//2
    draw_sber(img, sx, y_logo, size)
    draw_tbank(img, sx+size+gap, y_logo, size)
    draw_raif(img, sx+(size+gap)*2, y_logo, size)
    draw_otp(img, sx+(size+gap)*3, y_logo, size)
    d = ImageDraw.Draw(img)
    for i, lbl in enumerate(['СБЕР', 'Т-БАНК', 'РАЙФ', 'ОТП']):
        bank_label(d, sx + i*(size+gap), y_logo, size, lbl)

    text(d, (W-60, H-50), 'ЛИСТАЙ →', font(F_SB, 26), GOLD, anchor='ra')
    text(d, (60, H-50), '10 ДОКЛАДОВ · AI-NATIVE · 1 МИТАП', font(F_SB, 28), WHITE)

    img.save(os.path.join(OUT, 's1-cover.jpg'), 'JPEG', quality=95)
    print('s1 ok')

# ═══════════════════════════════════════════
# SLIDE 2 · AI-NATIVE
# ═══════════════════════════════════════════
def slide2():
    img, d = lbg_slide()
    header_slide(d, 2, 'ГЛАВНАЯ ИДЕЯ · AI-NATIVE')

    multiline(d, (60, 220), [
        'Прикручивать ИИ',
        'к старым процессам —',
    ], font(F_SB, 54), DARK, line_spacing=1.1)
    text(d, (60, 400), 'тупиковый путь', font(FS_I, 56), RED)

    rect(d, (60, 540), (120, 4), RED)
    text(d, (60, 570), 'Сергей Рябов · Сбер · keynote', font(F_S, 28), MID_GREY)

    col_w = (W - 120 - 40) // 2
    y_cols = 660
    # AI-powered
    d.rounded_rectangle([(60, y_cols),(60+col_w, y_cols+430)], radius=14, fill=(238,238,238))
    text(d, (85, y_cols+25), 'AI-POWERED', font(F_SB, 26), MID_GREY)
    text(d, (85, y_cols+60), 'прикрутили сверху', font(F_S, 28), MID_GREY)
    yy = y_cols + 115
    for b in ['— ИИ как плагин', '— процессы прежние', '— команда та же', '— KPI не меняются', '— ×1,2 эффективность', '— провал 75%']:
        text(d, (85, yy), b, font(F_S, 26), DARK_GREY); yy += 42

    col2_x = 60 + col_w + 40
    d.rounded_rectangle([(col2_x, y_cols),(col2_x+col_w, y_cols+430)], radius=14, outline=RED, width=4, fill=(254,245,243))
    text(d, (col2_x+25, y_cols+25), 'AI-NATIVE', font(F_SB, 26), RED)
    text(d, (col2_x+25, y_cols+60), 'перепроектировали', font(F_S, 28), DARK_GREY)
    yy = y_cols + 115
    for b in ['— процесс с нуля', '— ИИ в ядре системы', '— роли переопределены', '— новые KPI', '— ×3–10 эффективность', '— прорыв']:
        text(d, (col2_x+25, yy), b, font(F_S, 26), DARK); yy += 42

    multiline(d, (60, 1170), [
        'Единица трансформации — сквозной процесс,',
        'не отдельный агент',
    ], font(FS_I, 26), DARK_GREY, line_spacing=1.2)
    footer_slide(d)
    img.save(os.path.join(OUT, 's2-native.jpg'), 'JPEG', quality=95)
    print('s2 ok')

# ═══════════════════════════════════════════
# SLIDE 3 · СБЕР — AI NATIVE ТРАНСФОРМАЦИЯ
# ═══════════════════════════════════════════
def slide3():
    img, d = lbg_slide()
    header_slide(d, 3, 'ДОКЛАД СБЕРА · KEYNOTE')

    # Логотип Сбера
    draw_sber(img, 60, 190, 120)
    d = ImageDraw.Draw(img)
    text(d, (210, 210), 'СБЕР', font(F_SB, 32), DARK)
    text(d, (210, 255), 'Сергей Рябов', font(F_S, 28), MID_GREY)
    text(d, (210, 285), 'AI Native трансформация', font(FS_I, 26), DARK_GREY)

    rect(d, (60, 400), (120, 4), RED)

    multiline(d, (60, 440), [
        'Три слоя',
        'трансформации',
    ], font(F_SB, 60), DARK, line_spacing=1.05)

    items = [
        ('01', 'ПРОЦЕСС', 'перепроектировать с нуля вокруг ИИ'),
        ('02', 'КОМАНДА', 'новые роли, новые KPI, новые навыки'),
        ('03', 'ТЕХНОЛОГИЯ', 'не плагин — а ядро'),
    ]
    y = 720
    for n, t, desc in items:
        text(d, (60, y), n, font(F_SB, 36), RED)
        text(d, (160, y+2), t, font(F_SB, 28), DARK)
        text(d, (160, y+42), desc, font(F_S, 26), MID_GREY)
        y += 110

    y += 10
    d.rounded_rectangle([(60, y),(W-60, y+100)], radius=10, fill=(240,240,240))
    text(d, (85, y+20), 'Главный тезис', font(F_SB, 26), RED)
    text(d, (85, y+50), 'Технология первой — провал', font(FS_I, 26), DARK)

    footer_slide(d)
    img.save(os.path.join(OUT, 's3-sber.jpg'), 'JPEG', quality=95)
    print('s3 ok')

# ═══════════════════════════════════════════
# SLIDE 4 · Т-БАНК — AI AGENT DESIGN CANVAS
# ═══════════════════════════════════════════
def slide4():
    img, d = lbg_slide()
    header_slide(d, 4, 'ДОКЛАД Т-БАНКА')

    draw_tbank(img, 60, 190, 120)
    d = ImageDraw.Draw(img)
    text(d, (210, 210), 'Т-БАНК', font(F_SB, 32), DARK)
    text(d, (210, 255), 'Зоя Маттис', font(F_S, 28), MID_GREY)
    text(d, (210, 285), 'AI Agent Design Canvas', font(FS_I, 26), DARK_GREY)

    rect(d, (60, 400), (120, 4), RED)

    multiline(d, (60, 440), [
        'Не каждая задача',
        'требует ИИ-агента',
    ], font(F_SB, 54), DARK, line_spacing=1.1)

    # Разбор — что выбрать
    y = 700
    rows = [
        ('ПРОСТАЯ RULE-BASED', 'обычная автоматизация'),
        ('ПРЕДСКАЗУЕМЫЙ ДИАЛОГ', 'бот по сценарию'),
        ('МНОГОШАГОВАЯ С КОНТЕКСТОМ', 'LLM без агента'),
        ('АВТОНОМНЫЕ РЕШЕНИЯ', 'ИИ-агент'),
    ]
    for title, action in rows:
        d.rounded_rectangle([(60, y),(W-60, y+60)], radius=8, fill=(238,238,238))
        text(d, (85, y+16), title, font(F_SB, 28), DARK)
        text(d, (W-85, y+16), action, font(FS_I, 28), RED, anchor='ra')
        y += 72

    y += 20
    text(d, (60, y), 'Разбираться в этом нужно', font(F_S, 26), DARK_GREY)
    text(d, (60, y+32), 'ДО БЮДЖЕТА, а не после', font(F_SB, 28), RED)

    footer_slide(d)
    img.save(os.path.join(OUT, 's4-tbank.jpg'), 'JPEG', quality=95)
    print('s4 ok')

# ═══════════════════════════════════════════
# SLIDE 5 · УДАР №1 · ЛЮДИ (Умбрелла IT)
# ═══════════════════════════════════════════
def slide5():
    img, d = lbg_slide()
    header_slide(d, 5, 'УДАР №1 · ЛЮДИ')

    multiline(d, (60, 230), [
        'ИИ ломается',
        'не на коде',
    ], font(F_SB, 86), DARK, line_spacing=1.05)
    text(d, (60, 430), 'А на людях', font(FS_I, 76), RED)

    rect(d, (60, 590), (120, 4), RED)
    text(d, (60, 620), 'Умбрелла IT · AI Native Conf', font(F_S, 28), MID_GREY)

    text(d, (60, 710), '60–70%', font(F_SB, 100), RED)
    multiline(d, (60, 840), [
        'ПРОВАЛОВ AI-ПИЛОТОВ —',
        'НЕ ТЕХНОЛОГИЯ, А',
        'ОРГ БАРЬЕРЫ И',
        'СТРАХ ИЗМЕНЕНИЙ',
    ], font(F_SC, 40), DARK, line_spacing=1.18)

    text(d, (60, 1180), '«Решение всегда через HR, не через IT»', font(FS_I, 26), DARK_GREY)
    footer_slide(d)
    img.save(os.path.join(OUT, 's5-people.jpg'), 'JPEG', quality=95)
    print('s5 ok')

# ═══════════════════════════════════════════
# SLIDE 6 · УДАР №2 · ЦЕНА (ОТП)
# ═══════════════════════════════════════════
def slide6():
    img, d = lbg_slide()
    header_slide(d, 6, 'УДАР №2 · ЦЕНА')

    multiline(d, (60, 220), [
        'Если в КП',
        'по ИИ нет',
    ], font(F_SB, 70), DARK, line_spacing=1.05)
    text(d, (60, 380), '4 статей —', font(F_SB, 70), DARK)
    text(d, (60, 470), 'вас обманывают', font(FS_I, 56), RED)

    rect(d, (60, 600), (120, 4), RED)
    text(d, (60, 630), 'Богдан Гарбар · ОТП Банк', font(F_S, 26), MID_GREY)

    rows = [
        ('01', 'РАЗРАБОТКА',       'код, модели, пилот'),
        ('02', 'ИНФРАСТРУКТУРА',   'серверы, GPU, хранилище'),
        ('03', 'CHANGE MANAGEMENT','обучение, адаптация команды'),
        ('04', 'COMPLIANCE',       '152-ФЗ, ФСТЭК, Приказ № 21'),
    ]
    y = 720
    for n, title, desc in rows:
        text(d, (60, y), n, font(F_SB, 32), RED)
        text(d, (140, y+2), title, font(F_SB, 28), DARK)
        text(d, (140, y+38), desc, font(F_S, 26), MID_GREY)
        y += 85

    footer_slide(d)
    img.save(os.path.join(OUT, 's6-economy.jpg'), 'JPEG', quality=95)
    print('s6 ok')

# ═══════════════════════════════════════════
# SLIDE 7 · УДАР №3 · РЕАЛЬНОСТЬ (Прегель)
# ═══════════════════════════════════════════
def slide7():
    img, d = lbg_slide()
    header_slide(d, 7, 'УДАР №3 · РЕАЛЬНОСТЬ')

    text(d, (60, 220), 'Только', font(F_SB, 60), DARK)
    text(d, (60, 300), '1 из 4', font(F_SB, 180), RED)
    multiline(d, (60, 540), [
        'клиник вытянет',
        'ИИ-агентов',
    ], font(F_SB, 56), DARK, line_spacing=1.1)

    rect(d, (60, 740), (120, 4), RED)

    sq, gap = 150, 20
    total_w = sq*4 + gap*3
    sx = (W - total_w)//2
    y_sq = 800
    for i in range(4):
        x = sx + i*(sq+gap)
        if i < 3:
            d.rounded_rectangle([(x, y_sq),(x+sq, y_sq+sq)], radius=14, fill=(230,230,230), outline=(200,200,200), width=2)
            d.line([(x+34, y_sq+34),(x+sq-34, y_sq+sq-34)], fill=(180,60,45), width=5)
            d.line([(x+sq-34, y_sq+34),(x+34, y_sq+sq-34)], fill=(180,60,45), width=5)
        else:
            d.rounded_rectangle([(x, y_sq),(x+sq, y_sq+sq)], radius=14, fill=RED)
            f_c = font(F_SB, 100)
            bb = d.textbbox((0,0), '✓', font=f_c)
            d.text((x+sq/2-(bb[2]-bb[0])/2, y_sq+sq/2-(bb[3]-bb[1])/2-10), '✓', font=f_c, fill=WHITE)

    y = y_sq + sq + 30
    multiline(d, (60, y), [
        'Остальным нужны либо внешние эксперты,',
        'либо готовые продуктовые решения',
    ], font(F_S, 26), DARK, line_spacing=1.3)

    text(d, (60, y+100), 'Ксения Кузнецова · Прегель', font(FS_I, 28), DARK_GREY)
    footer_slide(d)
    img.save(os.path.join(OUT, 's7-four.jpg'), 'JPEG', quality=95)
    print('s7 ok')

# ═══════════════════════════════════════════
# SLIDE 8 · РАЙФ — Единица трансформации
# ═══════════════════════════════════════════
def slide8():
    img, d = lbg_slide()
    header_slide(d, 8, 'ВЫВОД · РАЙФФАЙЗЕН')

    draw_raif(img, 60, 190, 120)
    d = ImageDraw.Draw(img)
    text(d, (210, 210), 'РАЙФФАЙЗЕН', font(F_SB, 28), DARK)
    text(d, (210, 250), 'Андрей Усенко', font(F_S, 26), MID_GREY)
    text(d, (210, 278), 'Не ускорять старую организацию', font(FS_I, 28), DARK_GREY)

    rect(d, (60, 400), (120, 4), RED)

    multiline(d, (60, 440), [
        'Единица',
        'AI-трансформации',
    ], font(F_SB, 56), DARK, line_spacing=1.08)
    text(d, (60, 630), 'не роль, не сотрудник,', font(F_S, 26), MID_GREY)
    text(d, (60, 670), 'не отдельный агент', font(F_S, 26), MID_GREY)

    text(d, (60, 770), 'А — ', font(F_S, 36), DARK_GREY)
    text(d, (160, 770), 'сквозной процесс', font(FS_I, 48), RED)

    y = 900
    d.rounded_rectangle([(60, y),(W-60, y+280)], radius=14, fill=(254,245,243), outline=RED, width=3)
    text(d, (85, y+25), 'ПРИМЕНИТЕЛЬНО К КЛИНИКЕ', font(F_SB, 28), RED)
    bullets = [
        '— не «ИИ-ассистент врача» как роль',
        '— а сквозной путь первички: заявка → звонок →',
        '   запись → приём → допродажа → повторный визит',
        '— ИИ встроен в каждую точку, не поверх',
    ]
    yy = y + 70
    for b in bullets:
        text(d, (85, yy), b, font(F_S, 26), DARK); yy += 42

    footer_slide(d)
    img.save(os.path.join(OUT, 's8-raif.jpg'), 'JPEG', quality=95)
    print('s8 ok')

# ═══════════════════════════════════════════
# SLIDE 9 · ПРИЗЕМЛЕНИЕ · КЛИНИКА
# ═══════════════════════════════════════════
def slide9():
    img, d = lbg_slide()
    header_slide(d, 9, 'ПРИЗЕМЛЕНИЕ · КЛИНИКА')

    multiline(d, (60, 230), [
        'Что делать',
        'собственнику',
    ], font(F_SB, 72), DARK, line_spacing=1.05)
    text(d, (60, 410), 'до первого миллиона', font(FS_I, 48), RED)

    rect(d, (60, 540), (120, 4), RED)

    items = [
        ('01', 'Перепроектировать процесс сверху'),
        ('02', 'Единица изменений — сквозной процесс'),
        ('03', 'Определить уровень автономии ДО внедрения'),
        ('04', 'Проверить compliance-опыт подрядчика'),
        ('05', '60–70% успеха — работа с командой'),
        ('06', 'Снимать страх изменений до запуска, не после'),
    ]
    y = 600
    for n, t in items:
        text(d, (60, y), n, font(F_SB, 32), RED)
        text(d, (140, y+4), t, font(F_SB, 26), DARK)
        y += 70

    footer_slide(d)
    img.save(os.path.join(OUT, 's9-clinic.jpg'), 'JPEG', quality=95)
    print('s9 ok')

# ═══════════════════════════════════════════
# SLIDE 10 · CTA · МИТАП
# ═══════════════════════════════════════════
def slide10():
    img, d = lbg_slide()
    header_slide(d, 10, 'ОНЛАЙН-МИТАП · 5 НОЯБРЯ')

    multiline(d, (60, 220), [
        'ИИ в клинике:',
    ], font(F_SB, 56), DARK, line_spacing=1.05)
    text(d, (60, 300), '+30% к выручке', font(F_SB, 56), DARK)
    text(d, (60, 376), 'или штраф', font(F_SB, 56), DARK)
    text(d, (60, 452), '500 млн ₽', font(FS_I, 64), RED)

    rect(d, (60, 580), (120, 4), RED)
    text(d, (60, 610), '5 НОЯБРЯ · 12:00 (МСК) · ОНЛАЙН · БЕСПЛАТНО', font(F_SB, 26), DARK)

    text(d, (60, 670), 'ЭКСПЕРТЫ', font(F_SB, 28), RED)
    experts = [
        'Артём Бандин · «Лёгкая стоматология»',
        'Анастас Кубус · «Два Дантиста», СПб',
        'Константин Ким · KIM.agency',
        'Андрей Проников · Статум',
        'Александр Воронихин · LoyalMed',
        'Татьяна Никитина · «Дентал Премиум»',
    ]
    y = 710
    for e in experts:
        text(d, (60, y), '— ' + e, font(F_S, 26), DARK_GREY)
        y += 36

    rect(d, (60, 970), (W-120, 120), RED)
    text(d, (90, 990), 'РЕГИСТРАЦИЯ', font(F_SB, 32), WHITE)
    text(d, (90, 1040), 'Клуб Инсайты · ссылка в профиле →', font(F_S, 26), (255,220,220))

    footer_slide(d, swipe='КОНЕЦ →')
    img.save(os.path.join(OUT, 's10-cta.jpg'), 'JPEG', quality=95)
    print('s10 ok')

if __name__ == '__main__':
    slide1(); slide2(); slide3(); slide4(); slide5()
    slide6(); slide7(); slide8(); slide9(); slide10()
    print('all 10 slides done')
