import qrcode
from PIL import Image

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=20,
    border=4
)

qr.add_data("https://hianime.to/most-popular")
qr.make(fit=True)

# Use correct parameter names: fill_color and back_color
img = qr.make_image(fill_color="white", back_color="black")
img.save("Anime_web.png")