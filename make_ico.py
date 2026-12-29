from PIL import Image, ImageDraw, ImageFont
import os

def create_ico():
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.polygon([(128, 20), (230, 60), (230, 140), (128, 236), (26, 140), (26, 60)], outline="#00d2ff", width=12)
    draw.polygon([(128, 35), (215, 70), (215, 135), (128, 218), (41, 135), (41, 70)], fill="#0b132b", outline="#3a86ff", width=6)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 90)
    except:
        font = ImageFont.load_default()
    draw.text((90, 75), "NG", fill="#00d2ff", font=font)
    os.makedirs("assets", exist_ok=True)
    img.save("assets/icon.ico", format="ICO", sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])

if __name__ == "__main__":
    create_ico()
