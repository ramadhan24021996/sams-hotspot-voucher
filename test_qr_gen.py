import qrcode
import base64
from io import BytesIO

def generate_qr(data):
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color='black', back_color='white')
    buffered = BytesIO()
    img.save(buffered, format='PNG')
    img_b64 = base64.b64encode(buffered.getvalue()).decode()
    return f'data:image/png;base64,{img_b64}'

html = "<html><body style='font-family: Arial; text-align: center; padding: 20px;'>"
html += "<h2>Tes 3 Jenis QR Code</h2><p>Silakan scan ketiga QR Code di bawah ini menggunakan <b>Google Lens</b> dan <b>Scanner Wi-Fi HP</b> Anda untuk melihat perbedaannya.</p>"
html += "<div style='display: flex; gap: 30px; justify-content: center;'>"

# 1. URL
url_data = "http://192.168.88.1/login?username=testuser&password=testpass"
html += f"<div><h3>1. Format URL (Standar Voucher)</h3><img src='{generate_qr(url_data)}' width='200'/><p>Akan error di Scanner Wi-Fi,<br>tapi BERHASIL Auto-Login di Google Lens.</p></div>"

# 2. Text
text_data = "Username: testuser\nPassword: testpass"
html += f"<div><h3>2. Format Teks Biasa</h3><img src='{generate_qr(text_data)}' width='200'/><p>Akan error di Scanner Wi-Fi,<br>tapi memunculkan teks di Google Lens.</p></div>"

# 3. WIFI
wifi_data = "WIFI:S:samshotspot;T:nopass;P:;;"
html += f"<div><h3>3. Format Wi-Fi (Sinyal Open)</h3><img src='{generate_qr(wifi_data)}' width='200'/><p>Mungkin berhasil di Scanner Wi-Fi,<br>tapi TIDAK BISA otomatis login.</p></div>"

html += "</div></body></html>"

with open('test_qr.html', 'w') as f:
    f.write(html)
