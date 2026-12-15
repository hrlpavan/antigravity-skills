#!/usr/bin/env python3
"""Apple Liquid Glass Bento 4K (2160x2700) Poster & Carousel Renderer."""
import argparse
import json
import os
import re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 2160, 2700
FONT_SANS = "/System/Library/Fonts/SFNS.ttf"

TEXT_PRIMARY = (22, 24, 29)
TEXT_SECONDARY = (94, 99, 110)
TEXT_TERTIARY = (128, 134, 145)
TEXT_ON_BLUE = (255, 255, 255)
BLUE_TOP = (10, 132, 255)
BLUE_MID = (0, 113, 227)
BLUE_BOT = (0, 74, 168)
BLUE_ACCENT = (0, 102, 214)
ETHICS_ACCENT = (196, 56, 44)


def f_sf(size, weight=400):
    font = ImageFont.truetype(FONT_SANS, size)
    font.set_variation_by_axes([100, 17, 400, weight])
    return font


def make_custom_blue_abstract(variant=0):
    sw, sh = W // 2, H // 2
    y_grid, x_grid = np.mgrid[0:sh, 0:sw].astype(np.float32)
    u, v = x_grid / (sw - 1), y_grid / (sh - 1)
    r = np.full((sh, sw), 243.0, dtype=np.float32)
    g = np.full((sh, sw), 246.0, dtype=np.float32)
    b = np.full((sh, sw), 251.0, dtype=np.float32)
    p = variant * 0.55

    band_a = np.exp(-((np.abs(v - (0.62 + 0.18 * np.sin(u * 2.6 + 0.4 + p) - 0.18 * u)) / 0.24) ** 2))
    w_b = 0.48 + 0.14 * np.cos(u * 3.2 - 0.5 + p) + 0.12 * u
    band_b = np.exp(-((np.abs(v - w_b) / 0.18) ** 2))
    band_c = np.exp(-((np.abs(v - (0.78 + 0.12 * np.sin(u * 3.8 + 1.3 + p) - 0.10 * u)) / 0.16) ** 2))
    fold = np.exp(-((np.abs(v - (w_b - 0.04)) / 0.05) ** 2))

    for band, weight, col in [
        (band_a, 0.44, (18.0 * u, 82.0 + 48.0 * u, 188.0 + 42.0 * u)),
        (band_b, 0.42, (36.0 + 50.0 * (1.0 - u), 154.0 + 42.0 * u, 255.0)),
        (band_c, 0.50, (175.0, 218.0, 255.0)),
        (fold, 0.55, (255.0, 255.0, 255.0)),
    ]:
        a = np.clip(band * weight, 0.0, 0.60)
        r = r * (1.0 - a) + col[0] * a
        g = g * (1.0 - a) + col[1] * a
        b = b * (1.0 - a) + col[2] * a

    top_fade = np.clip((0.23 - v) / 0.23, 0.0, 1.0) ** 1.7
    r = r * (1.0 - top_fade * 0.88) + 245.0 * (top_fade * 0.88)
    g = g * (1.0 - top_fade * 0.88) + 248.0 * (top_fade * 0.88)
    b = b * (1.0 - top_fade * 0.88) + 252.0 * (top_fade * 0.88)

    dither = np.random.default_rng(100 + variant).uniform(-0.4, 0.4, size=(sh, sw)).astype(np.float32)
    rgb = np.stack([np.clip(r + dither, 0, 255), np.clip(g + dither, 0, 255), np.clip(b + dither, 0, 255)], axis=-1).astype(np.uint8)
    return Image.fromarray(rgb, mode="RGB").resize((W, H), Image.Resampling.BICUBIC)


def squircle_mask(w, h, radius):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) + 0.5
    if radius >= min(w, h) / 2.0 - 1.0:
        r = min(w, h) / 2.0
        dx = np.maximum(0.0, np.maximum(r - xx, xx - (w - r)))
        dy = np.maximum(0.0, np.maximum(r - yy, yy - (h - r)))
        sdf = np.sqrt(dx * dx + dy * dy) - r
    else:
        k_ext = min(float(radius) * 1.28, w / 2.0, h / 2.0)
        n = 4.5
        dx = np.maximum(0.0, np.maximum(k_ext - xx, xx - (w - k_ext)))
        dy = np.maximum(0.0, np.maximum(k_ext - yy, yy - (h - k_ext)))
        sdf = (((dx / max(1.0, k_ext)) ** n + (dy / max(1.0, k_ext)) ** n) ** (1.0 / n) - 1.0) * k_ext
    return Image.fromarray((np.clip(0.5 - sdf, 0.0, 1.0) * 255.0).astype(np.uint8), mode="L")


def draw_directional_rim(img, x0, y0, x1, y1, radius, width=2, top_alpha=175, bot_alpha=35):
    w, h = x1 - x0, y1 - y0
    outer_arr = np.array(squircle_mask(w, h, radius), dtype=np.int16)
    inner_full = np.zeros((h, w), dtype=np.int16)
    inner_full[width:h - width, width:w - width] = np.array(squircle_mask(w - width * 2, h - width * 2, max(1, radius - width)), dtype=np.int16)
    ring = np.clip(outer_arr - inner_full, 0, 255).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx * 0.5736 + yy * 0.8192) / max(1.0, w * 0.5736 + h * 0.8192)
    grad_a = (top_alpha + (bot_alpha - top_alpha) * (t ** 0.9)) / 255.0
    rim = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    rim.putalpha(Image.fromarray(np.clip(ring * grad_a, 0, 255).astype(np.uint8), mode="L"))
    img.paste(rim, (x0, y0), rim)


def draw_swift_glass(img, xy, radius=48, tint=(255, 255, 255, 185)):
    x0, y0, x1, y1 = xy
    w, h = x1 - x0, y1 - y0
    img_rgba = img.convert("RGBA")
    crop = img_rgba.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(radius=44))
    shadow = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    shadow.paste(Image.new("RGBA", (w, h), (10, 30, 68, 20)), (40, 48), squircle_mask(w, h, radius))
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=26))
    img_rgba.paste(shadow, (x0 - 40, y0 - 32), shadow)

    glass = Image.new("RGBA", (w, h), tint)
    gdraw = ImageDraw.Draw(glass)
    sheen_h = int(h * 0.58)
    for py in range(sheen_h):
        k = 1.0 - (py / max(1, sheen_h - 1))
        gdraw.line([(0, py), (w, py)], fill=(tint[0], tint[1], tint[2], min(255, tint[3] + int(40 * (k ** 2.4)))))

    img_rgba.paste(Image.alpha_composite(crop, glass), (x0, y0), squircle_mask(w, h, radius))
    img.paste(img_rgba.convert("RGB"), (0, 0))
    draw_directional_rim(img, x0, y0, x1, y1, radius, width=2, top_alpha=185, bot_alpha=40)


def draw_swift_blue(img, xy, radius=48):
    x0, y0, x1, y1 = xy
    w, h = x1 - x0, y1 - y0
    img_rgba = img.convert("RGBA")
    shadow = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    shadow.paste(Image.new("RGBA", (w, h), (0, 38, 96, 36)), (40, 50), squircle_mask(w, h, radius))
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=26))
    img_rgba.paste(shadow, (x0 - 40, y0 - 30), shadow)
    img.paste(img_rgba.convert("RGB"), (0, 0))

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx * 0.5736 + yy * 0.8192) / max(1.0, w * 0.5736 + h * 0.8192)
    k1, k2, m2 = np.clip(t / 0.52, 0.0, 1.0), np.clip((t - 0.52) / 0.48, 0.0, 1.0), (t >= 0.52).astype(np.float32)
    r = (1.0 - m2) * (BLUE_TOP[0] + (BLUE_MID[0] - BLUE_TOP[0]) * k1) + m2 * (BLUE_MID[0] + (BLUE_BOT[0] - BLUE_MID[0]) * k2)
    g = (1.0 - m2) * (BLUE_TOP[1] + (BLUE_MID[1] - BLUE_TOP[1]) * k1) + m2 * (BLUE_MID[1] + (BLUE_BOT[1] - BLUE_MID[1]) * k2)
    b = (1.0 - m2) * (BLUE_TOP[2] + (BLUE_MID[2] - BLUE_TOP[2]) * k1) + m2 * (BLUE_MID[2] + (BLUE_BOT[2] - BLUE_MID[2]) * k2)
    boost = 24.0 * (np.clip(1.0 - (yy / max(1.0, h * 0.42)), 0.0, 1.0) ** 2.2)
    rgba = np.stack([np.clip(r + boost, 0, 255), np.clip(g + boost, 0, 255), np.clip(b + boost, 0, 255), np.full((h, w), 246.0)], axis=-1).astype(np.uint8)
    img.paste(Image.fromarray(rgba, mode="RGBA"), (x0, y0), squircle_mask(w, h, radius))
    draw_directional_rim(img, x0, y0, x1, y1, radius, width=2, top_alpha=145, bot_alpha=35)


def draw_pill(img, x, y, text, font, blue=False, pad_x=38, pad_y=18):
    d = ImageDraw.Draw(img, "RGBA")
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    rw, rh = int(round(tw + pad_x * 2)), int(round(th + pad_y * 2))
    if blue:
        draw_swift_blue(img, (x, y, x + rw, y + rh), rh / 2.0)
        fg = TEXT_ON_BLUE
    else:
        draw_swift_glass(img, (x, y, x + rw, y + rh), radius=rh / 2.0, tint=(255, 255, 255, 204))
        fg = TEXT_SECONDARY
    d = ImageDraw.Draw(img, "RGBA")
    d.text((x + (rw - tw) / 2.0 - bbox[0], y + (rh - th) / 2.0 - bbox[1]), text, font=font, fill=fg)
    return rw, rh


def parse_rich_tokens(text):
    tokens = []
    for part in re.split(r"(==.*?==|\*\*.*?\*\*)", text):
        if not part:
            continue
        is_mark = part.startswith("==") and part.endswith("==")
        is_bold = part.startswith("**") and part.endswith("**")
        inner = part[2:-2] if (is_mark or is_bold) else part
        if is_mark and inner.startswith("**") and inner.endswith("**"):
            is_bold, inner = True, inner[2:-2]
        elif is_bold and inner.startswith("==") and inner.endswith("=="):
            is_mark, inner = True, inner[2:-2]
        for w in inner.split(" "):
            if w:
                tokens.append((w, is_bold, is_mark))
    return tokens


def layout_rich_lines(draw, text, font_reg, font_bold, max_width):
    lines, cur, cur_w = [], [], 0
    space_w = draw.textbbox((0, 0), " ", font=font_reg)[2]
    for w, is_bold, is_mark in parse_rich_tokens(text):
        ww = draw.textbbox((0, 0), w, font=font_bold if is_bold else font_reg)[2]
        if w in (".", ",", ";", ":", "!", "?") and cur:
            pw, pb, pm, pww = cur[-1]
            cur[-1] = (pw + w, pb, pm, pww + ww)
            cur_w += ww
            continue
        add_w = ww if not cur else space_w + ww
        if cur_w + add_w <= max_width:
            cur.append((w, is_bold, is_mark, ww))
            cur_w += add_w
        else:
            if cur:
                lines.append(cur)
            cur, cur_w = [(w, is_bold, is_mark, ww)], ww
    if cur:
        lines.append(cur)
    return lines


def draw_marker_stroke(img, x0, y0, x1, y1, color=(255, 218, 42, 88)):
    pad = 4
    w, h = max(1, int(round(x1 - x0)) + pad * 2), max(1, int(round(y1 - y0)) + pad * 2)
    stroke = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(stroke, "RGBA").rounded_rectangle([pad, pad + 1, w - pad, h - pad - 1], radius=12, fill=color)
    img_rgba = img.convert("RGBA")
    img_rgba.paste(stroke, (int(round(x0)) - pad, int(round(y0)) - pad), stroke)
    img.paste(img_rgba.convert("RGB"), (0, 0))


def measure_rich_height(draw, text, font_reg, font_bold, max_width, line_gap=18):
    lines = layout_rich_lines(draw, text, font_reg, font_bold, max_width)
    bb = draw.textbbox((0, 0), "Ag", font=font_bold)
    return len(lines) * (bb[3] - bb[1]) + max(0, len(lines) - 1) * line_gap


def draw_rich_wrapped(img, x, y, text, font_reg, font_bold, fill, max_width, line_gap=18, marker_color=(255, 218, 42, 88)):
    d = ImageDraw.Draw(img, "RGBA")
    lines = layout_rich_lines(d, text, font_reg, font_bold, max_width)
    ref_bb = d.textbbox((0, 0), "Ag", font=font_bold)
    line_h = ref_bb[3] - ref_bb[1]
    space_w = d.textbbox((0, 0), " ", font=font_reg)[2]
    cy = y
    for line in lines:
        cx, ms, me = x, None, None
        for w, is_bold, is_mark, ww in line:
            if is_mark:
                ms = cx - 4 if ms is None else ms
                me = cx + ww + 4
            elif ms is not None:
                draw_marker_stroke(img, ms, cy - 2, me, cy + line_h + 4, color=marker_color)
                ms = None
            cx += ww + space_w
        if ms is not None:
            draw_marker_stroke(img, ms, cy - 2, me, cy + line_h + 4, color=marker_color)
        cy += line_h + line_gap
    d = ImageDraw.Draw(img, "RGBA")
    cy = y
    for line in lines:
        cx = x
        for w, is_bold, is_mark, ww in line:
            d.text((cx, cy - ref_bb[1]), w, font=font_bold if is_bold else font_reg, fill=fill)
            cx += ww + space_w
        cy += line_h + line_gap
    return cy


def draw_wrapped(draw, x, y, text, font, fill, max_width, line_gap=16):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    cy = y
    for line in lines:
        bb = draw.textbbox((0, 0), line, font=font)
        draw.text((x, cy - bb[1]), line, font=font, fill=fill)
        cy += (bb[3] - bb[1]) + line_gap
    return cy


def render_bento_slide(idx, total, footer_brand, slide):
    img = make_custom_blue_abstract(idx)
    draw_pill(img, 120, 125, slide["tag"], f_sf(28, 600), blue=False)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.text((120, 246), slide["title"], font=f_sf(134, 700), fill=TEXT_PRIMARY)
    y = draw_wrapped(draw, 120, 424, slide["subtitle"], f_sf(54, 400), TEXT_SECONDARY, W - 240, 20)

    col_w = (W - 240 - 40) // 2
    f_b_r, f_b_b = f_sf(43, 420), f_sf(43, 700)
    f_h_r, f_h_b = f_sf(49, 420), f_sf(49, 700)
    f_i_r, f_i_b = f_sf(57, 480), f_sf(57, 700)

    row1_h = max(290, measure_rich_height(draw, slide["what"], f_b_r, f_b_b, col_w - 92, 18) + 168,
                 measure_rich_height(draw, slide["why"], f_b_r, f_b_b, col_w - 92, 18) + 168)
    row2_h = max(260, measure_rich_height(draw, slide["how"], f_h_r, f_h_b, W - 348, 22) + 180)
    row3_h = max(360, measure_rich_height(draw, slide["impact"], f_i_r, f_i_b, W - 348, 24) + 210)

    top_zone, bot_zone = y + 72, H - 340
    gap = min(76, max(46, (bot_zone - top_zone - (row1_h + row2_h + row3_h)) // 3))
    row1_y = top_zone + max(0, (bot_zone - top_zone - (row1_h + row2_h + row3_h + gap * 2)) // 2)

    draw_swift_glass(img, (120, row1_y, 120 + col_w, row1_y + row1_h), radius=48, tint=(236, 245, 255, 195))
    ImageDraw.Draw(img, "RGBA").text((166, row1_y + 46), slide.get("what_label", "WHAT IT DOES"), font=f_sf(26, 640), fill=BLUE_ACCENT)
    draw_rich_wrapped(img, 166, row1_y + 104, slide["what"], f_b_r, f_b_b, TEXT_PRIMARY, col_w - 92, 18, marker_color=(10, 132, 255, 42))

    rx = 120 + col_w + 40
    draw_swift_glass(img, (rx, row1_y, W - 120, row1_y + row1_h), radius=48, tint=(255, 255, 255, 188))
    ImageDraw.Draw(img, "RGBA").text((rx + 46, row1_y + 46), slide.get("why_label", "WHY IT MATTERS"), font=f_sf(26, 640), fill=TEXT_SECONDARY)
    draw_rich_wrapped(img, rx + 46, row1_y + 104, slide["why"], f_b_r, f_b_b, TEXT_PRIMARY, col_w - 92, 18, marker_color=(255, 218, 42, 88))

    row2_y = row1_y + row1_h + gap
    draw_swift_glass(img, (120, row2_y, W - 120, row2_y + row2_h), radius=52, tint=(255, 255, 255, 198))
    ImageDraw.Draw(img, "RGBA").text((174, row2_y + 50), slide.get("how_label", "HOW IT WORKS"), font=f_sf(28, 640), fill=BLUE_ACCENT)
    draw_rich_wrapped(img, 174, row2_y + 114, slide["how"], f_h_r, f_h_b, TEXT_PRIMARY, W - 348, 22, marker_color=(10, 132, 255, 42))

    row3_y = row2_y + row2_h + gap
    draw_swift_blue(img, (120, row3_y, W - 120, row3_y + row3_h), radius=56)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((174, row3_y + 50), slide.get("impact_label", "CORE IMPACT"), font=f_sf(30, 680), fill=(255, 255, 255, 232))
    d.line([(174, row3_y + 108), (W - 174, row3_y + 108)], fill=(255, 255, 255, 46), width=2)
    draw_rich_wrapped(img, 174, row3_y + 144, slide["impact"], f_i_r, f_i_b, TEXT_ON_BLUE, W - 348, 24, marker_color=(255, 255, 255, 58))

    draw_pill(img, 120, H - 290, slide["cta"], f_sf(31, 560), blue=True, pad_x=42, pad_y=20)
    d = ImageDraw.Draw(img, "RGBA")
    fy = H - 130
    d.line([(120, fy - 36), (W - 120, fy - 36)], fill=(0, 32, 80, 26), width=2)
    d.text((120, fy), footer_brand, font=f_sf(28, 520), fill=TEXT_TERTIARY)
    rtxt = f"{idx:02d} / {total:02d}"
    d.text((W - 120 - d.textbbox((0, 0), rtxt, font=f_sf(28, 580))[2], fy), rtxt, font=f_sf(28, 580), fill=TEXT_SECONDARY)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", help="Path to JSON deck config")
    ap.add_argument("--out", required=True, help="Output directory")
    ap.add_argument("--demo", action="store_true", help="Render 1-slide demo check")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    if args.demo:
        deck = {
            "footer_brand": "VALREND  ·  DESIGN SYSTEM",
            "slides": [{
                "tag": "01 / 01  ·  DEMO",
                "title": "YOUPI PG",
                "subtitle": "Free UPI payments without middleman fees.",
                "what": "A self-hosted UPI system that ==verifies every rupee== **directly with the bank**.",
                "why": "UPI is free, yet portals pay ==**2%–3% on every payment**==.",
                "how": "Cities plug it into **tax portals** so money goes ==straight to the treasury==.",
                "impact_label": "PUBLIC MONEY SAVED",
                "impact": "Stops middlemen from ==**skimming 2% + GST**== off every citizen tax or fee.",
                "cta": "valrend-com.whop.site",
            }],
        }
    else:
        with open(args.config, "r", encoding="utf-8") as f:
            deck = json.load(f)

    total = len(deck["slides"])
    for i, slide in enumerate(deck["slides"], 1):
        img = render_bento_slide(i, total, deck.get("footer_brand", "VALREND"), slide)
        out_path = os.path.join(args.out, f"slide_{i}.jpg")
        img.save(out_path, "JPEG", quality=100, subsampling=0)
        print("Saved", out_path, img.size)


if __name__ == "__main__":
    main()
