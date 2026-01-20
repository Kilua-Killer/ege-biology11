import uvicorn
import socket
import subprocess
from main import app

def check_port(port):
    """Проверяем занят ли порт"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('localhost', port))
        sock.close()
        return result == 0
    except:
        return False

def find_free_port(start_port=8000):
    """Ищем свободный порт"""
    for port in range(start_port, 8010):
        if not check_port(port):
            return port
    return None

def check_internet():
    """Проверяем есть ли интернет"""
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except:
        return False

def get_local_ip():
    """Получаем локальный IP-адрес"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 УМНЫЙ ЗАПУСК САЙТА ЕГЭ ПО БИОЛОГИИ")
    print("=" * 60)
    
    # Ищем свободный порт
    port = find_free_port()
    if not port:
        print("❌ Нет свободных портов!")
        exit(1)
    
    print(f"✅ Найден свободный порт: {port}")
    
    # Проверяем интернет
    has_internet = check_internet()
    local_ip = get_local_ip()
    
    if has_internet:
        print("🌐 Обнаружен интернет/сеть")
        print(f"💻 На компьютере: http://localhost:{port}")
        print(f"📱 На телефоне:   http://{local_ip}:{port}")
        print("=" * 60)
        print("🔧 Запускаю в сетевом режиме...")
        uvicorn.run(app, host="0.0.0.0", port=port)
    else:
        print("📵 Интернета нет")
        print(f"💻 На компьютере: http://localhost:{port}")
        print("⚠️  Только локальный доступ")
        print("=" * 60)
        print("🔧 Запускаю в локальном режиме...")
        uvicorn.run(app, host="127.0.0.1", port=port)
