"""
Карусель 006 · 10 слайдов · Instagram 1080x1350
АНОНС ОНЛАЙН-МИТАПА ИНСАЙТЫ · 5 НОЯБРЯ · ИИ в клинике
Все эксперты — равные по формату. Крупные шрифты. Естественный коллаж.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

W, H = 1080, 1350
OUT = os.path.dirname(os.path.abspath(__file__))
TOTAL = 10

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
def tw(d,s,f):
    b=d.textbbox((0,0),s,font=f); return b[2]-b[0]
def wrap(d, s, f, max_w):
    words = s.split(' '); lines=[]; cur=''
    for w in words:
        t = (cur+' '+w).strip()
        if tw(d,t,f) <= max_w: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def header_slide(d, n, label):
    rect(d, (60, 80), (6, 60), RED)
    text(d, (90, 85), label, font(F_SB, 28), RED)
    text(d, (W-60, 95), f"{n:02d} / {TOTAL:02d}", font(F_S, 30), MID_GREY, anchor="ra")

def footer_slide(d, swipe='ЛИСТАЙ  →'):
    text(d, (W-60, H-50), swipe, font(F_SB, 30), RED, anchor="ra")
    text(d, (60, H-50), 'ИНСАЙТЫ · МИТАП 5 НОЯБРЯ', font(F_SB, 30), MID_GREY)

def lbg_slide():
    img = Image.new("RGB", (W, H), LBG)
    return img, ImageDraw.Draw(img)

def center_crop_portrait(path, w, h, zoom=1.0, v_offset=0.2, h_offset=0.5):
    """zoom>1 — приближение; v_offset — доля сверху; h_offset — доля слева (0.5 центр)."""
    im = Image.open(path).convert('RGB')
    iw, ih = im.size
    target_ar = w/h
    cur_ar = iw/ih
    if cur_ar > target_ar:
        new_w = int(ih*target_ar)
        left = max(0, min(iw-new_w, int((iw-new_w)*h_offset)))
        im = im.crop((left, 0, left+new_w, ih))
    else:
        new_h = int(iw/target_ar)
        top = max(0, int((ih-new_h)*v_offset))
        im = im.crop((0, top, iw, top+new_h))
    if zoom > 1.0:
        iw, ih = im.size
        new_w = int(iw/zoom); new_h = int(ih/zoom)
        left = max(0, min(iw-new_w, int((iw-new_w)*h_offset)))
        top = max(0, int((ih-new_h)*0.3))
        im = im.crop((left, top, left+new_w, top+new_h))
    return im.resize((w, h), Image.LANCZOS)

# ═══════════════════════════════════════════
# SLIDE 1 · ОБЛОЖКА — РАВНЫЙ КОЛЛАЖ 7 ФОТО
# ═══════════════════════════════════════════
def slide1():
    img = Image.new("RGB", (W, H), DARK)

    # Сетка 4×2 = 8 ячеек. 7 экспертов + 1 ИИ-агент (8-й участник).
    tile_w = W // 4   # 270
    tile_h = 380
    y0 = 180

    # (имя, zoom, v_offset) — порядок = позиция в сетке
    # Row 1: Bandin, Kubus, Pronikov, Voronikhin
    # Row 2: Nikitina, Kim (между нами), Olga, AI-tile
    photos = [
        ('bandin.jpg',     1.00, 0.15),
        ('kubus.jpg',      1.25, 0.10),
        ('pronikov.jpg',   1.50, 0.08, 0.3),   # сдвинуть крайний крон ВЛЕВО (убрать стену справа)
        ('voronikhin.jpg', 1.00, 0.15),
        ('nikitina.jpg',   1.15, 0.10),
        ('kim.jpg',        1.20, 0.18),  # приблизить, Ким между Таней и Ольгой
        ('olga.jpg',       1.20, 0.10),
    ]

    for idx, item in enumerate(photos):
        p, z, v = item[0], item[1], item[2]
        h = item[3] if len(item) > 3 else 0.5
        col = idx % 4
        row = idx // 4
        pt = center_crop_portrait(os.path.join(OUT, p), tile_w, tile_h, zoom=z, v_offset=v, h_offset=h)
        img.paste(pt, (col*tile_w, y0 + row*tile_h))

    d = ImageDraw.Draw(img)

    # 8-я ячейка — ИИ-АГЕНТ: фото робота с красной подписью снизу
    ai_x = 3 * tile_w
    ai_y = y0 + tile_h
    robot = center_crop_portrait(os.path.join(OUT, 'ai_robot.jpg'), tile_w, tile_h, zoom=1.0, v_offset=0.3)
    img.paste(robot, (ai_x, ai_y))
    d = ImageDraw.Draw(img)
    # Красная подпись-плашка снизу плитки — только AI агент
    label_h = 70
    rect(d, (ai_x, ai_y + tile_h - label_h), (tile_w, label_h), RED)
    text(d, (ai_x + tile_w//2, ai_y + tile_h - 52), 'AI АГЕНТ', font(F_SB, 32), WHITE, anchor='ma')

    # Тёмный хедер
    rect(d, (0, 0), (W, 180), DARK)
    rect(d, (0, 0), (W, 14), RED)
    rect(d, (60, 40), (6, 110), RED)
    text(d, (90, 46), 'ОНЛАЙН-МИТАП ИНСАЙТЫ', font(F_SB, 36), RED)
    text(d, (90, 94), '5 НОЯБРЯ · 12:00', font(F_SB, 28), WHITE)

    # Нижний блок — ещё крупнее заголовок
    y_hd_start = y0 + 2*tile_h  # 180+760=940
    rect(d, (0, y_hd_start), (W, H-y_hd_start), DARK)

    y_hd = y_hd_start + 40
    multiline(d, (60, y_hd), [
        'ИИ в клинике:',
    ], font(F_SB, 68), WHITE, line_spacing=1.05)
    y_hd += 86
    multiline(d, (60, y_hd), [
        '+30% к выручке',
        'или штраф 500 млн',
    ], font(F_SB, 68), WHITE, line_spacing=1.05)

    text(d, (60, H-50), '7 ЭКСПЕРТОВ + 1 ИИ-АГЕНТ', font(F_SB, 28), WHITE)
    text(d, (W-60, H-50), 'ЛИСТАЙ →', font(F_SB, 28), GOLD, anchor='ra')

    img.save(os.path.join(OUT, 's1-cover.jpg'), 'JPEG', quality=95)
    print('s1 ok')

# ═══════════════════════════════════════════
# Универсальный слайд ЭКСПЕРТ — крупные шрифты, без AI-градиента
# ═══════════════════════════════════════════
def expert_slide(idx, label, photo_file, name, role_badge, title_line, hook, bullets, outfile, bottom_bg=LBG, photo_zoom=1.0, photo_v=0.1, photo_fit='cover'):
    img, d = lbg_slide()
    header_slide(d, idx, label)

    photo_h = 640
    if photo_fit == 'contain':
        # Вписать всю картинку в фрейм без обрезки, боковые поля — фоном
        from PIL import Image as PI
        src = PI.open(os.path.join(OUT, photo_file)).convert('RGB')
        iw, ih = src.size
        scale = min(W/iw, photo_h/ih)
        nw, nh = int(iw*scale), int(ih*scale)
        src_r = src.resize((nw, nh), PI.LANCZOS)
        # Фон плитки — LBG
        frame = PI.new('RGB', (W, photo_h), LBG)
        frame.paste(src_r, ((W-nw)//2, (photo_h-nh)//2))
        img.paste(frame, (0, 160))
    else:
        photo = center_crop_portrait(os.path.join(OUT, photo_file), W, photo_h, zoom=photo_zoom, v_offset=photo_v)
        img.paste(photo, (0, 160))
    d = ImageDraw.Draw(img)

    # Чёткая красная линия-разделитель между фото и текстом
    rect(d, (0, 160+photo_h), (W, 6), RED)

    # Role badge — красная плашка в правом верхнем углу над фото
    bb = d.textbbox((0,0), role_badge, font=font(F_SB, 28))
    bw = bb[2]-bb[0]
    rect(d, (W-60-bw-36, 180), (bw+36, 48), RED)
    text(d, (W-60-bw-18, 190), role_badge, font(F_SB, 28), WHITE)

    # Имя под фото
    y = 160 + photo_h + 30
    text(d, (60, y), name, font(F_SB, 52), DARK)
    y += 76

    # Компания / роль
    lines = wrap(d, title_line, font(F_SB, 32), W-120)
    y = multiline(d, (60, y), lines, font(F_SB, 32), RED, line_spacing=1.3)
    y += 26

    # Hook курсивом (пропускаем если пусто)
    if hook:
        lines = wrap(d, hook, font(FS_I, 32), W-120)
        y = multiline(d, (60, y), lines, font(FS_I, 32), DARK_GREY, line_spacing=1.3)
        y += 24

    # Регалии буллетами — крупнее
    for b in bullets:
        lines = wrap(d, '— ' + b, font(F_SB, 34), W-120)
        y = multiline(d, (60, y), lines, font(F_SB, 34), DARK, line_spacing=1.3)
        y += 10

    footer_slide(d)
    img.save(os.path.join(OUT, outfile), 'JPEG', quality=95)
    print(f'{outfile} ok')

def slide2():
    expert_slide(
        3, 'ЭКСПЕРТ 2 · ПРАКТИК',
        'bandin.jpg',
        'Артём Бандин',
        'ПРАКТИК',
        'Основатель сети клиник «Лёгкая стоматология»',
        'Один из первых в отрасли системно внедрил ИИ в клинические и управленческие процессы',
        [
            'Прошёл путь от пилота до рабочих ИИ-агентов',
            'Расскажет, что сработало — а что сломалось',
        ],
        's2-bandin.jpg',
        photo_v=0.2
    )

def slide3():
    expert_slide(
        2, 'ЭКСПЕРТ 1 · ОЦИФРОВАЛ ПОЛНОСТЬЮ',
        'kubus.jpg',
        'Анастас Кубус',
        'ОЦИФРОВАЛ',
        'СЕО клиник «Два Дантиста», Санкт-Петербург',
        'Оцифровал клинику ИИ-агентами. Делится опытом внедрения на практике',
        [
            'Автор курса по ИИ-агентам для стоматологии',
            'Расскажет, какие агенты реально окупаются в сети',
        ],
        's3-kubus.jpg',
        photo_v=0.3
    )

def slide4():
    expert_slide(
        5, 'ЭКСПЕРТ 4 · РАЗРАБОТКА',
        'kim.jpg',
        'Константин Ким',
        'AI-ПРОДУКТ',
        'Основатель KIM.agency · Golden Mercury 2025',
        'Эксперт по разработке AI-решений для бизнеса',
        [
            'Что ждать от AI-подрядчика в договоре',
            'Как не слить бюджет на пилот',
        ],
        's4-kim.jpg',
        photo_v=0.3
    )

def slide5():
    expert_slide(
        6, 'ЭКСПЕРТ 5 · АНАЛИТИКА',
        'pronikov.jpg',
        'Андрей Проников',
        'ЦИФРЫ',
        'Основатель «Статум» · сквозная аналитика, Сколково',
        'Взгляд со стороны разработчика твёрдого программного продукта',
        [
            'Какие метрики смотреть ДО и ПОСЛЕ внедрения',
            'Как считать окупаемость ИИ-агентов',
        ],
        's5-pronikov.jpg',
        photo_v=0.4
    )

def slide6():
    expert_slide(
        7, 'ЭКСПЕРТ 6 · ВЗГЛЯД ПРОГРАММИСТА',
        'voronikhin.jpg',
        'Александр Воронихин',
        'ПРОГРАММИСТ',
        'Основатель системы LoyalMed',
        'Взгляд со стороны разработчика программных продуктов для медицины',
        [
            'Что ИИ закроет, а что сломает',
            'Где агент — помощник, а где — ошибка',
        ],
        's6-voronikhin.jpg',
        photo_v=0.35
    )

def slide7():
    expert_slide(
        4, 'ЭКСПЕРТ 3 · ПРЕМИУМ',
        'nikitina.jpg',
        'Татьяна Никитина',
        'СТАНДАРТЫ',
        '«Дентал Премиум» · АНО «Культура здоровья» · «НикитинаПро»',
        'Эксперт по сервису и стандартам в премиум-стоматологии',
        [
            'Как ИИ не ломает контакт с пациентом',
            'Какие процессы автоматизировать нельзя',
        ],
        's7-nikitina.jpg',
        photo_zoom=1.2, photo_v=0.25
    )

def slide8():
    expert_slide(
        8, 'МОДЕРАТОР',
        'olga.jpg',
        'Ольга Зиберт',
        'МОДЕРАТОР',
        'Основатель «Инсайты» · автор «Инсайт медиа»',
        'Стратегический консультант собственников клиник. Модератор митапа',
        [
            'Автор Lovemark-стратегии для клиник',
            'Ведёт Клуб Инсайты для собственников',
        ],
        's8-olga.jpg',
        photo_v=0.25
    )

# ═══════════════════════════════════════════
# SLIDE 9 · О ЧЁМ РАЗБОР
# ═══════════════════════════════════════════
def slide9():
    img, d = lbg_slide()
    header_slide(d, 9, 'О ЧЁМ РАЗБОР')

    multiline(d, (60, 220), [
        'Три вопроса,',
        'на которые ответят',
    ], font(F_SB, 56), DARK, line_spacing=1.1)
    text(d, (60, 410), '7 экспертов индустрии', font(FS_I, 46), RED)

    rect(d, (60, 560), (120, 4), RED)

    y = 620
    items = [
        ('01', 'ДЕНЬГИ', 'Где ИИ-агенты реально дают экономию, а где — рост валовой выручки клиники'),
        ('02', 'ТЕХНОЛОГИЯ', 'С каких ИИ-агентов начинать в 2026, какие задачи закрывать первыми'),
        ('03', 'ПРАВО', 'Как внедрять ИИ в рамках 10 законов и не попасть на штраф до 500 млн ₽'),
    ]
    for n, title, desc in items:
        text(d, (60, y), n, font(F_SB, 42), RED)
        text(d, (170, y+2), title, font(F_SB, 30), DARK)
        lines = wrap(d, desc, font(F_S, 28), W-230)
        multiline(d, (170, y+50), lines, font(F_S, 28), DARK_GREY, line_spacing=1.3)
        y += 180

    footer_slide(d)
    img.save(os.path.join(OUT, 's9-about.jpg'), 'JPEG', quality=95)
    print('s9 ok')

# ═══════════════════════════════════════════
# SLIDE 10 · CTA
# ═══════════════════════════════════════════
def slide10():
    img, d = lbg_slide()
    header_slide(d, 10, 'РЕГИСТРАЦИЯ · КЛУБ ИНСАЙТЫ')

    multiline(d, (60, 220), [
        'Собрали',
        'за одним столом',
    ], font(F_SB, 56), DARK, line_spacing=1.08)

    y = 400
    bullets = [
        'собственников клиник',
        'разработчиков IT-сектора',
        'эксперта по AI-продуктам',
    ]
    for b in bullets:
        text(d, (60, y), '—  ' + b, font(FS_I, 32), RED); y += 48

    text(d, (60, 600), '5 ноября · онлайн · бесплатно', font(FS_I, 36), RED)

    rect(d, (60, 680), (120, 4), RED)

    y = 730
    text(d, (60, y), 'ФОРМАТ', font(F_SB, 28), RED)
    y += 42
    lines = wrap(d, 'Открытая экспертная дискуссия с разбором кейсов и ответами на вопросы участников.', font(F_S, 28), W-120)
    y = multiline(d, (60, y), lines, font(F_S, 28), DARK_GREY, line_spacing=1.35)
    y += 24

    text(d, (60, y), 'ЗАЧЕМ ИДТИ', font(F_SB, 30), RED)
    y += 48
    lines = wrap(d, 'За 1,5 часа — три взгляда на ИИ в клинике: собственник, разработчик, AI-эксперт. Без вендорских презентаций.', font(F_SB, 32), W-120)
    y = multiline(d, (60, y), lines, font(F_SB, 32), DARK, line_spacing=1.35)

    rect(d, (60, 1140), (W-120, 130), RED)
    text(d, (90, 1160), 'РЕГИСТРАЦИЯ', font(F_SB, 38), WHITE)
    text(d, (90, 1220), 'Клуб Инсайты · ссылка в профиле →', font(F_S, 28), (255,220,220))

    footer_slide(d, swipe='КОНЕЦ →')
    img.save(os.path.join(OUT, 's10-cta.jpg'), 'JPEG', quality=95)
    print('s10 ok')

if __name__ == '__main__':
    slide1(); slide2(); slide3(); slide4(); slide5()
    slide6(); slide7(); slide8(); slide9(); slide10()
    print('all 10 slides done')
