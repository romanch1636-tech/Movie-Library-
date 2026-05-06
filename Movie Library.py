import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "movies.json"

movies = []


def load_data():
    global movies
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                movies = json.load(f)
        except (json.JSONDecodeError, IOError):
            messagebox.showerror("Ошибка", "Не удалось загрузить movies.json")
            movies = []


def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(movies, f, ensure_ascii=False, indent=4)
    except IOError:
        messagebox.showerror("Ошибка", "Не удалось сохранить данные в файл")


def update_listbox():
    listbox.delete(0, tk.END)
    genre_filter = filter_genre_var.get().strip().lower()
    year_filter = filter_year_var.get().strip()

    for m in movies:
        if genre_filter and m["genre"].lower() != genre_filter:
            continue
        if year_filter:
            try:
                if m["year"] != int(year_filter):
                    continue
            except:
                pass
        line = f"{m['title']} | {m['genre']} | {m['year']} | {m['rating']}"
        listbox.insert(tk.END, line)


def add_movie():
    title = title_var.get().strip()
    genre = genre_var.get().strip()
    year_str = year_var.get().strip()
    rating_str = rating_var.get().strip()

    if not title or not genre:
        messagebox.showwarning("Ошибка", "Название и жанр не могут быть пустыми")
        return

    try:
        year = int(year_str)
        if year < 1888 or year > 2100:
            raise ValueError
    except:
        messagebox.showwarning("Ошибка", "Год должен быть целым числом (1888-2100)")
        return

    try:
        rating = float(rating_str)
        if rating < 0 or rating > 10:
            raise ValueError
    except:
        messagebox.showwarning("Ошибка", "Рейтинг – число от 0 до 10")
        return

    movies.append({"title": title, "genre": genre, "year": year, "rating": rating})
    save_data()
    title_var.set("")
    genre_var.set("")
    year_var.set("")
    rating_var.set("")
    update_listbox()


def reset_filters():
    filter_genre_var.set("")
    filter_year_var.set("")
    update_listbox()


load_data()

window = tk.Tk()
window.title("Личная кинотека (с JSON)")
window.geometry("600x450")

frame_input = tk.LabelFrame(window, text="Добавить фильм", padx=10, pady=5)
frame_input.pack(fill=tk.X, padx=10, pady=5)

tk.Label(frame_input, text="Название:").grid(row=0, column=0, sticky="w")
title_var = tk.StringVar()
tk.Entry(frame_input, textvariable=title_var, width=30).grid(row=0, column=1, padx=5)

tk.Label(frame_input, text="Жанр:").grid(row=1, column=0, sticky="w")
genre_var = tk.StringVar()
tk.Entry(frame_input, textvariable=genre_var, width=30).grid(row=1, column=1, padx=5)

tk.Label(frame_input, text="Год выпуска:").grid(row=2, column=0, sticky="w")
year_var = tk.StringVar()
tk.Entry(frame_input, textvariable=year_var, width=30).grid(row=2, column=1, padx=5)

tk.Label(frame_input, text="Рейтинг (0-10):").grid(row=3, column=0, sticky="w")
rating_var = tk.StringVar()
tk.Entry(frame_input, textvariable=rating_var, width=30).grid(row=3, column=1, padx=5)

tk.Button(frame_input, text="Добавить фильм", command=add_movie).grid(row=4, column=0, columnspan=2, pady=5)

frame_filter = tk.LabelFrame(window, text="Фильтрация", padx=10, pady=5)
frame_filter.pack(fill=tk.X, padx=10, pady=5)

tk.Label(frame_filter, text="Жанр:").grid(row=0, column=0)
filter_genre_var = tk.StringVar()
genre_filter_entry = tk.Entry(frame_filter, textvariable=filter_genre_var, width=15)
genre_filter_entry.grid(row=0, column=1, padx=5)
genre_filter_entry.bind("<KeyRelease>", lambda e: update_listbox())

tk.Label(frame_filter, text="Год:").grid(row=0, column=2)
filter_year_var = tk.StringVar()
year_filter_entry = tk.Entry(frame_filter, textvariable=filter_year_var, width=10)
year_filter_entry.grid(row=0, column=3, padx=5)
year_filter_entry.bind("<KeyRelease>", lambda e: update_listbox())

tk.Button(frame_filter, text="Сбросить", command=reset_filters).grid(row=0, column=4, padx=10)

listbox = tk.Listbox(window, height=15, font=("Courier", 10))
listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

update_listbox()
window.mainloop()
