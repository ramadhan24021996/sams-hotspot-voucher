from librouteros import connect
from librouteros.login import plain
from app.config import Config

def get_mikrotik_connection():
    """Membuat koneksi ke MikroTik API"""
    try:
        api = connect(
            host=Config.MIKROTIK_HOST,
            username=Config.MIKROTIK_USER,
            password=Config.MIKROTIK_PASS,
            port=Config.MIKROTIK_PORT,
            ssl=Config.MIKROTIK_SSL,
            login_method=plain
        )
        return api
    except Exception as e:
        raise Exception(f"Gagal konek ke MikroTik: {str(e)}")

def create_hotspot_user(username, password):
    """Membuat user hotspot baru di MikroTik"""
    api = get_mikrotik_connection()
    try:
        # Sesuaikan dengan MikroTik: user profile=default, server=hotspot1
        api.path('ip', 'hotspot', 'user').add(
            name=username,
            password=password,
            profile='default',
            server='hotspot1',
            **{'limit-uptime': '1h'}
        )
        return True
    except Exception as e:
        raise Exception(f"Gagal membuat user hotspot: {str(e)}")
    finally:
        api.close()
