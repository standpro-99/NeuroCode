import tkinter as tk
import random
import time

def show_number_window(number, display_ms):
    root = tk.Tk()
    root.title("NeuroCode: проверяй и запоминай")
    
    # Размер и позиция
    w, h = 400, 300
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    root.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")
    root.attributes("-topmost", True)

    # Число
    label = tk.Label(root, text=number, font=("Helvetica", 60, "bold"), pady=20)
    label.pack()

    # Подсказка
    hint = tk.Label(root, text="Нажми на кнопку, когда запомнишь", font=("Arial", 10))
    hint.pack()

    # Кнопка закрытия (вместо пробела, который не всегда ловится)
    btn = tk.Button(root, text="ЗАПОМНИЛ", command=root.destroy, 
                    width=15, height=2, bg="lightgray", font=("Arial", 12, "bold"))
    btn.pack(pady=20)

    # Дополнительно: пробуем поймать пробел, если окно в фокусе
    root.bind("<space>", lambda e: root.destroy())
    
    # Авто-закрытие по таймеру
    root.after(display_ms, root.destroy)
    
    root.focus_force() # Пытаемся забрать фокус
    root.mainloop()

def get_user_settings():
    print("⚙️ НАСТРОЙКИ ИГРЫ")
    try:
        levels = int(input("Сколько уровней вы хотите пройти(например 6)?: "))
        seconds = float(input("Сколько секунд показывать число(например 3)?: "))
        return levels, int(seconds * 1000)
    except:
        return 5, 5000

def game():
    max_levels, display_time_ms = get_user_settings()
    current_level, digits_count = 1, 3 
    
    print(f"\n🚀 ИГРА НАЧИНАЕТСЯ!")

    while current_level <= max_levels:
        print(f"\n--- УРОВЕНЬ {current_level} ---")
        time.sleep(1)
        
        number = "".join([str(random.randint(0, 9)) for _ in range(digits_count)])
        
        # Показываем окно
        show_number_window(number, display_time_ms)
        
        # Ввод ответа в консоли
        answer = input("Введите число: ").strip()

        if answer == number:
            print("✅ ВЕРНО!")
            current_level += 1
            digits_count += 1
            display_time_ms += 200 
        else:
            print(f"❌ ОШИБКА! Правильный ответ: {number}")
            time.sleep(1)

    print(f"\n🏆 ПОБЕДА! Пройдено уровней: {max_levels}")

if __name__ == "__main__":
    game()
