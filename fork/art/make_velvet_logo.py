"""Generates Velvet logo pieces programmatically - a stylized 'V' with marker look."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CANVAS = 1000
CENTER = CANVAS // 2

# Velvet palette
VELVET_GREEN = (47, 204, 55)      # #2FCC37 - primary green
VELVET_GREEN_DARK = (31, 181, 42)  # #1FB52A - dark green
VELVET_GREEN_LIGHT = (95, 224, 76) # #5FE04C - light green
VELVET_GOLD = (242, 193, 78)       # #F2C14E - gold
VELVET_RED = (232, 33, 63)         # #E8213F - crown red
VELVET_BG = (16, 38, 21)           # #102615 - dark green bg

def draw_marker_stroke(draw, points, color, thickness, roughness=1.5):
    """Draw a wobbly marker stroke."""
    if len(points) < 2:
        return

    # Add some wobble to the path
    wobbly_points = []
    for i, (x, y) in enumerate(points):
        if i == 0 or i == len(points) - 1:
            wobbly_points.append((x, y))
        else:
            # Add small random offset
            jitter = roughness * np.random.uniform(-1, 1)
            wobbly_points.append((x + jitter, y + jitter))

    # Draw with rounded caps and joins
    for i in range(len(wobbly_points) - 1):
        draw.line([wobbly_points[i], wobbly_points[i+1]], fill=color, width=thickness, joint="curve")

def create_velvet_body():
    """Create the Velvet body - stylized 'V' with marker sweeps."""
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # The 'V' shape - two diagonal strokes meeting at bottom
    # Left stroke: top-left to center-bottom
    left_points = []
    for t in np.linspace(0, 1, 20):
        x = 200 + t * (CENTER - 200)
        y = 150 + t * (700 - 150)
        left_points.append((x, y))

    # Right stroke: top-right to center-bottom
    right_points = []
    for t in np.linspace(0, 1, 20):
        x = 800 - t * (800 - CENTER)
        y = 150 + t * (700 - 150)
        right_points.append((x, y))

    # Draw marker sweeps - multiple passes for thickness variation
    for thickness, alpha in [(80, 0.3), (60, 0.5), (40, 0.7), (25, 1.0)]:
        color = (*VELVET_GREEN, int(255 * alpha))
        draw_marker_stroke(draw, left_points, color, thickness, roughness=2.0)
        draw_marker_stroke(draw, right_points, color, thickness, roughness=2.0)

    # Add cross-stroke at top connecting the V
    cross_points = [(250, 180), (750, 180)]
    for thickness, alpha in [(50, 0.4), (30, 0.8), (18, 1.0)]:
        color = (*VELVET_GREEN_LIGHT, int(255 * alpha))
        draw_marker_stroke(draw, cross_points, color, thickness, roughness=1.5)

    # Add some decorative swirls/accents
    for angle in [0.3, 0.8, 1.3]:
        spiral_points = []
        for t in np.linspace(0, 1, 30):
            r = 50 + t * 100
            x = CENTER + r * np.cos(angle * 4 + t * 4)
            y = 400 + r * np.sin(angle * 4 + t * 4)
            spiral_points.append((x, y))
        for thickness, alpha in [(20, 0.3), (12, 0.6)]:
            color = (*VELVET_GOLD, int(255 * alpha))
            draw_marker_stroke(draw, spiral_points, color, thickness, roughness=2.5)

    return img

def create_velvet_crown():
    """Create the Velvet crown - more ornate with gold/red accents."""
    img = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Crown base position
    cx = CENTER
    cy = 180
    width = 320
    height = 160

    # Crown base band (gold)
    base_points = [
        (cx - width//2, cy + height//2),
        (cx - width//2, cy + height//2 - 20),
        (cx + width//2, cy + height//2 - 20),
        (cx + width//2, cy + height//2),
    ]
    draw.polygon(base_points, fill=VELVET_GOLD + (255,))

    # Crown points - 5 points
    num_points = 5
    point_width = width / (num_points - 1)

    for i in range(num_points):
        px = cx - width//2 + i * point_width

        # Alternate tall and short points
        if i % 2 == 0:
            # Tall point with gold body and red tip
            point_pts = [
                (px - 25, cy + height//2 - 20),
                (px, cy - height//2),
                (px + 25, cy + height//2 - 20),
            ]
            draw.polygon(point_pts, fill=VELVET_GOLD + (255,))
            # Red tip
            tip_pts = [
                (px - 8, cy - height//2 + 15),
                (px, cy - height//2),
                (px + 8, cy - height//2 + 15),
            ]
            draw.polygon(tip_pts, fill=VELVET_RED + (255,))
        else:
            # Short point
            point_pts = [
                (px - 20, cy + height//2 - 20),
                (px, cy - height//3),
                (px + 20, cy + height//2 - 20),
            ]
            draw.polygon(point_pts, fill=VELVET_GOLD + (255,))

    # Add jewels on crown
    for i in range(num_points):
        px = cx - width//2 + i * point_width
        if i % 2 == 0:
            # Red jewel on tall points
            draw.ellipse([px - 10, cy - height//2 + 30, px + 10, cy - height//2 + 50],
                        fill=VELVET_RED + (255,))
        else:
            # Green jewel on short points
            draw.ellipse([px - 8, cy - height//3 + 20, px + 8, cy - height//3 + 36],
                        fill=VELVET_GREEN + (255,))

    # Add marker-style outline to crown
    for thickness, alpha in [(8, 0.6), (4, 1.0)]:
        color = (*VELVET_GREEN_DARK, int(255 * alpha))
        # Outline base
        draw.line([base_points[0], base_points[1]], fill=color, width=thickness)
        draw.line([base_points[1], base_points[2]], fill=color, width=thickness)
        draw.line([base_points[2], base_points[3]], fill=color, width=thickness)
        draw.line([base_points[3], base_points[0]], fill=color, width=thickness)
        # Outline points
        for i in range(num_points):
            px = cx - width//2 + i * point_width
            if i % 2 == 0:
                draw.line([(px - 25, cy + height//2 - 20), (px, cy - height//2)], fill=color, width=thickness)
                draw.line([(px, cy - height//2), (px + 25, cy + height//2 - 20)], fill=color, width=thickness)
            else:
                draw.line([(px - 20, cy + height//2 - 20), (px, cy - height//3)], fill=color, width=thickness)
                draw.line([(px, cy - height//3), (px + 20, cy + height//2 - 20)], fill=color, width=thickness)

    return img

def create_logo_image():
    """Create the full logo (body + crown combined)."""
    body = create_velvet_body()
    crown = create_velvet_crown()

    # Combine
    full = Image.alpha_composite(body, crown)
    return full

def main():
    out_dir = r"C:\Users\Francesco\Documents\Progetto predefinito\PSYstrap-clean\Bloxstrap\Resources\BootstrapperStyles\Velvet"

    print("Generating Velvet logo...")

    # Create body
    body = create_velvet_body()
    body.save(f"{out_dir}/SketchBody.png", optimize=True)
    print(f"Saved SketchBody.png")

    # Create crown
    crown = create_velvet_crown()
    crown.save(f"{out_dir}/SketchCrown.png", optimize=True)
    print(f"Saved SketchCrown.png")

    # Create combined logo (for the launch menu)
    full = create_logo_image()
    # Scale down to 500x500 for the logo image used in launch menu
    logo = full.resize((500, 500), Image.LANCZOS)
    logo.save(f"{out_dir}/Logo.png", optimize=True)
    print(f"Saved Logo.png")

    print("Done!")

if __name__ == "__main__":
    main()