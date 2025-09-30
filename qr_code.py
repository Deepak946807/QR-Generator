import qrcode as qr

# Create a QR code for the Bollyflix link to download any movie , web series or anime for free in high quality
img = qr.make("https://bollyflix.vc/")

# Save the image
img.save("bollyflix.png")