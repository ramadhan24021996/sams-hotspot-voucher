import time
import random
import string
from datetime import datetime, timedelta
from flask import Blueprint, session, jsonify
from app.services.mikrotik import create_hotspot_user, get_mikrotik_connection
from app.services.qrcode_svc import generate_qr_code
from app.config import Config

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/create_voucher', methods=['POST'])
def create_voucher():
    if not session.get('logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        # Generate random username (sams + 4 angka, total 8 karakter)
        random_digits = ''.join(random.choices(string.digits, k=4))
        username = f"sams{random_digits}"
        
        # Password disamakan persis dengan username
        password = username
        
        # Buat user di MikroTik
        create_hotspot_user(username, password)
        
        # Hitung masa berlaku
        start_time = datetime.now()
        end_time = start_time + timedelta(hours=1)
        start_str = start_time.strftime("%d/%m/%Y %H:%M:%S")
        end_str = end_time.strftime("%d/%m/%Y %H:%M:%S")
        
        # Data untuk QR code - URL Auto Login MikroTik
        login_domain = Config.MIKROTIK_HOST
        try:
            # Buka koneksi baru untuk mengambil DNS
            api_conn = get_mikrotik_connection()
            profiles = api_conn.path('ip', 'hotspot', 'profile')
            for p in profiles:
                if p.get('dns-name'):
                    login_domain = p.get('dns-name')
                    break
            api_conn.close()
        except Exception:
            pass
            
        qr_data = f"http://{login_domain}/login?username={username}&password={password}"
        qr_base64 = generate_qr_code(qr_data)
        
        voucher_data = {
            'username': username,
            'password': password,
            'start_time': start_str,
            'end_time': end_str,
            'validity': '1 Jam',
            'qr_code': qr_base64,
            'ssid': 'MikroTik',
            'domain': login_domain
        }
        
        return jsonify({'success': True, 'voucher': voucher_data})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
