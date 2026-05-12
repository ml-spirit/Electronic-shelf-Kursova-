import tkinter as tk
from tkinter import ttk
import psycopg2
from Add_Object import open_add_window
from tkinter import messagebox

rows = []
find_text = ""
find_column = "Усі"
object_select_sql = "SELECT o.object_id, o.name, o.description, s.name, o.count, o.weight, o.size, o.cell_id FROM object o JOIN source s ON o.source_id = s.source_id"
current_object_id = 0

def show_table():
    global rows
    global tree

    for item in tree.get_children():
        tree.delete(item)

    for row in rows:
        tree.insert("", "end", values=row)

def execute_sql(sql, is_select = True):
    global rows

    try:
        connection = psycopg2.connect(
            host="localhost",
            database="E-Shelf",
            user="postgres",
            password="Masha#2007",
            port="5432"
        )

        if connection:
            status_label.config(text="Статус: Підключено до бази даних")
        else:
            status_label.config(text="Статус: Немає підключення до бази даних")
            return None

        cursor = connection.cursor()
        cursor.execute(sql)
        if is_select:
            result = cursor.fetchall()
        else:
            connection.commit()
            result = None
        cursor.close()
        connection.close()

        if is_select:
            rows = result

        return result

    except Exception as e:
        status_label.config(text="Статус: Невідома помилка з базою даних")
        return None

def update():
    global find_text
    global find_column
    request = object_select_sql + ";"

    match find_column:
        case "ID":
            request = object_select_sql + " WHERE o.object_id = " + find_text + ";"
        case "Назва":
            request = object_select_sql + " WHERE o.name like '%" + find_text + "%';"
        case "Опис":
            request = object_select_sql + " WHERE o.description like '%" + find_text + "%';"
        case "Кількість":
            request = object_select_sql + " WHERE o.count = " + find_text + ";"
        case "Вага":
            request = object_select_sql + " WHERE o.weight = " + find_text + ";"
        case "Розмір":
            request = object_select_sql + " WHERE o.size = " + find_text + ";"

    result = execute_sql(request)
    show_table()
    return result

root = tk.Tk()
root.title("Електронна шафа")
root.geometry("950x600")
root.minsize(850, 520)

# ===== Палітра стриманих кольорів =====
BG = "#F4F1EA"          # світлий бежевий
PANEL = "#E6DED1"       # теплий сірий
HEADER = "#3F4A4A"      # темний сіро-зелений
BUTTON = "#6F7D75"      # приглушений зелений
BUTTON_TEXT = "#FFFFFF"
TEXT = "#2E2E2E"
WHITE = "#FFFFFF"
BORDER = "#C8BFB2"

root.configure(bg=BG)

# ===== Стилі ttk =====
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=TEXT,
    rowheight=28,
    fieldbackground=WHITE,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=HEADER,
    foreground="white",
    font=("Arial", 10, "bold")
)

style.configure(
    "TCombobox",
    fieldbackground=WHITE,
    background=WHITE,
    font=("Arial", 10)
)

# ===== Заголовок =====
header_frame = tk.Frame(root, bg=HEADER, pady=15)
header_frame.pack(fill="x")

title_label = tk.Label(
    header_frame,
    text="ЕЛЕКТРОННА ШАФА",
    bg=HEADER,
    fg="white",
    font=("Arial", 20, "bold")
)
title_label.pack()

subtitle_label = tk.Label(
    header_frame,
    text="Система обліку та пошуку дрібних предметів",
    bg=HEADER,
    fg="#DADADA",
    font=("Arial", 11)
)
subtitle_label.pack()

# ===== Панель кнопок =====
button_frame = tk.Frame(root, bg=PANEL, pady=10)
button_frame.pack(fill="x")

def on_add():
    open_add_window(root, "ДОДАТИ НОВИЙ ОБ’ЄКТ", execute_sql, update)

btn_add = tk.Button(
        button_frame,
        text="Додати",
        bg=BUTTON,
        fg=BUTTON_TEXT,
        activebackground="#5E6A63",
        activeforeground="white",
        relief="flat",
        font=("Arial", 10, "bold"),
        padx=18,
        pady=6,
        cursor="hand2",
        command=on_add
    )
btn_add.pack(side="left", padx=8)

def on_delete():
    global current_object_id

    result = messagebox.askyesno(
        "Підтвердження",
        "Ви дійсно хочете видалити об'єкт?"
    )

    if not result:
        return 0

    if current_object_id != 0:
        sql = "DELETE FROM object WHERE object_id = " + str(current_object_id) + ";"
        execute_sql(sql, False)
        update()
        messagebox.showinfo("Успіх", "Об’єкт успішно видалено!")
    return 0

btn_delete = tk.Button(
        button_frame,
        text="Видалити",
        bg=BUTTON,
        fg=BUTTON_TEXT,
        activebackground="#5E6A63",
        activeforeground="white",
        relief="flat",
        font=("Arial", 10, "bold"),
        padx=18,
        pady=6,
        cursor="hand2",
        command=on_delete
    )
btn_delete.pack(side="left", padx=8)

btn_update = tk.Button(
        button_frame,
        text="Оновити",
        bg=BUTTON,
        fg=BUTTON_TEXT,
        activebackground="#5E6A63",
        activeforeground="white",
        relief="flat",
        font=("Arial", 10, "bold"),
        padx=18,
        pady=6,
        cursor="hand2",
        command=update
    )
btn_update.pack(side="left", padx=8)

# ===== Панель пошуку =====
search_frame = tk.Frame(root, bg=BG, pady=12, padx=15)
search_frame.pack(fill="x")

tk.Label(
    search_frame,
    text="Пошук:",
    bg=BG,
    fg=TEXT,
    font=("Arial", 11)
).pack(side="left")

def on_key(event):
    global find_text
    find_text = event.widget.get()

search_entry = tk.Entry(
    search_frame,
    width=35,
    font=("Arial", 11),
    bg=WHITE,
    fg=TEXT,
    relief="solid",
    bd=1
)
search_entry.bind("<KeyRelease>", on_key)
search_entry.pack(side="left", padx=8)

tk.Label(
    search_frame,
    text="Колонка:",
    bg=BG,
    fg=TEXT,
    font=("Arial", 11)
).pack(side="left", padx=(20, 5))

find_filter = ttk.Combobox(
    search_frame,
    values=["Усі", "ID", "Назва", "Опис", "Кількість", "Вага", "Розмір"],
    width=15,
    state="readonly"
)

def on_select(event):
    global find_column
    find_column = event.widget.get()

find_filter.set("Усі")
find_filter.bind("<<ComboboxSelected>>", on_select)
find_filter.pack(side="left", padx=5)

find_btn = tk.Button(
    search_frame,
    text="Знайти",
    bg=BUTTON,
    fg=BUTTON_TEXT,
    activebackground="#5E6A63",
    activeforeground="white",
    relief="flat",
    font=("Arial", 10, "bold"),
    padx=15,
    pady=5,
    command=update
)
find_btn.pack(side="left", padx=8)

def on_clear():
    global find_text
    find_text = ""
    search_entry.delete(0, tk.END)
    execute_sql(object_select_sql + ";")
    update()

reset_btn = tk.Button(
    search_frame,
    text="Скинути",
    bg="#A89F91",
    fg="white",
    activebackground="#8F8679",
    activeforeground="white",
    relief="flat",
    font=("Arial", 10, "bold"),
    padx=15,
    pady=5,
    command=on_clear
)
reset_btn.pack(side="left", padx=5)

# ===== Таблиця предметів =====
table_frame = tk.LabelFrame(
    root,
    text="Список предметів",
    bg=BG,
    fg=TEXT,
    font=("Arial", 11, "bold"),
    padx=10,
    pady=10,
    bd=1,
    relief="solid"
)
table_frame.pack(fill="both", expand=True, padx=15, pady=5)

columns = ("object_id", "name", "description", "source", "count", "weight", "size")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

tree.heading("object_id", text="ID")
tree.heading("name", text="Назва")
tree.heading("description", text="Опис")
tree.heading("source", text="Джерело")
tree.heading("count", text="Кількість")
tree.heading("weight", text="Вага")
tree.heading("size", text="Розмір")

tree.column("object_id", width=50, anchor="center")
tree.column("name", width=160)
tree.column("description", width=230)
tree.column("source", width=110)
tree.column("count", width=110, anchor="center")
tree.column("weight", width=110, anchor="center")
tree.column("size", width=120, anchor="center")

scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ===== Детальна інформація =====
details_frame = tk.Frame(root, bg=PANEL, padx=15, pady=10)
details_frame.pack(fill="x", padx=15, pady=8)

details_label = tk.Label(
    details_frame,
    text="Детальна інформація: Назва: None | Місце: None",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 10)
)
details_label.pack(anchor="w")

# ===== Статус =====
status_frame = tk.Frame(root, bg=HEADER, padx=12, pady=6)
status_frame.pack(fill="x", side="bottom")

status_label = tk.Label(
    status_frame,
    text="",
    bg=HEADER,
    fg="#DFF2E1",
    font=("Arial", 10, "bold"),
    anchor="w"
)
status_label.pack(fill="x")

# ===== Оновлення детальної інформації при виборі рядка =====
def show_details(event):
    global current_object_id
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        current_object_id = int(values[0])
        details_label.config(
            text=f"Детальна інформація: Назва: {values[1]} | "
                 f"Місце: {values[7]}"
        )
    else:
        current_object_id = 0

# ===== База даних =====
execute_sql(object_select_sql + ";")
update()

tree.bind("<<TreeviewSelect>>", show_details)

root.mainloop()