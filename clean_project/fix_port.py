import socket
import subprocess
import sys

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

def kill_process_on_port(port):
    """Убиваем процесс на порту"""
    try:
        # Windows
        result = subprocess.run(f'netstat -ano | findstr :{port}', shell=True, capture_output=True, text=True)
        if result.stdout:
            lines = result.stdout.strip().split('\n')
            for line in lines:
                if f':{port}' in line:
                    parts = line.split()
                    if len(parts) >= 5:
                        pid = parts[-1]
                        print(f"🔧 Найден процесс PID: {pid} на порту {port}")
                        subprocess.run(f'taskkill /F /PID {pid}', shell=True)
                        print(f"✅ Процесс {pid} завершен")
                        return True
        return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def find_free_port():
    """Ищем свободный порт"""
    for port in range(8000, 8010):
        if not check_port(port):
            return port
    return None

if __name__ == "__main__":
    print("=" * 50)
    print("🔧 ИСПРАВЛЕНИЕ ПРОБЛЕМЫ С ПОРТОМ")
    print("=" * 50)
    
    port = 8000
    
    if check_port(port):
        print(f"⚠️  Порт {port} занят!")
        print("🔧 Пытаюсь освободить...")
        
        if kill_process_on_port(port):
            print("✅ Порт освобожден!")
        else:
            print("❌ Не удалось освободить порт")
            free_port = find_free_port()
            if free_port:
                print(f"🔄 Найден свободный порт: {free_port}")
                print(f"📝 Используйте порт {free_port} в коде")
                print(f"🌐 Адрес будет: http://localhost:{free_port}")
            else:
                print("❌ Свободных портов нет!")
                sys.exit(1)
    else:
        print(f"✅ Порт {port} свободен!")
    
    print("=" * 50)
    print("🚀 Теперь можно запускать сайт:")
    print("   python run.py")
    print("=" * 50)
