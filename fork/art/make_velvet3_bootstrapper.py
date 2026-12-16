"""Generates Velvet 3.0 bootstrapper assets matching icon 04_gradient_orb aesthetic."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CANVAS = 1000  # Source art size (will be scaled to 500x500 in XAML)

# Velvet 3.0 palette
AMETHYST = (168, 85, 247)
AMETHYST_DARK = (126, 34, 206)
AMETHYST_LIGHT = (216, 180, 254)
CYAN = (6, 182, 212)
CYAN_LIGHT = (103, 232, 249)
CYAN_GLOW = (34, 211, 238)
MAGENTA = (244, 63, 94)
MAGENTA_LIGHT = (251, 113, 133)
GOLD = (251, 191, 36)
WHITE = (250, 250, 250)
BG_DEEP = (10, 10, 18)

def draw_radial_orb(draw, center_x, center_y, radius):
    """Draw the radial gradient orb (amethyst center -> cyan edge)."""
    for r in range(radius, 0, -1):
        ratio = r / radius
        # Color interpolation: amethyst -> cyan
        r_col = int(AMETHYST[0] * (1-ratio) + CYAN[0] * ratio)
        g_col = int(AMETHYST[1] * (1-ratio) + CYAN[1] * ratio)
        b_col = int(AMETHYST[2] * (1-ratio) + CYAN[2] * ratio)
        a = int(255 * (1 - ratio*0.15))
        draw.ellipse([center_x-r, center_y-r, center_x+r, center_y+r], fill=(r_col, g_col, b_col, a))

def draw_v_cutout(draw, center_x, center_y, size, color, alpha):
    """Draw V shape as cutout (multiply alpha)."""
    # We'll handle this via mask separately
    pass

def create_sketch_body():
    """Create the main orb body with V cutout - matches icon 04."""
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = CANVAS // 2, CANVAS // 2
    orb_radius = 420

    # Draw radial gradient orb
    draw_radial_orb(draw, cx, cy, orb_radius)

    # Create V cutout mask
    v_points = [
        (cx, cy + 380),      # bottom tip
        (cx - 220, cy - 180), # left top
        (cx, cy - 60),       # center notch
        (cx + 220, cy - 180), # right top
    ]

    # Apply V cutout by multiplying alpha
    mask = Image.new("L", (CANVAS, CANVAS), 255)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.polygon(v_points, fill=0)

    # Feather the cutout edges slightly
    mask = mask.filter(ImageFilter.GaussianBlur(radius=2))

    # Multiply existing alpha with mask
    from PIL import ImageChops
    current_alpha = img.getchannel('A')
    new_alpha = ImageChops.multiply(current_alpha, mask)
    img.putalpha(new_alpha)

    # Add subtle inner glow on V edges
    # Left edge
    for i in range(5):
        offset = i * 1.5
        edge_pts = [(cx - 220 + offset, cy - 180), (cx + offset, cy + 380)]
        draw.line(edge_pts, fill=CYAN_GLOW + (60 - i*10,), width=2)
    # Right edge
    for i in range(5):
        offset = i * 1.5
        edge_pts = [(cx + 220 - offset, cy - 180), (cx - offset, cy + 380)]
        draw.line(edge_pts, fill=CYAN_GLOW + (60 - i*10,), width=2)
    # Center notch
    for i in range(3):
        offset = i * 1.5
        draw.line([(cx - offset, cy - 60), (cx + offset, cy - 60)], fill=CYAN_GLOW + (80 - i*20,), width=2)

    return img

def create_sketch_crown():
    """Create a crown that matches the gradient orb aesthetic - cyan/gold magenta accents."""
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = CANVAS // 2, 180  # Crown sits at top of orb
    width = 380
    height = 160

    # Crown base band - glassmorphism
    base_y = cy + height // 2
    # Outer glow
    for r, a in [(25, 40), (18, 80), (12, 150)]:
        draw.rounded_rectangle(
            [cx - width//2 - r, base_y - 15 - r, cx + width//2 + r, base_y + 15 + r],
            radius=15, fill=CYAN + (a,)
        )
    # Base band
    draw.rounded_rectangle(
        [cx - width//2, base_y - 15, cx + width//2, base_y + 15],
        radius=12, fill=(20, 20, 40, 200), outline=CYAN + (180,), width=2
    )
    # Inner highlight
    draw.rounded_rectangle(
        [cx - width//2 + 4, base_y - 11, cx + width//2 - 4, base_y + 3],
        radius=8, fill=(255, 255, 255, 30)
    )

    # Crown points - 5 points alternating tall/short
    num_points = 5
    point_width = width / (num_points - 1)

    for i in range(num_points):
        px = cx - width//2 + i * point_width

        if i % 2 == 0:
            # Tall point - cyan with magenta tip
            tip_y = cy - height//2
            base_y_pt = base_y - 15

            # Point body
            pts = [
                (px - 28, base_y_pt),
                (px, tip_y),
                (px + 28, base_y_pt),
            ]
            draw.polygon(pts, fill=(30, 30, 60, 220), outline=CYAN + (200,), width=2)

            # Inner glow
            inner_pts = [
                (px - 18, base_y_pt + 6),
                (px, tip_y + 25),
                (px + 18, base_y_pt + 6),
            ]
            draw.polygon(inner_pts, fill=CYAN_LIGHT + (60,))

            # Magenta tip
            tip_pts = [
                (px - 10, tip_y + 15),
                (px, tip_y),
                (px + 10, tip_y + 15),
            ]
            draw.polygon(tip_pts, fill=MAGENTA + (255,))

            # Gold jewel on tall points
            draw.ellipse([px - 12, tip_y + 30, px + 12, tip_y + 54], fill=GOLD + (255,))
            draw.ellipse([px - 8, tip_y + 34, px + 8, tip_y + 50], fill=(255, 255, 200, 200))

        else:
            # Short point - amethyst
            tip_y = cy - height//3
            base_y_pt = base_y - 15

            pts = [
                (px - 22, base_y_pt),
                (px, tip_y),
                (px + 22, base_y_pt),
            ]
            draw.polygon(pts, fill=(40, 20, 70, 220), outline=AMETHYST + (200,), width=2)

            # Inner glow
            inner_pts = [
                (px - 14, base_y_pt + 6),
                (px, tip_y + 20),
                (px + 14, base_y_pt + 6),
            ]
            draw.polygon(inner_pts, fill=AMETHYST_LIGHT + (60,))

            # Cyan jewel on short points
            draw.ellipse([px - 10, tip_y + 25, px + 10, tip_y + 45], fill=CYAN + (255,))
            draw.ellipse([px - 6, tip_y + 29, px + 6, tip_y + 41], fill=CYAN_LIGHT + (200,))

    # Particles/sparkles around crown
    import random
    random.seed(42)
    for _ in range(12):
        x = random.uniform(cx - width//2 - 30, cx + width//2 + 30)
        y = random.uniform(cy - height//2 - 20, base_y + 20)
        c = random.choice([CYAN_GLOW, MAGENTA_LIGHT, GOLD, AMETHYST_LIGHT])
        size = random.uniform(3, 8)
        draw.ellipse([x-size, y-size, x+size, y+size], fill=c + (random.randint(100, 200),))

    return img

def main():
    out_dir = r"C:\Users\Francesco\Documents\Progetto predefinito\PSYstrap-clean\Bloxstrap\Resources\BootstrapperStyles\Velvet"

    print("Generating Velvet 3.0 bootstrapper assets...")

    body = create_sketch_body()
    body.save(f"{out_dir}/SketchBody.png", optimize=True)
    print(f"Saved SketchBody.png")

    crown = create_sketch_crown()
    crown.save(f"{out_dir}/SketchCrown.png", optimize=True)
    print(f"Saved SketchCrown.png")

    # Also create Logo.png for launch menu (500x500 combined)
    combined = Image.alpha_composite(body.resize((500, 500), Image.LANCZOS),
                                     crown.resize((500, 500), Image.LANCZOS))
    combined.save(f"{out_dir}/Logo.png", optimize=True)
    print(f"Saved Logo.png")

    print("Done!")

if __name__ == "__main__":
    main()