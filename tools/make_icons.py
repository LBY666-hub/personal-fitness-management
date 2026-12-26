from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "android" / "app" / "src" / "main" / "res"
PREVIEW_DIR = ROOT / "preview"
PREVIEW_DIR.mkdir(exist_ok=True)

# Refined dumbbell geometry in a 108x108 design space (centre 54,54).
# Matches the SVG proposal: thinner, even rounded gold lines, slightly wider stance.
BARS = [
    ((39.44, 54), (68.56, 54), 2.95),   # handle
    ((38.81, 43.88), (38.81, 64.12), 4.22),   # inner plates
    ((69.19, 43.88), (69.19, 64.12), 4.22),
    ((27.10, 37.34), (27.10, 70.66), 5.06),   # outer plates
    ((80.90, 37.34), (80.90, 70.66), 5.06),
]
WHITE = (255, 253, 246, 255)

# Gold line is intentionally darker than the old flat yellow so it survives
# small-size launcher rendering on a white/ceramic background.
GOLD_STOPS = [
    (0.0, np.array([202, 164, 92], dtype=np.float32)),
    (0.48, np.array([168, 126, 55], dtype=np.float32)),
    (1.0, np.array([128, 93, 37], dtype=np.float32)),
]
CERAMIC_STOPS = [
    (0.0, np.array([255, 255, 255], dtype=np.float32)),
    (0.36, np.array([253, 252, 249], dtype=np.float32)),
    (0.70, np.array([248, 244, 236], dtype=np.float32)),
    (1.0, np.array([236, 229, 217], dtype=np.float32)),
]


def _gradient_array(w, h, stops, t):
    out = np.zeros((h, w, 3), dtype=np.float32)
    out[:] = stops[0][1]
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        m = (t >= t0) & (t <= t1)
        a = ((t - t0) / (t1 - t0))[..., None]
        part = c0[None, None, :] * (1 - a) + c1[None, None, :] * a
        out = np.where(m[..., None], part, out)
    return out


def orange_gradient(w, h):
    """Brand-orange splash background (unchanged; splash is separate from the icon)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x / max(w - 1, 1)) * 0.38 + (y / max(h - 1, 1)) * 0.62
    stops = [
        (0.0, np.array([255, 143, 63], dtype=np.float32)),
        (0.5, np.array([255, 90, 31], dtype=np.float32)),
        (1.0, np.array([230, 68, 14], dtype=np.float32)),
    ]
    out = _gradient_array(w, h, stops, t)
    glow = np.exp(-(((x / max(w - 1, 1) - 0.28) ** 2 + (y / max(h - 1, 1) - 0.2) ** 2) / 0.085))
    out += glow[..., None] * np.array([26, 26, 15], dtype=np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def ceramic_gradient(w, h):
    """Glazed ceramic-white launcher background (does not follow app themes)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x / max(w - 1, 1)) * 0.44 + (y / max(h - 1, 1)) * 0.56
    out = _gradient_array(w, h, CERAMIC_STOPS, t)
    glow = np.exp(-(((x / max(w - 1, 1) - 0.26) ** 2 + (y / max(h - 1, 1) - 0.12) ** 2) / 0.10))
    out += glow[..., None] * np.array([7, 7, 7], dtype=np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def goldline_gradient(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x / max(w - 1, 1)) * 0.44 + (y / max(h - 1, 1)) * 0.56
    out = _gradient_array(w, h, GOLD_STOPS, t)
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


def draw_gold_dumbbell(canvas, cx, cy, scale):
    """Draw the dumbbell as a gold-gradient mask over a ceramic canvas."""
    W, H = canvas.size
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw_dumbbell(draw, cx, cy, scale, (255, 255, 255, 255))
    gold = goldline_gradient(W, H).convert("RGBA")
    gold.putalpha(layer.getchannel("A"))
    canvas.alpha_composite(gold)


def draw_ceramic_rim(canvas, shape, radius_ratio):
    """A very quiet glaze rim so the ivory icon still has an edge on white launchers."""
    W, H = canvas.size
    inset = max(1, int(W * 0.005))
    line = max(1, int(W * 0.004))
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    colour = (226, 218, 203, 255)
    if shape == "round":
        draw.ellipse([inset, inset, W - 1 - inset, H - 1 - inset], outline=colour, width=line)
    elif shape == "roundrect":
        draw.rounded_rectangle([inset, inset, W - 1 - inset, H - 1 - inset], radius=W * radius_ratio, outline=colour, width=line)
    canvas.alpha_composite(overlay)


def render_icon(size, shape="roundrect", ss=4, with_background=True, radius_ratio=0.22):
    W = size * ss
    if with_background:
        bg = ceramic_gradient(W, W).convert("RGBA")
        draw_ceramic_rim(bg, shape, radius_ratio)
        draw_gold_dumbbell(bg, W / 2, W / 2, W / 108)
    else:
        fg = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        draw = ImageDraw.Draw(fg)
        draw_dumbbell(draw, W / 2, W / 2, W / 108, (255, 255, 255, 255))
        gold = goldline_gradient(W, W).convert("RGBA")
        gold.putalpha(fg.getchannel("A"))
        return gold.resize((size, size), Image.LANCZOS)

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
        # adaptive foreground: transparent canvas, gold-line dumbbell inside the safe zone
        render_icon(fg_size, "roundrect", with_background=False).save(folder / "ic_launcher_foreground.png")

    # Splash remains brand orange; only launcher icon is ceramic-white + gold line.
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
