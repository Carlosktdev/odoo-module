"""
Run this script once to generate icon.png and banner.png.
Requires Pillow: pip install Pillow
"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.join(os.path.dirname(__file__), 'static', 'description')


def make_icon(path, size=128):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background circle
    draw.ellipse([4, 4, size - 4, size - 4], fill='#017e84')

    # Three traffic light dots
    cx = size // 2
    r = size // 10
    positions = [
        (cx, size // 4,      '#dc3545'),   # red   (top)
        (cx, size // 2,      '#ffc107'),   # yellow (middle)
        (cx, 3 * size // 4,  '#28a745'),   # green  (bottom)
    ]
    for x, y, color in positions:
        draw.ellipse([x - r, y - r, x + r, y + r], fill=color)

    img.save(path)
    print(f'Icon saved: {path}')


def make_banner(path, w=1200, h=630):
    img = Image.new('RGB', (w, h), '#017e84')
    draw = ImageDraw.Draw(img)

    # Subtle grid lines
    for x in range(0, w, 60):
        draw.line([(x, 0), (x, h)], fill='#016e74', width=1)
    for y in range(0, h, 60):
        draw.line([(0, y), (w, y)], fill='#016e74', width=1)

    # Title text (plain text, no external font needed)
    draw.rectangle([80, h // 2 - 100, w - 80, h // 2 + 120], fill='#ffffff', outline='#ccc', width=2)
    draw.text((w // 2, h // 2 - 60), 'Quotation Traffic Light', fill='#017e84', anchor='mm')
    draw.text((w // 2, h // 2),      'Color-code quotations by expiry date', fill='#555', anchor='mm')

    # Three colored circles
    colors = ['#dc3545', '#ffc107', '#28a745']
    labels = ['Expired / Urgent', 'Expiring Soon', 'Valid']
    cx_start = w // 2 - 160
    cy = h // 2 + 70
    r = 18
    for i, (color, label) in enumerate(zip(colors, labels)):
        cx = cx_start + i * 160
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
        draw.text((cx, cy + r + 12), label, fill='#333', anchor='mt')

    img.save(path)
    print(f'Banner saved: {path}')


if __name__ == '__main__':
    make_icon(os.path.join(OUT, 'icon.png'))
    make_banner(os.path.join(OUT, 'banner.png'))
    print('Done. Remember to replace these with professional-quality images before publishing.')
