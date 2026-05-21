from librouteros import connect
from app.config import Config

try:
    api = connect(username='cnjapiservice', password='cnjhotspot', host='192.168.88.1', port=10443)
    login_domain = Config.MIKROTIK_HOST
    profiles = api.path('ip', 'hotspot', 'profile')
    for p in profiles:
        if p.get('dns-name'):
            login_domain = p.get('dns-name')
            break
    
    username = 'testuser123'
    password = 'testpass123'
    qr_data = f"http://{login_domain}/login?username={username}&password={password}"
    
    print("=== HASIL PENGECEKAN ===")
    print(f"DNS/IP yang terdeteksi di MikroTik: {login_domain}")
    print(f"Format Final QR Code URL: {qr_data}")
    print("========================")
    api.close()
except Exception as e:
    print(f"Error: {e}")
