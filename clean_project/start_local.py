import uvicorn
from main import app

if __name__ == "__main__":
    print("=" * 50)
    print("🚀 ЗАПУСК САЙТА В ЛОКАЛЬНОМ РЕЖИМЕ")
    print("=" * 50)
    print("💻 Адрес только на этом компьютере:")
    print("   http://localhost:8000")
    print("   http://127.0.0.1:8000")
    print("=" * 50)
    print("📱 Для доступа с телефона:")
    print("   1. Подключите телефон к этому компьютеру USB-кабелем")
    print("   2. Включите USB-модем на телефоне")
    print("   3. Используйте адрес: http://localhost:8000")
    print("=" * 50)
    print("⚠️  Важно: Работает только на этом компьютере!")
    print("🛑 Для остановки нажмите Ctrl + C")
    print("=" * 50)
    
    # Запускаем только на localhost
    uvicorn.run(app, host="127.0.0.1", port=8000)
