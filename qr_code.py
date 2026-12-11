import qrcode
import re
from PIL import Image

def generate_qr(data):
    # Clean the input to build a safe filename
    clean_name = re.sub(r'https?://(www\.)?', '', data)
    clean_name = re.sub(r'[^a-zA-Z0-9]', '', clean_name)
    clean_name = clean_name.split('com')[0]

    filename = f'qr_{clean_name}.png'

    # Create a fresh QR object each time (avoids leftover data from previous calls)
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    print(f"Saved as {filename}")

# Example usage
generate_qr("https://www.netflix.com")
generate_qr("https://www.flipkart.com")
generate_qr("https://www.meesho.com")
generate_qr("https://www.pinterest.com")
generate_qr("https://www.linkedin.com")
generate_qr("https://www.amazon.in")