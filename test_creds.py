from librouteros import connect

combos = [
    ('cnjapiservice', 'cnjhotspot'),
    ('userapi', 'cnjhotspot'),
    ('userapi', 'userapi'),
    ('admin', ''),
    ('admin', 'cnjhotspot'),
]

for user, pwd in combos:
    try:
        print(f'Testing {user}/{pwd} on 10.21.8.41:10443 ...')
        api = connect(username=user, password=pwd, host='10.21.8.41', port=10443)
        print(f'  >>> SUCCESS! user={user} password={pwd}')
        api.close()
    except Exception as e:
        print(f'  >>> FAILED: {e}')
