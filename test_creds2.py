from librouteros import connect

# Test dengan semua kemungkinan kombinasi di port yang benar
hosts = ['10.21.8.41']
users = ['cnjapiservice', 'userapi', 'admin', 'apicnj']
passwords = ['cnjhotspot', 'cnjapiservice', 'userapi', 'admin', '123456', 'cnjhot', 'hotspotcnj']

for host in hosts:
    for user in users:
        for pwd in passwords:
            try:
                api = connect(username=user, password=pwd, host=host, port=10443)
                print(f'>>> SUCCESS! host={host} user={user} password={pwd}')
                api.close()
            except Exception as e:
                err = str(e)
                if 'invalid user' not in err.lower() and 'unexpected' not in err.lower():
                    print(f'Other error ({user}/{pwd}): {err}')
