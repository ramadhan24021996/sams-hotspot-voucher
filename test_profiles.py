from librouteros import connect
from librouteros.login import plain

api = connect(username='cnjapiservice', password='cnjapiservice', host='10.21.8.41', port=10443, login_method=plain)

# Cek Hotspot User Profiles
print('=== HOTSPOT USER PROFILES ===')
profiles = list(api.path('ip', 'hotspot', 'user', 'profile'))
for p in profiles:
    print(f'  Name: {p.get("name")}')
    print(f'    Rate Limit: {p.get("rate-limit")}')
    print(f'    Shared Users: {p.get("shared-users")}')
    print(f'    Session Timeout: {p.get("session-timeout")}')
    print(f'    Keepalive Timeout: {p.get("keepalive-timeout")}')
    print()

# Cek Hotspot Profiles  
print('=== HOTSPOT PROFILES ===')
hprof = list(api.path('ip', 'hotspot', 'profile'))
for p in hprof:
    print(f'  Name: {p.get("name")}')
    print(f'    DNS Name: {p.get("dns-name")}')
    print()

# Cek Hotspot Servers
print('=== HOTSPOT SERVERS ===')
servers = list(api.path('ip', 'hotspot'))
for s in servers:
    print(f'  Name: {s.get("name")}')
    print(f'    Interface: {s.get("interface")}')
    print(f'    Profile: {s.get("profile")}')
    print()

# Cek existing users
print('=== EXISTING HOTSPOT USERS ===')
users = list(api.path('ip', 'hotspot', 'user'))
for u in users:
    print(f'  Name: {u.get("name")} | Profile: {u.get("profile")} | Server: {u.get("server")} | Limit-Uptime: {u.get("limit-uptime")}')

api.close()
