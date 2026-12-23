"""Cut Artiseon logo variants out of the black-background JPG.
Alpha = brightness (distance from black), colour un-premultiplied.
White text -> dark ink for the light header; kept white for dark sections."""
import sys, colorsys
from PIL import Image

# Brand green to match the site's pixel squares (--color-primary #98FF03); source logo green is #10E714.
TARGET_H, TARGET_S, _ = colorsys.rgb_to_hsv(0x98 / 255, 0xFF / 255, 0x03 / 255)

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
W, H = im.size
# Logo bbox measured on the 1932px preview, scaled x3.235
s = W / 1932
box = tuple(int(v * s) for v in (285, 840, 1525, 1170))
crop = im.crop(box)
crop = crop.resize((crop.width // 4, crop.height // 4), Image.LANCZOS)

def knock(img, ink):
    px = img.load()
    out_img = Image.new("RGBA", img.size)
    po = out_img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b = px[x, y]
            a = max(r, g, b)
            if a < 18:
                po[x, y] = (0, 0, 0, 0); continue
            ur, ug, ub = (min(255, c * 255 // a) for c in (r, g, b))
            sat = max(ur, ug, ub) - min(ur, ug, ub)
            if sat < 60 and ink:            # white/grey wordmark pixels
                ur, ug, ub = ink
            elif sat >= 60:                 # green pixels: swap hue to brand green, keep shading
                _, s_, v_ = colorsys.rgb_to_hsv(ur / 255, ug / 255, ub / 255)
                ur, ug, ub = (round(c * 255) for c in colorsys.hsv_to_rgb(TARGET_H, max(s_, TARGET_S), v_))
            po[x, y] = (ur, ug, ub, a)
    return out_img.crop(out_img.getbbox())

light = knock(crop, (11, 11, 11))   # for light backgrounds
dark = knock(crop, None)            # keeps white text, for dark backgrounds
light.save(f"{out}/logo-dark-text.png")
dark.save(f"{out}/logo-light-text.png")
# Mascot only (left ~22% of the logo) for favicon / icons
m = dark.crop((0, 0, int(dark.width * 0.215), dark.height))
m = m.crop(m.getbbox())
side = max(m.size); sq = Image.new("RGBA", (side, side)); sq.paste(m, ((side - m.width) // 2, (side - m.height) // 2))
sq.resize((256, 256), Image.LANCZOS).save(f"{out}/mascot.png")
sq.resize((64, 64), Image.LANCZOS).save(f"{out}/favicon.png")
print(light.size, dark.size)
