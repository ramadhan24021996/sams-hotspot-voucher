from librouteros import connect
try:
    print('Testing 192.168.8.2...')
    api = connect(username='cnjapiservice', password='cnjhotspot', host='192.168.8.2', port=10443)
    print('Success 192.168.8.2')
except Exception as e:
    print('Failed 192.168.8.2:', e)

try:
    print('Testing 192.168.88.1...')
    api = connect(username='cnjapiservice', password='cnjhotspot', host='192.168.88.1', port=10443)
    print('Success 192.168.88.1')
except Exception as e:
    print('Failed 192.168.88.1:', e)

try:
    print('Testing 10.21.8.41...')
    api = connect(username='cnjapiservice', password='cnjhotspot', host='10.21.8.41', port=10443)
    print('Success 10.21.8.41')
except Exception as e:
    print('Failed 10.21.8.41:', e)
