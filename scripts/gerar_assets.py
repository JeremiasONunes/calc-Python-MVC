"""Script para gerar as imagens dos botões da calculadora."""
from PIL import Image, ImageDraw, ImageFont
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUTPUT_DIR, exist_ok=True)

BUTTONS = [
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
    "+", "-", "*", "/", "(", ")", ".", "=", "C", "←"
]

COLORS = {
    "=":  ("#FF6B35", "#FF8C5A"),
    "C":  ("#E74C3C", "#FF6B6B"),
    "←": ("#E74C3C", "#FF6B6B"),
    "+":  ("#3498DB", "#5DADE2"),
    "-":  ("#3498DB", "#5DADE2"),
    "*":  ("#3498DB", "#5DADE2"),
    "/":  ("#3498DB", "#5DADE2"),
    "(":  ("#9B59B6", "#BB8FCE"),
    ")":  ("#9B59B6", "#BB8FCE"),
}
DEFAULT_COLOR = ("#2C3E50", "#3D5166")

SIZE = (80, 70)
RADIUS = 14


def rounded_rect(draw, xy, radius, fill, outline=None):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill)


def make_button(label):
    bg, hover = COLORS.get(label, DEFAULT_COLOR)
    img = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    rounded_rect(draw, [2, 2, SIZE[0]-3, SIZE[1]-3], RADIUS, bg)

    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), label, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (SIZE[0] - tw) // 2
    ty = (SIZE[1] - th) // 2 - 2
    draw.text((tx, ty), label, fill="white", font=font)

    name = label.replace("/", "div").replace("*", "mul").replace(
        "+", "plus").replace("-", "minus").replace(
        "(", "lpar").replace(")", "rpar").replace(
        ".", "dot").replace("=", "equal").replace("←", "back")
    img.save(os.path.join(OUTPUT_DIR, f"btn_{name}.png"))


for btn in BUTTONS:
    make_button(btn)

print("Assets gerados com sucesso!")
