from librouteros import connect
from librouteros.login import plain
import random, string

# === STEP 1: Lihat user hotspot SEBELUM ===
print('=== STEP 1: User Hotspot SEBELUM ===')
api = connect(username='cnjapiservice', password='cnjapiservice', host='10.21.8.41', port=10443, login_method=plain)
users_before = list(api.path('ip', 'hotspot', 'user'))
sams_before = [u for u in users_before if u.get('name','').startswith('sams')]
print(f'Total user hotspot: {len(users_before)}')
print(f'User sams*: {len(sams_before)}')
for u in sams_before:
    print(f'  - {u.get("name")} (profile={u.get("profile")}, server={u.get("server")})')
api.close()

# === STEP 2: Buat 1 user voucher baru ===
print('\n=== STEP 2: Membuat 1 User Voucher Baru ===')
random_digits = ''.join(random.choices(string.digits, k=4))
username = f'sams{random_digits}'
password = username
print(f'Username: {username}')
print(f'Password: {password}')

api = connect(username='cnjapiservice', password='cnjapiservice', host='10.21.8.41', port=10443, login_method=plain)
try:
    api.path('ip', 'hotspot', 'user').add(
        name=username,
        password=password,
        profile='hsprof1',
        server='hotspot1',
        **{'limit-uptime': '1h'}
    )
    print(f'>>> USER {username} BERHASIL DIBUAT DI MIKROTIK!')
except Exception as e:
    print(f'>>> GAGAL: {e}')
api.close()

# === STEP 3: Verifikasi user terbuat ===
print('\n=== STEP 3: Verifikasi User Terbuat ===')
api = connect(username='cnjapiservice', password='cnjapiservice', host='10.21.8.41', port=10443, login_method=plain)
users_after = list(api.path('ip', 'hotspot', 'user'))
sams_after = [u for u in users_after if u.get('name','').startswith('sams')]
print(f'Total user hotspot: {len(users_after)}')
print(f'User sams*: {len(sams_after)}')

# Cari user yang baru dibuat
found = False
for u in users_after:
    if u.get('name') == username:
        print(f'\n>>> VERIFIKASI SUKSES! User ditemukan di MikroTik:')
        print(f'    Name: {u.get("name")}')
        print(f'    Password: {u.get("password")}')
        print(f'    Profile: {u.get("profile")}')
        print(f'    Server: {u.get("server")}')
        print(f'    Limit Uptime: {u.get("limit-uptime")}')
        found = True
        break

if not found:
    print(f'>>> GAGAL: User {username} TIDAK ditemukan!')

api.close()
print('\n=== SELESAI ===')
