import os
import sys
from PIL import Image, ImageDraw, ImageFont

# Define palette colors
BG_COLOR = (18, 22, 28)        # Very dark elegant blue-gray
CARD_BG = (26, 33, 42)         # Slightly lighter card background
ACCENT_RED = (255, 77, 73)     # Warning coral red
ACCENT_ORANGE = (255, 120, 40) # Fire orange
ACCENT_AMBER = (245, 158, 11)  # Warm gold / warning yellow
TEXT_WHITE = (255, 255, 255)   # Pure white
TEXT_LIGHT = (240, 243, 246)   # Cream/off-white for reading
TEXT_MUTED = (148, 163, 184)   # Soft gray for body text
TEXT_HIGHLIGHT = (253, 224, 71)# Bright yellow accent text
BORDER_COLOR = (45, 55, 72)    # Card border color

# Font paths
FONT_BOLD_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REGULAR_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

# Load fonts of different sizes
try:
    font_title = ImageFont.truetype(FONT_BOLD_PATH, 42)
    font_subtitle = ImageFont.truetype(FONT_BOLD_PATH, 24)
    font_section_header = ImageFont.truetype(FONT_BOLD_PATH, 28)
    font_card_title = ImageFont.truetype(FONT_BOLD_PATH, 22)
    font_body_bold = ImageFont.truetype(FONT_BOLD_PATH, 18)
    font_body_regular = ImageFont.truetype(FONT_REGULAR_PATH, 18)
    font_small = ImageFont.truetype(FONT_REGULAR_PATH, 14)
    font_stat_num = ImageFont.truetype(FONT_BOLD_PATH, 72)
    font_stat_label = ImageFont.truetype(FONT_BOLD_PATH, 20)
    font_footer = ImageFont.truetype(FONT_REGULAR_PATH, 16)
    font_footer_bold = ImageFont.truetype(FONT_BOLD_PATH, 17)
except IOError:
    print("Fonts not found, falling back to default")
    font_title = font_subtitle = font_section_header = font_card_title = \
    font_body_bold = font_body_regular = font_small = font_stat_num = \
    font_stat_label = font_footer = font_footer_bold = ImageFont.load_default()

def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current_line = []
    for word in words:
        current_line.append(word)
        line_text = ' '.join(current_line)
        bbox = draw.textbbox((0, 0), line_text, font=font)
        w = bbox[2] - bbox[0]
        if w > max_width:
            current_line.pop()
            lines.append(' '.join(current_line))
            current_line = [word]
    if current_line:
        lines.append(' '.join(current_line))
    return lines

def draw_wrapped_text(draw, text, font, color, x, y, max_width, line_spacing=6):
    lines = wrap_text(text, font, max_width, draw)
    current_y = y
    for line in lines:
        draw.text((x, current_y), line, font=font, fill=color)
        bbox = draw.textbbox((x, current_y), line, font=font)
        h = bbox[3] - bbox[1]
        current_y += h + line_spacing
    return current_y

# Create canvas
canvas_width = 1200
canvas_height = 1800
img = Image.new("RGB", (canvas_width, canvas_height), BG_COLOR)
draw = ImageDraw.Draw(img)

# --- DRAWING DECORATIVE ELEMENTS ---
# Top glowing bar
draw.rectangle([(0, 0), (canvas_width, 15)], fill=ACCENT_RED)

# --- HEADER SECTION ---
# Title Box
y_offset = 60

# Draw subtle flame logo/icon in header
# Draw a minimalist flame at top-center
logo_x, logo_y = canvas_width // 2, 85
draw.polygon([
    (logo_x, logo_y - 30),
    (logo_x + 15, logo_y - 10),
    (logo_x + 25, logo_y + 15),
    (logo_x - 25, logo_y + 15),
    (logo_x - 15, logo_y - 10)
], fill=ACCENT_ORANGE)
draw.polygon([
    (logo_x, logo_y - 15),
    (logo_x + 10, logo_y),
    (logo_x + 15, logo_y + 15),
    (logo_x - 15, logo_y + 15),
    (logo_x - 10, logo_y)
], fill=ACCENT_AMBER)

y_offset += 60

# Main Title
title_part1 = "INCENDIES EN FRANCE :"
title_part2 = "ON NE PEUT PLUS DIRE"
title_part3 = "« QUI AURAIT PU PRÉDIRE ? »"

# Draw Title Parts Center Aligned
for part, font, color in [
    (title_part1, font_title, ACCENT_RED),
    (title_part2, font_title, TEXT_WHITE),
    (title_part3, font_title, ACCENT_AMBER)
]:
    bbox = draw.textbbox((0, 0), part, font=font)
    w = bbox[2] - bbox[0]
    draw.text(((canvas_width - w) // 2, y_offset), part, font=font, fill=color)
    y_offset += 55

# Subtitle
subtitle = "Un décryptage lucide de la crise climatique et structurelle des feux de forêts"
bbox = draw.textbbox((0, 0), subtitle, font=font_subtitle)
w = bbox[2] - bbox[0]
draw.text(((canvas_width - w) // 2, y_offset + 10), subtitle, font=font_subtitle, fill=TEXT_MUTED)

# Section Divider Line
y_offset += 70
draw.line([(80, y_offset), (canvas_width - 80, y_offset)], fill=BORDER_COLOR, width=2)
y_offset += 40

# --- SECTION 1: LE BILAN DE LA CRISE ---
section1_y = y_offset
# Draw Section Title with Red tag
draw.rounded_rectangle([(80, section1_y), (95, section1_y + 35)], radius=3, fill=ACCENT_RED)
draw.text((110, section1_y + 2), "1. LE BILAN DE LA CRISE CLIMATIQUE", font=font_section_header, fill=TEXT_WHITE)

# Card 1 background
card1_top = section1_y + 60
card1_height = 240
draw.rounded_rectangle([(80, card1_top), (canvas_width - 80, card1_top + card1_height)], radius=12, fill=CARD_BG, outline=BORDER_COLOR, width=1)

# Stat 1 (Left Column)
# Draw big 50 000 ha
stat1_val = "50 000"
stat1_unit = "HECTARES"
stat1_sub = "brûlés en France depuis le début de l'année 2026."
draw.text((120, card1_top + 40), stat1_val, font=font_stat_num, fill=ACCENT_RED)
draw.text((120, card1_top + 120), stat1_unit, font=font_stat_label, fill=TEXT_WHITE)
draw.text((120, card1_top + 150), "Var, Gironde, Landes... des brasiers hors norme.", font=font_small, fill=TEXT_MUTED)

# Divider line inside card
draw.line([(canvas_width // 2 - 20, card1_top + 30), (canvas_width // 2 - 20, card1_top + card1_height - 30)], fill=BORDER_COLOR, width=1)

# Stat 2 (Right Column)
stat2_val = "x 2,5"
stat2_sub = "C'est la multiplication de la surface propice aux incendies en France en l'espace de 40 ans."
stat2_source = "Source : Haut Conseil pour le Climat"
draw.text((canvas_width // 2 + 20, card1_top + 40), stat2_val, font=font_stat_num, fill=ACCENT_AMBER)
draw.text((canvas_width // 2 + 20, card1_top + 120), "SURFACE PROPICE", font=font_stat_label, fill=TEXT_WHITE)
draw_wrapped_text(draw, stat2_sub, font_body_regular, TEXT_LIGHT, canvas_width // 2 + 20, card1_top + 150, 480)
draw.text((canvas_width // 2 + 20, card1_top + 200), stat2_source, font=font_small, fill=TEXT_MUTED)

y_offset = card1_top + card1_height + 40

# --- SECTION 2: LA CRISE DES MOYENS DE PRÉVENTION ---
section2_y = y_offset
# Draw Section Title
draw.rounded_rectangle([(80, section2_y), (95, section2_y + 35)], radius=3, fill=ACCENT_RED)
draw.text((110, section2_y + 2), "2. MOYENS HUMAINS ET PRÉVENTION SACRIFIÉS", font=font_section_header, fill=TEXT_WHITE)

card2_top = section2_y + 60
card2_height = 420
draw.rounded_rectangle([(80, card2_top), (canvas_width - 80, card2_top + card2_height)], radius=12, fill=CARD_BG, outline=BORDER_COLOR, width=1)

# Bullet 1: ONF
bullet_y = card2_top + 30
# Draw a little warning icon/triangle
draw.polygon([(110, bullet_y + 22), (125, bullet_y - 2), (140, bullet_y + 22)], fill=ACCENT_RED)
draw.text((122, bullet_y + 4), "!", font=font_small, fill=BG_COLOR)

draw.text((160, bullet_y), "Des effectifs ONF en baisse constante", font=font_card_title, fill=ACCENT_RED)
text_bullet1 = "L'Office National des Forêts (ONF), chargé de surveiller les massifs et d'entretenir les accès, subit des coupes d'effectifs depuis 20 ans. Bien que quelques postes aient été récemment créés, ils restent très largement insuffisants pour compenser les suppressions historiques."
draw_wrapped_text(draw, text_bullet1, font_body_regular, TEXT_LIGHT, 160, bullet_y + 32, 940)

# Bullet 2: DFCI
bullet2_y = bullet_y + 130
draw.polygon([(110, bullet2_y + 22), (125, bullet2_y - 2), (140, bullet2_y + 22)], fill=ACCENT_ORANGE)
draw.text((122, bullet2_y + 4), "!", font=font_small, fill=BG_COLOR)

draw.text((160, bullet2_y), "Des accès impraticables pour les pompiers (DFCI)", font=font_card_title, fill=ACCENT_ORANGE)
text_bullet2 = "Conséquence directe du manque d'agents : des pistes de Défense des Forêts Contre les Incendies (DFCI) mal entretenues. Les pompiers se retrouvent parfois bloqués ou ralentis par des accès impraticables au moment crucial de l'attaque du feu."
draw_wrapped_text(draw, text_bullet2, font_body_regular, TEXT_LIGHT, 160, bullet2_y + 32, 940)

# Bullet 3: Canadair vs Prevention
bullet3_y = bullet2_y + 130
draw.polygon([(110, bullet3_y + 22), (125, bullet3_y - 2), (140, bullet3_y + 22)], fill=ACCENT_AMBER)
draw.text((122, bullet3_y + 4), "!", font=font_small, fill=BG_COLOR)

draw.text((160, bullet3_y), "Canadairs vs. Prévention : la politique du spectacle", font=font_card_title, fill=ACCENT_AMBER)
text_bullet3 = "On communique massivement sur les Canadairs, mais la prévention fait moins d'images fortes à la télévision. Pourtant, un feu maîtrisé en 30 minutes grâce à une piste bien entretenue évite d'avoir à mobiliser des moyens aériens colossaux sur un brasier de milliers d'hectares."
draw_wrapped_text(draw, text_bullet3, font_body_regular, TEXT_LIGHT, 160, bullet3_y + 32, 940)

y_offset = card2_top + card2_height + 40

# --- SECTION 3: VIGILANCE INDIVIDUELLE (ACTIONS) ---
section3_y = y_offset
# Draw Section Title
draw.rounded_rectangle([(80, section3_y), (95, section3_y + 35)], radius=3, fill=ACCENT_AMBER)
draw.text((110, section3_y + 2), "3. CITOYENS : NOTRE RESPONSABILITÉ COLLECTIVE", font=font_section_header, fill=TEXT_WHITE)

card3_top = section3_y + 60
card3_height = 420
draw.rounded_rectangle([(80, card3_top), (canvas_width - 80, card3_top + card3_height)], radius=12, fill=CARD_BG, outline=ACCENT_AMBER, width=2)

# Grid layout: 2x2 cards for actions
cell_w = 480
cell_h = 170

# Helper to draw a modern action card
def draw_action_card(cx, cy, number_text, title, desc, icon_type):
    # Draw background box
    draw.rounded_rectangle([(cx, cy), (cx + cell_w, cy + cell_h)], radius=8, fill=(35, 45, 57), outline=BORDER_COLOR, width=1)

    # Draw icon space
    icon_bg_color = (48, 62, 79)
    draw.rounded_rectangle([(cx + 15, cy + 15), (cx + 85, cy + 85)], radius=6, fill=icon_bg_color)

    # Custom vector icon rendering
    ic_center_x, ic_center_y = cx + 50, cy + 50
    if icon_type == "cigarette":
        # Draw a cigarette
        # filter
        draw.rounded_rectangle([(ic_center_x - 20, ic_center_y - 4), (ic_center_x - 8, ic_center_y + 4)], radius=1, fill=(210, 140, 60))
        # body
        draw.rectangle([(ic_center_x - 8, ic_center_y - 4), (ic_center_x + 15, ic_center_y + 4)], fill=TEXT_WHITE)
        # burning tip
        draw.rectangle([(ic_center_x + 15, ic_center_y - 4), (ic_center_x + 19, ic_center_y + 4)], fill=ACCENT_RED)
        # Red warning prohibition line
        draw.ellipse([(ic_center_x - 22, ic_center_y - 22), (ic_center_x + 22, ic_center_y + 22)], outline=ACCENT_RED, width=4)
        draw.line([(ic_center_x - 15, ic_center_y - 15), (ic_center_x + 15, ic_center_y + 15)], fill=ACCENT_RED, width=4)
    elif icon_type == "barbecue":
        # Draw a flame
        draw.polygon([
            (ic_center_x, ic_center_y - 18),
            (ic_center_x + 10, ic_center_y - 4),
            (ic_center_x + 14, ic_center_y + 14),
            (ic_center_x - 14, ic_center_y + 14),
            (ic_center_x - 10, ic_center_y - 4)
        ], fill=ACCENT_ORANGE)
        draw.polygon([
            (ic_center_x, ic_center_y - 6),
            (ic_center_x + 6, ic_center_y + 4),
            (ic_center_x + 8, ic_center_y + 14),
            (ic_center_x - 8, ic_center_y + 14),
            (ic_center_x - 6, ic_center_y + 4)
        ], fill=ACCENT_AMBER)
        # Prohibited circle
        draw.ellipse([(ic_center_x - 22, ic_center_y - 22), (ic_center_x + 22, ic_center_y + 22)], outline=ACCENT_RED, width=4)
        draw.line([(ic_center_x - 15, ic_center_y - 15), (ic_center_x + 15, ic_center_y + 15)], fill=ACCENT_RED, width=4)
    elif icon_type == "spark":
        # Warning triangle with exclamation mark and sparks
        draw.polygon([(ic_center_x, ic_center_y - 16), (ic_center_x - 18, ic_center_y + 14), (ic_center_x + 18, ic_center_y + 14)], fill=ACCENT_AMBER)
        draw.text((ic_center_x - 3, ic_center_y - 4), "!", font=font_body_bold, fill=BG_COLOR)
        # Small yellow sparks
        draw.line([(ic_center_x - 22, ic_center_y - 10), (ic_center_x - 16, ic_center_y - 6)], fill=TEXT_HIGHLIGHT, width=2)
        draw.line([(ic_center_x + 22, ic_center_y - 10), (ic_center_x + 16, ic_center_y - 6)], fill=TEXT_HIGHLIGHT, width=2)
        draw.line([(ic_center_x, ic_center_y - 24), (ic_center_x, ic_center_y - 18)], fill=TEXT_HIGHLIGHT, width=2)
    elif icon_type == "phone":
        # Draw clean emergency sign
        draw.rounded_rectangle([(ic_center_x - 22, ic_center_y - 16), (ic_center_x + 22, ic_center_y + 16)], radius=4, fill=ACCENT_RED)
        draw.text((ic_center_x - 18, ic_center_y - 12), "18", font=font_body_bold, fill=TEXT_WHITE)
        draw.text((ic_center_x - 14, ic_center_y + 1), "112", font=font_small, fill=TEXT_LIGHT)

    # Title & description
    draw.text((cx + 105, cy + 15), title, font=font_card_title, fill=TEXT_WHITE)
    draw_wrapped_text(draw, desc, font_small, TEXT_LIGHT, cx + 105, cy + 45, 360, line_spacing=4)

# Draw the 4 action cells
draw_action_card(110, card3_top + 30, "1", "PAS DE MÉGOT", "Ne jetez jamais de mégot dans la nature ou depuis la fenêtre d'une voiture. Un geste simple pour sauver des forêts.", "cigarette")
draw_action_card(canvas_width // 2 + 10, card3_top + 30, "2", "PAS DE FEU EN EXTÉRIEUR", "Aucun barbecue, feu de camp ou réchaud en période de sécheresse à proximité de zones herbeuses ou boisées.", "barbecue")
draw_action_card(110, card3_top + 220, "3", "ATTENTION AUX ÉTINCELLES", "Évitez l'usage d'outils, de tondeuses ou d'engins pouvant provoquer des étincelles en période sèche et chaude.", "spark")
draw_action_card(canvas_width // 2 + 10, card3_top + 220, "4", "ALERTE IMMÉDIATE", "Un départ de fumée ou de feu suspect ? Appelez sans attendre le 18 ou le 112. Chaque minute compte.", "phone")

y_offset = card3_top + card3_height + 45

# --- FOOTER & KEY MESSAGES ---
footer_bg_height = 140
draw.rectangle([(0, canvas_height - footer_bg_height), (canvas_width, canvas_height)], fill=(12, 15, 20))

# Message de responsabilité collective
footer_msg1 = "« L'État doit remettre des moyens humains dans la prévention structurelle,"
footer_msg2 = "et chacun de nous peut réduire le risque au quotidien. Les deux ne s'excluent pas. »"

bbox = draw.textbbox((0, 0), footer_msg1, font=font_footer_bold)
w = bbox[2] - bbox[0]
draw.text(((canvas_width - w) // 2, canvas_height - footer_bg_height + 25), footer_msg1, font=font_footer_bold, fill=TEXT_HIGHLIGHT)

bbox = draw.textbbox((0, 0), footer_msg2, font=font_footer_bold)
w = bbox[2] - bbox[0]
draw.text(((canvas_width - w) // 2, canvas_height - footer_bg_height + 52), footer_msg2, font=font_footer_bold, fill=TEXT_HIGHLIGHT)

# Hashtags
hashtags = "#Incendies #ForêtFrançaise #ONF #ChangementClimatique #Prévention #DFCI"
bbox = draw.textbbox((0, 0), hashtags, font=font_footer)
w = bbox[2] - bbox[0]
draw.text(((canvas_width - w) // 2, canvas_height - footer_bg_height + 95), hashtags, font=font_footer, fill=TEXT_MUTED)

# Save image
output_filename = "incendies_prevention_2026.png"
img.save(output_filename, "PNG")
print(f"Infographic successfully generated: {output_filename}")
