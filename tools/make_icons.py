from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "android" / "app" / "src" / "main" / "res"
PREVIEW_DIR = ROOT / "preview"
PREVIEW_DIR.mkdir(exist_ok=True)

# Dumbbell geometry in a 108x108 design space (centre 54,54).
BARS = [
    ((42, 54), (66, 54), 5.0),   # handle
    ((40, 45), (40, 63), 5.0),   # inner plates
    ((68, 45), (68, 63), 5.0),
    ((30, 38), (30, 70), 6.0),   # outer plates
    ((78, 38), (78, 70), 6.0),
]
WHITE = (255, 250, 244, 255)


def orange_gradient(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x / max(w - 1, 1)) * 0.38 + (y / max(h - 1, 1)) * 0.62
    stops = [
        (0.0, np.array([255, 143, 63], dtype=np.float32)),
        (0.5, np.array([255, 90, 31], dtype=np.float32)),
        (1.0, np.array([230, 68, 14], dtype=np.float32)),
    ]
    out = np.zeros((h, w, 3), dtype=np.float32)
    out[:] = stops[0][1]
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        m = (t >= t0) & (t <= t1)
        a = ((t - t0) / (t1 - t0))[..., None]
        part = c0[None, None, :] * (1 - a) + c1[None, None, :] * a
        out = np.where(m[..., None], part, out)
    # soft glow in the upper-left, to make the orange feel lit rather than flat
    glow = np.exp(-(((x / max(w - 1, 1) - 0.28) ** 2 + (y / max(h - 1, 1) - 0.2) ** 2) / 0.085))
    out += glow[..., None] * np.array([26, 26, 15], dtype=np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def gold_gradient(w, h):
    """Fixed high-saturation white-gold launcher background (does not follow app themes)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x / max(w - 1, 1)) * 0.38 + (y / max(h - 1, 1)) * 0.62
    stops = [
        (0.0, np.array([255, 249, 220], dtype=np.float32)),
        (0.42, np.array([255, 216, 58], dtype=np.float32)),
        (0.72, np.array([255, 201, 0], dtype=np.float32)),
        (1.0, np.array([255, 176, 0], dtype=np.float32)),
    ]
    out = np.zeros((h, w, 3), dtype=np.float32)
    out[:] = stops[0][1]
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        m = (t >= t0) & (t <= t1)
        a = ((t - t0) / (t1 - t0))[..., None]
        part = c0[None, None, :] * (1 - a) + c1[None, None, :] * a
        out = np.where(m[..., None], part, out)
    glow = np.exp(-(((x / max(w - 1, 1) - 0.28) ** 2 + (y / max(h - 1, 1) - 0.2) ** 2) / 0.085))
    out += glow[..., None] * np.array([10, 9, 3], dtype=np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")

def draw_dumbbell(draw, cx, cy, scale, colour=WHITE):
    """Draw rounded-cap strokes. scale = one design unit in pixels."""
    for (u1, v1), (u2, v2), stroke in BARS:
        x1, y1 = cx + (u1 - 54) * scale, cy + (v1 - 54) * scale
        x2, y2 = cx + (u2 - 54) * scale, cy + (v2 - 54) * scale
        width = max(1, stroke * scale)
        draw.line([(x1, y1), (x2, y2)], fill=colour, width=int(round(width)))
        r = width / 2
        for px, py in ((x1, y1), (x2, y2)):
            draw.ellipse([px - r, py - r, px + r, py + r], fill=colour)


def render_icon(size, shape="roundrect", ss=4, with_background=True, radius_ratio=0.22):
    W = size * ss
    if with_background:
        bg = gold_gradient(W, W).convert("RGBA")
    else:
        bg = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    draw = ImageDraw.Draw(bg)
    draw_dumbbell(draw, W / 2, W / 2, W / 108)
    if not with_background:
        return bg.resize((size, size), Image.LANCZOS)
    if shape == "round":
        mask = Image.new("L", (W, W), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, W - 1, W - 1], fill=255)
    elif shape == "roundrect":
        mask = Image.new("L", (W, W), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, W - 1], radius=W * radius_ratio, fill=255)
    else:
        mask = Image.new("L", (W, W), 255)
    out = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    out.paste(bg, (0, 0), mask)
    return out.resize((size, size), Image.LANCZOS)


def render_splash(w, h, ss=2):
    W, H = w * ss, h * ss
    bg = orange_gradient(W, H).convert("RGBA")
    draw = ImageDraw.Draw(bg)
    scale = min(W, H) * 0.62 / 108
    draw_dumbbell(draw, W / 2, H / 2, scale)
    return bg.convert("RGB").resize((w, h), Image.LANCZOS)


def main():
    densities = {"mdpi": 1.0, "hdpi": 1.5, "xhdpi": 2.0, "xxhdpi": 3.0, "xxxhdpi": 4.0}

    for density, factor in densities.items():
        folder = RES / f"mipmap-{density}"
        folder.mkdir(parents=True, exist_ok=True)
        legacy_size = int(48 * factor)
        fg_size = int(108 * factor)
        # legacy + round launcher icons (kept for resource completeness; API 26+ uses adaptive XML)
        render_icon(legacy_size, "roundrect").save(folder / "ic_launcher.png")
        render_icon(legacy_size, "round").save(folder / "ic_launcher_round.png")
        # adaptive foreground: transparent canvas, white line dumbbell inside the safe zone
        render_icon(fg_size, "roundrect", with_background=False).save(folder / "ic_launcher_foreground.png")

    # Splash remains brand orange; only launcher icon is fixed white-gold.
    # The animated line-drawn logo is rendered by the web layer immediately after this screen.
    for p in RES.glob("**/splash.png"):
        with Image.open(p) as im:
            w, h = im.size
        render_splash(w, h).save(p, format="PNG")

    # big previews
    render_icon(1024, "roundrect").save(PREVIEW_DIR / "app-icon-preview.png")
    render_icon(512, "round").save(PREVIEW_DIR / "app-icon-round-preview.png")
    print("icons and splash images written")


if __name__ == "__main__":
    main()
