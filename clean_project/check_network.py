import socket
import subprocess
import platform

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

def check_port(port=8000):
    """Проверяем доступен ли порт"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('localhost', port))
        sock.close()
        return result == 0
    except:
        return False

def get_system_info():
    """Информация о системе"""
    return {
        'platform': platform.system(),
        'python_version': platform.python_version(),
        'local_ip': get_local_ip()
    }

if __name__ == "__main__":
    print("=" * 50)
    print("🔍 ПРОВЕРКА СЕТЕВЫХ НАСТРОЕК")
    print("=" * 50)
    
    # Информация о системе
    info = get_system_info()
    print(f"💻 Система: {info['platform']}")
    print(f"🐍 Python: {info['python_version']}")
    print(f"🌐 IP-адрес: {info['local_ip']}")
    
    # Проверка порта
    port_available = not check_port(8000)
    print(f"🔌 Порт 8000: {'Свободен' if port_available else 'Занят'}")
    
    print("=" * 50)
    print("📋 ИНСТРУКЦИЯ:")
    
    if not port_available:
        print("⚠️  Порт 8000 занят!")
        print("1. Закройте другие программы использующие порт 8000")
        print("2. Или измените порт в main.py на 8001")
    else:
        print("✅ Всё готово для запуска сайта!")
    
    print(f"3. Для доступа с другого компьютера используйте: http://{info['local_ip']}:8000")
    print("4. Убедитесь что оба компьютера в одной сети")
    
    print("=" * 50)
    
    # Дополнительная проверка
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f"🏠 Имя компьютера: {hostname}")
        print(f"🌐 Дополнительный IP: {local_ip}")
    except:
        pass
    
    print("=" * 50)
    print("🚀 ГОТОВО К ЗАПУСКУ!")
    print("=" * 50)
