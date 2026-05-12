import tkinter as tk
from tkinter import ttk, messagebox

# ===== Палітра основної програми =====
BG = "#F4F1EA"
PANEL = "#E6DED1"
HEADER = "#3F4A4A"
BUTTON = "#6F7D75"
BUTTON_HOVER = "#5E6A63"
SECOND_BUTTON = "#A89F91"
TEXT = "#2E2E2E"
WHITE = "#FFFFFF"

def open_add_window(root, title, execute_sql, update):
    add_window = tk.Toplevel(root)
    add_window.title(title)
    add_window.geometry("480x520")
    add_window.resizable(False, False)
    add_window.configure(bg=BG)

    # ===== Заголовок =====
    header_frame = tk.Frame(add_window, bg=HEADER, pady=15)
    header_frame.pack(fill="x")

    title_label = tk.Label(
        header_frame,
        text=title,
        bg=HEADER,
        fg="white",
        font=("Arial", 16, "bold")
    )
    title_label.pack()

    # ===== Основна форма =====
    form_frame = tk.Frame(add_window, bg=BG, padx=30, pady=25)
    form_frame.pack(fill="both", expand=True)

    # Назва
    tk.Label(
        form_frame,
        text="Назва:",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11)
    ).pack(anchor="w")

    name_entry = tk.Entry(
        form_frame,
        font=("Arial", 11),
        bg=WHITE,
        fg=TEXT,
        relief="solid",
        bd=1
    )
    name_entry.pack(fill="x", pady=(4, 12))

    # Опис
    tk.Label(
        form_frame,
        text="Опис:",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11)
    ).pack(anchor="w")

    description_entry = tk.Entry(
        form_frame,
        font=("Arial", 11),
        bg=WHITE,
        fg=TEXT,
        relief="solid",
        bd=1
    )
    description_entry.pack(fill="x", pady=(4, 12))

    # Джерело
    tk.Label(
        form_frame,
        text="Джерело:",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11)
    ).pack(anchor="w")

    sources = execute_sql("SELECT DISTINCT name FROM source;", True)

    source_combobox = ttk.Combobox(
        form_frame,
        values=sources,
        state="readonly",
        font=("Arial", 10)
    )
    source_combobox.set("Виберіть джерело")
    source_combobox.pack(fill="x", pady=(4, 12))

    # Кількість
    tk.Label(
        form_frame,
        text="Кількість:",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11)
    ).pack(anchor="w")

    quantity_entry = tk.Entry(
        form_frame,
        font=("Arial", 11),
        bg=WHITE,
        fg=TEXT,
        relief="solid",
        bd=1
    )
    quantity_entry.pack(fill="x", pady=(4, 12))

    # Вага
    tk.Label(
        form_frame,
        text="Вага:",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11)
    ).pack(anchor="w")

    weight_entry = tk.Entry(
        form_frame,
        font=("Arial", 11),
        bg=WHITE,
        fg=TEXT,
        relief="solid",
        bd=1
    )
    weight_entry.pack(fill="x", pady=(4, 12))

    # Розмір
    tk.Label(
        form_frame,
        text="Розмір:",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11)
    ).pack(anchor="w")

    size_entry = tk.Entry(
        form_frame,
        font=("Arial", 11),
        bg=WHITE,
        fg=TEXT,
        relief="solid",
        bd=1
    )
    size_entry.pack(fill="x", pady=(4, 18))

    # ===== Обробник кнопки Зберегти =====
    def save_object():
        name = name_entry.get()
        description = description_entry.get()
        source = source_combobox.get()
        quantity = quantity_entry.get()
        weight = weight_entry.get()
        size = size_entry.get()

        if not name:
            messagebox.showerror("Помилка", "Поле 'Назва' не може бути порожнім")
            return

        result = execute_sql("SELECT source_id FROM source WHERE name like '%" + source + "%';", True)
        source_id = 0

        if result:
            source_id = result[0][0]
        else:
            messagebox.showerror("Помилка", "Джерело не знайдено")
            return

        sql = ("INSERT INTO object (name, description, source_id, count, weight, size) VALUES("
               + "'" + name + "',"
               + "'" + description + "',"
               + str(source_id) + ","
               + str(quantity) + ","
               + str(weight) + ","
               + str(size) + ");")
        print(sql)
        execute_sql(sql, is_select=False)
        update()

        messagebox.showinfo("Успіх", "Об’єкт успішно додано")
        add_window.destroy()

    # ===== Кнопки =====
    button_frame = tk.Frame(add_window, bg=PANEL, pady=3)
    button_frame.pack(fill="x")

    save_btn = tk.Button(
        button_frame,
        text="Зберегти",
        bg=BUTTON,
        fg="white",
        activebackground=BUTTON_HOVER,
        activeforeground="white",
        relief="flat",
        font=("Arial", 10, "bold"),
        padx=25,
        #pady=12,
        command=save_object
    )
    save_btn.pack(side="left", padx=(100, 15))

    cancel_btn = tk.Button(
        button_frame,
        text="Скасувати",
        bg=SECOND_BUTTON,
        fg="white",
        activebackground="#8F8679",
        activeforeground="white",
        relief="flat",
        font=("Arial", 10, "bold"),
        padx=25,
        #pady=12,
        command=add_window.destroy
    )
    cancel_btn.pack(side="left")

    add_window.transient(root)
    add_window.grab_set()
    add_window.focus_set()