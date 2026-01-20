import uvicorn
import socket
from main import app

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
    has_internet = check_internet()
    local_ip = get_local_ip()
    
    print("=" * 60)
    print("🚀 ЗАПУСК САЙТА ЕГЭ ПО БИОЛОГИИ")
    print("=" * 60)
    
    if has_internet:
        print("🌐 Обнаружен интернет/сеть")
        print("💻 На компьютере: http://localhost:8000")
        print(f"📱 На телефоне:   http://{local_ip}:8000")
        print("=" * 60)
        print("🔧 Запускаю в сетевом режиме...")
        uvicorn.run(app, host="0.0.0.0", port=8000)
    else:
        print("📵 Интернета нет")
        print("💻 На компьютере: http://localhost:8000")
        print("⚠️  Только локальный доступ")
        print("=" * 60)
        print("🔧 Запускаю в локальном режиме...")
        uvicorn.run(app, host="127.0.0.1", port=8000)
