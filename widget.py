import webview

def create_always_on_top_widget():
    print("Membuka Widget SAMSHOSPOT...")
    print("Pastikan aplikasi utama (Docker) sudah berjalan di http://localhost:8880")
    
    # Membuat jendela aplikasi berukuran kecil yang Always On Top
    window = webview.create_window(
        title='SAMSHOSPOT Widget', 
        url='http://localhost:8880',
        width=450,        # Lebar widget
        height=650,       # Tinggi widget
        resizable=True,
        on_top=True,      # INI KUNCI UTAMANYA: Always on top
        frameless=False   # Tetap ada border agar mudah digeser dan ditutup
    )
    
    # Menjalankan window
    webview.start()

if __name__ == '__main__':
    create_always_on_top_widget()
