import socket
import uvicorn
from main import app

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
    # Получаем IP-адрес
    local_ip = get_local_ip()
    
    print("=" * 60)
    print("🌐 САЙТ ЕГЭ ПО БИОЛОГИИ - ДОСТУП ИЗ ЛЮБОЙ ТОЧКИ СЕТИ")
    print("=" * 60)
    print(f"💻 На этом компьютере: http://localhost:8000")
    print(f"🌐 На ДРУГОМ компьютере: http://{local_ip}:8000")
    print(f"📱 На телефоне:        http://{local_ip}:8000")
    print("=" * 60)
    print("📋 ИНСТРУКЦИЯ ДЛЯ ДРУГА:")
    print("1. Убедитесь что оба компьютера в одной сети")
    print(f"2. Откройте браузер и введите: http://{local_ip}:8000")
    print("=" * 60)
    print("⚠️  Если не работает:")
    print("1. Проверьте брандмауэр Windows")
    print("2. Отключите антивирус")
    print("3. Используйте IP-адрес из этой строки")
    print("=" * 60)
    print("🛑 Для остановки нажмите Ctrl + C")
    print("=" * 60)
    
    # Запускаем сервер
    uvicorn.run(app, host="0.0.0.0", port=8000)
