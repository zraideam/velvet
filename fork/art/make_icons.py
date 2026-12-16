"""Generates 10 distinct Velvet icon options."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CANVAS = 256  # Standard icon size
OUT_DIR = r"C:\Users\Francesco\Documents\Progetto predefinito\PSYstrap-clean\Bloxstrap\Resources\Icons"

# Velvet 2.0 palette
AMETHYST = (168, 85, 247)
AMETHYST_DARK = (126, 34, 206)
CYAN = (6, 182, 212)
CYAN_LIGHT = (103, 232, 249)
MAGENTA = (244, 63, 94)
GOLD = (251, 191, 36)
BG_DARK = (15, 15, 26)

def save_icon(name, img):
    """Save icon as .ico with multiple sizes."""
    sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    ico_path = f"{OUT_DIR}/{name}.ico"
    img.save(ico_path, sizes=sizes)
    # Also save PNG for preview
    img.save(f"{OUT_DIR}/{name}.png")
    print(f"Saved {name}.ico + .png")

def draw_v_shape(draw, center_x, center_y, size, color, thickness):
    """Draw a stylized V shape."""
    left_points = []
    right_points = []
    for t in np.linspace(0, 1, 20):
        # Left stroke
        x = center_x - size + t * size
        y = center_y - size + t * size * 2
        left_points.append((x, y))
        # Right stroke
        x = center_x + size - t * size
        y = center_y - size + t * size * 2
        right_points.append((x, y))

    for pts in [left_points, right_points]:
        for i in range(len(pts) - 1):
            draw.line([pts[i], pts[i+1]], fill=color, width=thickness, joint="curve")

# ========== ICON 1: Classic V with cyan glow ==========
def make_icon1():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Outer glow
    for r, a in [(80, 30), (60, 60), (40, 100)]:
        draw.ellipse([128-r, 128-r, 128+r, 128+r], fill=CYAN + (a,))

    # V shape
    draw_v_shape(draw, 128, 140, 70, AMETHYST, 14)
    draw_v_shape(draw, 128, 140, 65, CYAN, 6)

    # Crown accent
    crown_y = 70
    for i in range(5):
        x = 128 - 40 + i * 20
        h = 20 if i % 2 == 0 else 12
        draw.polygon([(x-8, crown_y+h), (x, crown_y), (x+8, crown_y+h)], fill=GOLD)

    return img

# ========== ICON 2: Cyberpunk hexagon ==========
def make_icon2():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Hexagon background
    hex_points = []
    for i in range(6):
        angle = np.pi/2 + i * np.pi/3
        x = 128 + 90 * np.cos(angle)
        y = 128 + 90 * np.sin(angle)
        hex_points.append((x, y))

    # Glow layers
    for i, (w, a) in enumerate([(120, 20), (100, 40), (90, 80)]):
        pts = []
        for j in range(6):
            angle = np.pi/2 + j * np.pi/3
            x = 128 + w * np.cos(angle)
            y = 128 + w * np.sin(angle)
            pts.append((x, y))
        draw.polygon(pts, outline=CYAN + (a,), width=4)

    draw.polygon(hex_points, fill=AMETHYST_DARK + (200,), outline=CYAN, width=3)

    # V inside
    draw_v_shape(draw, 128, 135, 50, CYAN_LIGHT, 10)

    # Circuit lines
    for i in range(3):
        angle = np.pi/2 + i * 2*np.pi/3
        x1 = 128 + 40 * np.cos(angle)
        y1 = 128 + 40 * np.sin(angle)
        x2 = 128 + 85 * np.cos(angle)
        y2 = 128 + 85 * np.sin(angle)
        draw.line([(x1, y1), (x2, y2)], fill=CYAN, width=2)

    return img

# ========== ICON 3: Neon split V ==========
def make_icon3():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Two V halves - left amethyst, right cyan
    # Left half
    left_pts = [(128, 200), (60, 70), (128, 140)]
    right_pts = [(128, 200), (196, 70), (128, 140)]

    for pts, color in [(left_pts, AMETHYST), (right_pts, CYAN)]:
        # Thick base
        draw.polygon(pts, fill=color + (180,))
        # Inner glow
        inner = [(128, 185), (128 - (128-pts[1][0])*0.7, pts[1][1]+40), (128, 150)] if pts==left_pts else \
                [(128, 185), (128 + (pts[2][0]-128)*0.7, pts[2][1]+40), (128, 150)]
        draw.polygon(inner, fill=tuple(min(c+60, 255) for c in color) + (255,))

    # Center line
    draw.line([(128, 70), (128, 200)], fill=MAGENTA, width=3)

    # Particles
    import random
    colors = [AMETHYST, CYAN, MAGENTA, GOLD]
    for _ in range(20):
        x = random.uniform(50, 206)
        y = random.uniform(70, 200)
        c = random.choice(colors)
        draw.ellipse([x-2, y-2, x+2, y+2], fill=c + (200,))

    return img

# ========== ICON 4: Gradient orb with V ==========
def make_icon4():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Gradient orb - radial, only within radius 95 (leaves transparent corners)
    for r in range(95, 0, -1):
        ratio = r / 95
        r_col = int(AMETHYST[0] * (1-ratio) + CYAN[0] * ratio)
        g_col = int(AMETHYST[1] * (1-ratio) + CYAN[1] * ratio)
        b_col = int(AMETHYST[2] * (1-ratio) + CYAN[2] * ratio)
        a = int(255 * (1 - ratio*0.2))
        draw.ellipse([128-r, 128-r, 128+r, 128+r], fill=(r_col, g_col, b_col, a))

    # V cutout (transparent) - multiply alpha instead of replacing
    cut_pts = [(128, 195), (55, 75), (128, 135), (201, 75)]
    mask = Image.new("L", (CANVAS, CANVAS), 255)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.polygon(cut_pts, fill=0)

    # Multiply existing alpha with mask (preserves orb transparency)
    current_alpha = img.getchannel('A')
    new_alpha = Image.eval(current_alpha, lambda v: v * mask.getpixel((0,0)) // 255)  # wrong approach

    # Better: use ImageChops.multiply
    from PIL import ImageChops
    mask_img = mask.convert('L')
    new_alpha = ImageChops.multiply(current_alpha, mask_img)
    img.putalpha(new_alpha)

    # Re-add subtle V outline in white
    draw_v_shape(draw, 128, 135, 65, (255,255,255,180), 2)

    return img

# ========== ICON 5: Pixel art style ==========
def make_icon5():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 16x16 pixel art scaled up
    pixel_size = 16
    grid = [
        "........VV........",
        ".......V..V.......",
        "......V....V......",
        ".....V......V.....",
        "....V........V....",
        "...V..........V...",
        "..V............V..",
        ".V..............V.",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
        "VVVVVVVVVVVVVVVVVV",
    ]

    colors = {
        'V': [AMETHYST, CYAN, MAGENTA, GOLD, AMETHYST_DARK, CYAN_LIGHT],
        '.': None
    }

    for row_idx, row in enumerate(grid):
        for col_idx, ch in enumerate(row):
            if ch == 'V':
                color = colors['V'][(row_idx + col_idx) % len(colors['V'])]
                x = 48 + col_idx * pixel_size
                y = 48 + row_idx * pixel_size
                draw.rectangle([x, y, x+pixel_size, y+pixel_size], fill=color + (255,))

    # Scanlines
    for y in range(48, 48 + 16*pixel_size, 32):
        draw.line([(48, y), (48+16*pixel_size, y)], fill=(0,0,0,80), width=1)

    return img

# ========== ICON 6: Minimalist line art ==========
def make_icon6():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Clean single-line V with gradient
    pts = []
    for t in np.linspace(0, 1, 50):
        x = 128 - 80 + t * 160
        y = 60 + abs(t - 0.5) * 140
        pts.append((x, y))

    # Draw with gradient
    for i in range(len(pts) - 1):
        ratio = i / (len(pts) - 1)
        r = int(AMETHYST[0] * (1-ratio) + CYAN[0] * ratio)
        g = int(AMETHYST[1] * (1-ratio) + CYAN[1] * ratio)
        b = int(AMETHYST[2] * (1-ratio) + CYAN[2] * ratio)
        draw.line([pts[i], pts[i+1]], fill=(r, g, b, 255), width=6, joint="curve")

    # Small crown at top
    draw.polygon([(118, 60), (128, 40), (138, 60)], fill=GOLD)
    draw.polygon([(108, 60), (118, 48), (128, 60)], fill=GOLD)
    draw.polygon([(138, 60), (148, 48), (158, 60)], fill=GOLD)

    return img

# ========== ICON 7: Glass/morphism ==========
def make_icon7():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Rounded rectangle glass panel
    panel = [(40, 50), (216, 206)]

    # Background blur simulation
    draw.rounded_rectangle(panel, radius=24, fill=(30, 30, 50, 180), outline=CYAN + (100,), width=2)

    # Inner highlight
    draw.rounded_rectangle([44, 54, 212, 120], radius=20, fill=(255, 255, 255, 20))

    # V shape with glass effect
    # Outer
    draw_v_shape(draw, 128, 150, 65, (200, 180, 255, 120), 10)
    # Inner bright
    draw_v_shape(draw, 128, 148, 60, (255, 255, 255, 180), 4)
    # Accent line
    draw_v_shape(draw, 128, 150, 65, CYAN + (200,), 2)

    return img

# ========== ICON 8: Abstract geometric ==========
def make_icon8():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Three triangles forming a V
    triangles = [
        # Left large
        [(60, 180), (128, 80), (100, 160)],
        # Right large
        [(196, 180), (128, 80), (156, 160)],
        # Center inverted (negative space)
        [(110, 160), (128, 100), (146, 160)],
    ]

    colors = [AMETHYST + (220,), CYAN + (220,), BG_DARK + (255,)]

    for tri, color in zip(triangles, colors):
        draw.polygon(tri, fill=color)

    # Decorative circles at vertices
    vertices = [(60, 180), (196, 180), (128, 80)]
    for v, c in zip(vertices, [AMETHYST, CYAN, MAGENTA]):
        draw.ellipse([v[0]-10, v[1]-10, v[0]+10, v[1]+10], fill=c)
        draw.ellipse([v[0]-6, v[1]-6, v[0]+6, v[1]+6], fill=BG_DARK)

    return img

# ========== ICON 9: Animated ribbon ==========
def make_icon9():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Ribbon strips forming V
    for strip in range(5):
        offset = (strip - 2) * 8
        # Left ribbon
        left_pts = []
        for t in np.linspace(0, 1, 20):
            x = 60 + t * 68 + np.sin(t * 4) * 8
            y = 180 - t * 100 + offset
            left_pts.append((x, y))
        # Right ribbon
        right_pts = []
        for t in np.linspace(0, 1, 20):
            x = 196 - t * 68 + np.sin(t * 4) * 8
            y = 180 - t * 100 + offset
            right_pts.append((x, y))

        color = [AMETHYST, CYAN, MAGENTA, GOLD, AMETHYST_DARK][strip]
        alpha = 200 - strip * 30

        for pts in [left_pts, right_pts]:
            for i in range(len(pts) - 1):
                draw.line([pts[i], pts[i+1]], fill=color + (alpha,), width=6, joint="curve")

    # Center sparkle
    for r, a in [(20, 100), (12, 180), (6, 255)]:
        draw.ellipse([128-r, 90-r, 128+r, 90+r], fill=CYAN_LIGHT + (a,))

    return img

# ========== ICON 10: Velvet 1.0 homage but with 2.0 colors ==========
def make_icon10():
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Similar to original Velvet logo but with new palette
    # Body (marker strokes)
    for thickness, alpha in [(24, 60), (18, 120), (12, 200), (8, 255)]:
        draw_v_shape(draw, 128, 150, 70, AMETHYST + (alpha,), thickness)

    # Crown - cyan instead of gold
    crown_base = 60
    draw.polygon([
        (80, crown_base+30), (80, crown_base+10),
        (100, crown_base+10), (108, crown_base-15), (116, crown_base+10),
        (124, crown_base+10), (124, crown_base+30),
        (132, crown_base+30), (132, crown_base+10),
        (140, crown_base+10), (148, crown_base-15), (156, crown_base+10),
        (164, crown_base+10), (164, crown_base+30),
        (176, crown_base+30), (176, crown_base+10),
        (196, crown_base+10)
    ], fill=CYAN + (220,))

    # Crown jewels
    for x in [94, 128, 162]:
        draw.ellipse([x-6, crown_base-5, x+6, crown_base+7], fill=MAGENTA)

    # Sparkles
    CYAN_LIGHT = (103, 232, 249)
    AMETHYST_LIGHT = (216, 180, 254)
    for (x, y), c in [((80, 100), CYAN_LIGHT), ((196, 100), AMETHYST_LIGHT), ((128, 60), GOLD)]:
        for r, a in [(10, 100), (6, 200)]:
            draw.ellipse([x-r, y-r, x+r, y+r], fill=c + (a,))

    return img


if __name__ == "__main__":
    import os
    os.makedirs(OUT_DIR, exist_ok=True)

    icons = [
        ("velvet_icon_01_classic", make_icon1),
        ("velvet_icon_02_cyberpunk_hex", make_icon2),
        ("velvet_icon_03_neon_split", make_icon3),
        ("velvet_icon_04_gradient_orb", make_icon4),
        ("velvet_icon_05_pixel_art", make_icon5),
        ("velvet_icon_06_minimal_line", make_icon6),
        ("velvet_icon_07_glassmorphism", make_icon7),
        ("velvet_icon_08_geometric", make_icon8),
        ("velvet_icon_09_ribbon", make_icon9),
        ("velvet_icon_10_homage", make_icon10),
    ]

    for name, fn in icons:
        try:
            save_icon(name, fn())
        except Exception as e:
            print(f"Error making {name}: {e}")

    print("\nAll 10 icons generated!")