import os
import random
import string
import qrcode
import base64
from io import BytesIO
from app.services.mikrotik import get_mikrotik_connection

def generate_qr_code(data):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=2
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_base64 = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_base64}"

def main():
    try:
        api = get_mikrotik_connection()
    except Exception as e:
        print(f"Gagal koneksi ke Mikrotik: {e}")
        return

    html_content = "<html><body style='font-family: Arial; background-color: #f4f4f9; padding: 20px;'>"
    html_content += "<h2 style='text-align: center; color: #333;'>5 Voucher Khusus Sams Studios</h2>"
    html_content += "<div style='display: flex; flex-wrap: wrap; gap: 20px; justify-content: center;'>"
    
    for i in range(1, 6):
        username = f"samsstudios{i}"
        random_digits = ''.join(random.choices(string.digits, k=4))
        password = f"sams{random_digits}"
        
        print(f"Sedang membuat user {username} dengan password {password}...")
        try:
            # Hapus jika user sudah ada (untuk mencegah error duplikat)
            users = list(api.path('ip', 'hotspot', 'user'))
            for u in users:
                if u.get('name') == username:
                    api.path('ip', 'hotspot', 'user').remove(u.get('.id'))
                    
            api.path('ip', 'hotspot', 'user').add(
                name=username,
                password=password,
                profile='apicnj',
                **{'limit-uptime': '1h'}
            )
        except Exception as e:
            print(f"Error membuat user {username}: {e}")
            continue
            
        # Buat data URL Auto-Login untuk QR Code
        qr_data = f"http://192.168.88.1/login?username={username}&password={password}"
        qr_b64 = generate_qr_code(qr_data)
        
        html_content += f'''
        <div style="background: white; border: 1px solid #ddd; border-radius: 10px; padding: 15px; width: 220px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
            <h3 style="margin: 0 0 10px 0; color: #00a8ff; font-size: 18px;">Voucher #{i}</h3>
            <p style="margin: 5px 0; font-size: 14px;"><strong>User:</strong> {username}</p>
            <p style="margin: 5px 0; font-size: 14px;"><strong>Pass:</strong> {password}</p>
            <img src="{qr_b64}" style="width: 150px; height: 150px; margin: 10px 0;" />
            <p style="margin: 0; font-size: 12px; font-weight: bold; color: #555;">Scan untuk Auto-Login</p>
        </div>
        '''
        
    html_content += "</div></body></html>"
    api.close()
    
    # Simpan ke file HTML di dalam container (yang akan ter-sync ke PC pengguna)
    with open('5_vouchers.html', 'w') as f:
        f.write(html_content)
    print("\nProses Selesai! File '5_vouchers.html' berhasil dibuat.")

if __name__ == '__main__':
    main()
