import tkinter as tk
from pynput.keyboard import Controller
import time

# Создаем объект для управления клавиатурой
keyboard = Controller()

# Переменные состояния
lang = "ru"  # текущий язык
shift_on = False  # нажат ли shift

# --- ФУНКЦИИ ---

def press_key(symbol):
    """Функция, которая вызывается при нажатии на кнопку с буквой"""
    global shift_on
    
    # Вставляем символ в поле ввода
    entry.insert(tk.END, symbol)
    
    # Прокручиваем поле вправо, чтобы видеть конец текста
    entry.xview_moveto(1)
    
    # Если был включен Shift, выключаем его после одной буквы
    if shift_on and symbol.isalpha():
        toggle_shift()

def press_space():
    """Пробел"""
    entry.insert(tk.END, " ")
    entry.xview_moveto(1)

def press_backspace():
    """Удалить последний символ"""
    text = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, text[:-1])
    entry.xview_moveto(1)

def toggle_shift():
    """Включить/выключить Shift"""
    global shift_on
    shift_on = not shift_on
    
    if shift_on:
        btn_shift.config(bg="red", text="SHIFT ON")
    else:
        btn_shift.config(bg="white", text="Shift")
        
    update_labels() # Обновляем буквы на кнопках

def change_lang():
    """Переключить язык RU/EN"""
    global lang
    if lang == "ru":
        lang = "en"
        btn_lang.config(text="LANG: EN")
    else:
        lang = "ru"
        btn_lang.config(text="LANG: RU")
    
    update_labels() # Обновляем буквы на кнопках

def update_labels():
    """Меняет надписи на кнопках в зависимости от языка и Shift"""
    
    # Списки букв для разных случаев
    if lang == "ru":
        if shift_on:
            # Русские заглавные + цифры со знаками
            row1 = ['Ё','!','"','№',';','%',':','?','*','(',')','_','+']
            row2 = ['Й','Ц','У','К','Е','Н','Г','Ш','Щ','З','Х','Ъ','\\']
            row3 = ['Ф','Ы','В','А','П','Р','О','Л','Д','Ж','Э','/']
            row4 = ['Я','Ч','С','М','И','Т','Ь','Б','Ю','.']
        else:
            # Русские строчные
            row1 = ['ё','1','2','3','4','5','6','7','8','9','0','-','=']
            row2 = ['й','ц','у','к','е','н','г','ш','щ','з','х','ъ','\\']
            row3 = ['ф','ы','в','а','п','р','о','л','д','ж','э','/']
            row4 = ['я','ч','с','м','и','т','ь','б','ю','.']
            
    else: # English
        if shift_on:
            row1 = ['~','!','@','#','$','%','^','&','*','(',')','_','+']
            row2 = ['Q','W','E','R','T','Y','U','I','O','P','{','}','|']
            row3 = ['A','S','D','F','G','H','J','K','L',':','"','ENTER']
            row4 = ['Z','X','C','V','B','N','M','<','>','?']
        else:
            row1 = ['`','1','2','3','4','5','6','7','8','9','0','-','=']
            row2 = ['q','w','e','r','t','y','u','i','o','p','[',']','\\']
            row3 = ['a','s','d','f','g','h','j','k','l',';','\'','ENTER']
            row4 = ['z','x','c','v','b','n','m',',','.','/']

    # Теперь меняем текст на кнопках. 
    # Мы знаем, в каком порядке мы их создавали, поэтому просто берем по индексу.
    
    # Ряд 1 (13 кнопок)
    for i in range(13):
        if i < len(row1):
            buttons_row1[i].config(text=row1[i], command=lambda s=row1[i]: press_key(s))

    # Ряд 2 (13 кнопок)
    for i in range(13):
        if i < len(row2):
            # Особая проверка для Enter, если он есть в списке
            if row2[i] == 'ENTER':
                buttons_row2[i].config(text="Enter", command=press_enter_key)
            else:
                buttons_row2[i].config(text=row2[i], command=lambda s=row2[i]: press_key(s))

    # Ряд 3 (12 кнопок)
    for i in range(12):
        if i < len(row3):
             if row3[i] == 'ENTER':
                buttons_row3[i].config(text="Enter", command=press_enter_key)
             else:
                buttons_row3[i].config(text=row3[i], command=lambda s=row3[i]: press_key(s))

    # Ряд 4 (10 кнопок)
    for i in range(10):
        if i < len(row4):
            buttons_row4[i].config(text=row4[i], command=lambda s=row4[i]: press_key(s))

def press_enter_key():
    """Нажатие Enter"""
    # В поле Entry перенос строки не виден, но мы можем имитировать его отправку
    # Для простоты просто добавим пробел или ничего, т.к. Entry однострочный.
    # Но при отправке в другое окно мы будем использовать реальный Enter.
    pass 

def send_to_window():
    """Отправляет текст из поля в активное окно компьютера"""
    text = entry.get()
    if text == "":
        return
    
    label_status.config(text="Быстро кликни в нужное окно! (3 сек)")
    root.update() # Обновить экран
    time.sleep(3) # Ждем 3 секунды
    
    label_status.config(text="Печатаю...")
    root.update()
    
    # Печатаем каждый символ
    for char in text:
        keyboard.type(char)
        time.sleep(0.05) # Маленькая пауза между буквами
        
    label_status.config(text="Готово!")
    entry.delete(0, tk.END) # Очистить поле

# --- СОЗДАНИЕ ОКНА ---
root = tk.Tk()
root.title("Клавиатура Студента")
root.geometry("700x400")

# Поле ввода (Entry сам умеет скроллиться по X, если текст длинный)
entry = tk.Entry(root, font=("Arial", 14), width=50)
entry.pack(pady=10)

# Кнопки управления
frame_top = tk.Frame(root)
frame_top.pack(pady=5)

btn_lang = tk.Button(frame_top, text="LANG: RU", width=10, command=change_lang)
btn_lang.pack(side=tk.LEFT, padx=5)

btn_shift = tk.Button(frame_top, text="Shift", width=10, command=toggle_shift)
btn_shift.pack(side=tk.LEFT, padx=5)

btn_back = tk.Button(frame_top, text="<-", width=5, command=press_backspace)
btn_back.pack(side=tk.LEFT, padx=5)

btn_send = tk.Button(root, text="ОТПРАВИТЬ ТЕКСТ", bg="lightgreen", command=send_to_window)
btn_send.pack(pady=5)

label_status = tk.Label(root, text="", fg="blue")
label_status.pack()

# --- СОЗДАНИЕ КНОПОК КЛАВИАТУРЫ ---
# Мы создаем списки, чтобы хранить ссылки на кнопки и потом менять им текст
buttons_row1 = []
buttons_row2 = []
buttons_row3 = []
buttons_row4 = []

# Ряд 1 (Цифры и Ё)
frame_r1 = tk.Frame(root)
frame_r1.pack(pady=2)
chars_r1 = ['ё','1','2','3','4','5','6','7','8','9','0','-','=']
for c in chars_r1:
    b = tk.Button(frame_r1, text=c, width=4, height=2, command=lambda s=c: press_key(s))
    b.pack(side=tk.LEFT, padx=2)
    buttons_row1.append(b)

# Ряд 2 (ЙЦУКЕН...) - с отступом слева
frame_r2 = tk.Frame(root)
frame_r2.pack(pady=2)
tk.Label(frame_r2, text="", width=2).pack(side=tk.LEFT) # Отступ
chars_r2 = ['й','ц','у','к','е','н','г','ш','щ','з','х','ъ','\\']
for c in chars_r2:
    b = tk.Button(frame_r2, text=c, width=4, height=2, command=lambda s=c: press_key(s))
    b.pack(side=tk.LEFT, padx=2)
    buttons_row2.append(b)

# Ряд 3 (ФЫВА...) - с большим отступом
frame_r3 = tk.Frame(root)
frame_r3.pack(pady=2)
tk.Label(frame_r3, text="", width=4).pack(side=tk.LEFT) # Отступ
chars_r3 = ['ф','ы','в','а','п','р','о','л','д','ж','э','/']
for c in chars_r3:
    b = tk.Button(frame_r3, text=c, width=4, height=2, command=lambda s=c: press_key(s))
    b.pack(side=tk.LEFT, padx=2)
    buttons_row3.append(b)

# Ряд 4 (ЯЧСМ...) - с еще большим отступом
frame_r4 = tk.Frame(root)
frame_r4.pack(pady=2)
tk.Label(frame_r4, text="", width=6).pack(side=tk.LEFT) # Отступ
chars_r4 = ['я','ч','с','м','и','т','ь','б','ю','.']
for c in chars_r4:
    b = tk.Button(frame_r4, text=c, width=4, height=2, command=lambda s=c: press_key(s))
    b.pack(side=tk.LEFT, padx=2)
    buttons_row4.append(b)

# Пробел
tk.Button(root, text="SPACE", width=40, command=press_space).pack(pady=10)

# Запуск
root.mainloop()