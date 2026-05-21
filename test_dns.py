from librouteros import connect
try:
    api = connect(username='cnjapiservice', password='cnjhotspot', host='192.168.88.1', port=10443)
    profiles = api.path('ip', 'hotspot', 'profile')
    for p in profiles:
        print(f"Profile: {p.get('name')}, DNS: {p.get('dns-name')}")
    api.close()
except Exception as e:
    print(f"Error: {e}")
