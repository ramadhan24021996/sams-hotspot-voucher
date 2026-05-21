import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'samshospot-secret-key-2024')
    MIKROTIK_HOST = os.environ.get('MIKROTIK_HOST', '192.168.8.2')
    MIKROTIK_USER = os.environ.get('MIKROTIK_USER', 'cnjapiservice')
    MIKROTIK_PASS = os.environ.get('MIKROTIK_PASS', 'cnjapiservice')
    MIKROTIK_PORT = int(os.environ.get('MIKROTIK_PORT', 10443))
    MIKROTIK_SSL = os.environ.get('MIKROTIK_SSL', 'false').lower() == 'true'
