from PIL import Image, ImageDraw

WIDTH, HEIGHT = 640, 480
img = Image.new("RGB", (WIDTH, HEIGHT))
draw = ImageDraw.Draw(img)

for y in range(HEIGHT):
    for x in range(WIDTH):
        r = int(255 * x / WIDTH)
        g = int(255 * y / HEIGHT)
        b = int(255 * (1 - x / WIDTH))
        img.putpixel((x, y), (r, g, b))

draw.rectangle([120, 100, 300, 260], outline=(255, 255, 255), width=3)
draw.ellipse([340, 140, 520, 320], fill=(40, 40, 40), outline=(255, 220, 0), width=3)

img.save("cover.png", format="PNG")
