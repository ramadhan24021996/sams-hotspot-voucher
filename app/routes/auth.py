from flask import Blueprint, render_template, request, jsonify, session

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def index():
    return render_template('index.html')

@auth_bp.route('/api/login', methods=['POST'])
def api_login():
    data = request.json
    if not data:
        return jsonify({'success': False, 'error': 'Data tidak valid'}), 400
        
    nama_crew = data.get('nama_crew', '').strip()
    sandi_crew = data.get('sandi_crew', '')
    
    # Verifikasi default user: crew / crew
    if sandi_crew == 'crew':
        session['logged_in'] = True
        session['nama_crew'] = nama_crew if nama_crew else "Crew"
        return jsonify({'success': True, 'nama_crew': session['nama_crew']})
    else:
        return jsonify({'success': False, 'error': 'Sandi crew salah!'})

@auth_bp.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({'success': True})
