from librouteros import connect
from librouteros.login import plain
import socket

# Step 1: Cek IP container sendiri
print('=== NETWORK INFO ===')
hostname = socket.gethostname()
print(f'Hostname: {hostname}')
try:
    local_ip = socket.gethostbyname(hostname)
    print(f'Container IP: {local_ip}')
except:
    print('Cannot resolve container IP')

# Step 2: Cek apakah port bisa dijangkau
print('\n=== TCP PORT TEST ===')
for host in ['10.21.8.41', '192.168.8.2']:
    try:
        s = socket.create_connection((host, 10443), timeout=5)
        print(f'{host}:10443 -> TCP OPEN (reachable)')
        s.close()
    except Exception as e:
        print(f'{host}:10443 -> FAILED: {e}')

# Step 3: Tes koneksi API dengan kredensial yang benar
print('\n=== API LOGIN TEST ===')
for host in ['10.21.8.41', '192.168.8.2']:
    try:
        print(f'Connecting to {host} with cnjapiservice/cnjapiservice ...')
        api = connect(username='cnjapiservice', password='cnjapiservice', host=host, port=10443)
        print(f'  >>> SUCCESS on {host}!')
        
        # Coba baca resource untuk verifikasi
        result = list(api.path('system', 'identity'))
        print(f'  Router Identity: {result}')
        api.close()
    except Exception as e:
        print(f'  >>> FAILED on {host}: {e}')

    try:
        print(f'Connecting to {host} with cnjapiservice/cnjapiservice (plain login) ...')
        api = connect(username='cnjapiservice', password='cnjapiservice', host=host, port=10443, login_method=plain)
        print(f'  >>> SUCCESS on {host} (plain)!')
        result = list(api.path('system', 'identity'))
        print(f'  Router Identity: {result}')
        api.close()
    except Exception as e:
        print(f'  >>> FAILED on {host} (plain): {e}')
