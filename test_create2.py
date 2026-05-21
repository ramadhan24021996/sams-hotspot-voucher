from librouteros import connect
from librouteros.login import plain
import random, string

# Buat 1 user voucher baru
random_digits = ''.join(random.choices(string.digits, k=4))
username = f'sams{random_digits}'
password = username
print(f'=== Membuat User Voucher: {username} / {password} ===')

api = connect(username='cnjapiservice', password='cnjapiservice', host='10.21.8.41', port=10443, login_method=plain)
try:
    api.path('ip', 'hotspot', 'user').add(
        name=username,
        password=password,
        profile='default',
        server='hotspot1',
        **{'limit-uptime': '1h'}
    )
    print(f'>>> USER {username} BERHASIL DIBUAT!')
except Exception as e:
    print(f'>>> GAGAL: {e}')
api.close()

# Verifikasi
print(f'\n=== Verifikasi di MikroTik ===')
api = connect(username='cnjapiservice', password='cnjapiservice', host='10.21.8.41', port=10443, login_method=plain)
users = list(api.path('ip', 'hotspot', 'user'))
for u in users:
    if u.get('name') == username:
        print(f'DITEMUKAN! Detail user:')
        print(f'  Name       : {u.get("name")}')
        print(f'  Password   : {u.get("password")}')
        print(f'  Profile    : {u.get("profile")}')
        print(f'  Server     : {u.get("server")}')
        print(f'  Limit Up   : {u.get("limit-uptime")}')
        print(f'  Disabled   : {u.get("disabled")}')
        break
else:
    print(f'User {username} TIDAK ditemukan!')
api.close()
