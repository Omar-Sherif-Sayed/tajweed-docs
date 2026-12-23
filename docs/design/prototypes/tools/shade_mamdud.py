"""Lay the extended shade (56:30) under the tree of Design 7's «ظل ممدود».

The painting came with a ground of one even green, so the shade that names the direction could not be seen. This adds
one soft, wide wash on the ground of both halves: no hard edge, nothing else in the picture changes. It is run once, on
the painting as delivered (git 18de0eb); running it on its own result would darken the ground twice.

    python shade_mamdud.py <delivered.png> <result.png>
"""
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

HALF = (1536, 512)


def mask(strength):
    """The wash: widest under the crown, thinning towards the right edge, off the sky and off the trunk."""
    m = Image.new("L", HALF, 0)
    d = ImageDraw.Draw(m)
    d.ellipse((60, 436, 1150, 504), fill=255)
    d.ellipse((500, 446, 1700, 500), fill=165)
    m = m.filter(ImageFilter.GaussianBlur(17))
    ground = Image.new("L", HALF, 0)
    ImageDraw.Draw(ground).rectangle((0, 424, 1536, 512), fill=255)
    trunk = Image.new("L", HALF, 255)
    ImageDraw.Draw(trunk).polygon([(345, 466), (414, 458), (416, 436), (462, 400), (404, 400), (376, 440)], fill=60)
    for part, blur in ((ground, 6), (trunk, 2)):
        m = ImageChops.multiply(m, part.filter(ImageFilter.GaussianBlur(blur)))
    return m.point(lambda v: int(v * strength))


def main(source, target):
    """Shade the day half (above) and the night half (below) of the diptych."""
    im = Image.open(source).convert("RGB")
    for top, tint, strength in ((0, (92, 150, 128), 0.80), (512, (110, 140, 135), 0.75)):
        half = im.crop((0, top, 1536, top + 512))
        dark = ImageChops.multiply(half, Image.new("RGB", HALF, tint))
        im.paste(Image.composite(dark, half, mask(strength)), (0, top))
    im.save(target, optimize=True)


if __name__ == "__main__":
    main(*sys.argv[1:3])
