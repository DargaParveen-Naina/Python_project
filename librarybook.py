import tkinter as tk
from tkinter import messagebox
import mysql.connector

# ------------------- DATABASE CONNECTION ------------------- #

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # change if your MySQL user is different
        password="naina#parveen@2506",        # add MySQL password if you have one
        database="library_datab"
    )

# ------------------- LOGIN FUNCTION ------------------- #

def login_user():
    username = username_entry.get()
    password = password_entry.get()

    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM users WHERE username=%s AND password=%s",
                (username, password))
    result = cur.fetchone()

    con.close()

    if result:
        messagebox.showinfo("Success", "Login Successful!")
        login_window.destroy()
        open_main_window()
    else:
        messagebox.showerror("Error", "Invalid username or password")


# ------------------- BOOK MANAGER FUNCTIONS ------------------- #

def load_books():
    list_box.delete(0, tk.END)

    con = connect_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM books")
    books = cur.fetchall()
    con.close()

    if not books:
        list_box.insert(tk.END, "No books found")
        return

    for b in books:
        list_box.insert(tk.END, f"ID:{b[0]} | {b[1]} - {b[2]} ({b[3]})")

def add_book():
    title = title_entry.get()
    author = author_entry.get()
    year = year_entry.get()

    if not title or not author or not year:
        messagebox.showerror("Error", "All fields are required")
        return

    if not year.isdigit():
        messagebox.showerror("Error", "Year must be a number")
        return

    con = connect_db()
    cur = con.cursor()
    cur.execute("INSERT INTO books(title, author, year) VALUES(%s,%s,%s)",
                (title, author, year))
    con.commit()
    con.close()

    messagebox.showinfo("Success", "Book added successfully")
    title_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)

def search_book():
    list_box.delete(0, tk.END)
    title = search_entry.get().lower()

    con = connect_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM books WHERE LOWER(title)=%s", (title,))
    books = cur.fetchall()
    con.close()

    if books:
        for b in books:
            list_box.insert(tk.END, f"FOUND ➜ ID:{b[0]} | {b[1]} - {b[2]} ({b[3]})")
    else:
        list_box.insert(tk.END, "Book not found")

def delete_book():
    book_id = delete_entry.get()

    if not book_id.isdigit():
        messagebox.showerror("Error", "Enter valid ID")
        return

    con = connect_db()
    cur = con.cursor()
    cur.execute("DELETE FROM books WHERE id=%s", (book_id,))
    con.commit()

    if cur.rowcount > 0:
        messagebox.showinfo("Success", "Book deleted")
    else:
        messagebox.showerror("Error", "Book ID not found")

    con.close()
    load_books()

def update_book():
    book_id = update_id_entry.get()
    new_title = update_title_entry.get()
    new_author = update_author_entry.get()
    new_year = update_year_entry.get()

    if not book_id.isdigit():
        messagebox.showerror("Error", "Enter valid ID")
        return

    con = connect_db()
    cur = con.cursor()

    if new_title:
        cur.execute("UPDATE books SET title=%s WHERE id=%s", (new_title, book_id))

    if new_author:
        cur.execute("UPDATE books SET author=%s WHERE id=%s", (new_author, book_id))

    if new_year:
        if not new_year.isdigit():
            messagebox.showerror("Error", "Year must be number")
            return
        cur.execute("UPDATE books SET year=%s WHERE id=%s", (new_year, book_id))

    con.commit()

    if cur.rowcount > 0:
        messagebox.showinfo("Success", "Book updated")
    else:
        messagebox.showerror("Error", "Book ID not found")

    con.close()
    load_books()


# ------------------- MAIN APPLICATION WINDOW ------------------- #

def open_main_window():
    global title_entry, author_entry, year_entry
    global search_entry, delete_entry
    global update_id_entry, update_title_entry, update_author_entry, update_year_entry
    global list_box

    root = tk.Tk()
    root.title("Library Book Manager - Tkinter + MySQL")
    root.geometry("650x700")

    tk.Label(root, text="📘 Add Book", font=("Arial", 14)).pack()

    tk.Label(root, text="Title").pack()
    title_entry = tk.Entry(root)
    title_entry.pack()

    tk.Label(root, text="Author").pack()
    author_entry = tk.Entry(root)
    author_entry.pack()

    tk.Label(root, text="Year").pack()
    year_entry = tk.Entry(root)
    year_entry.pack()

    tk.Button(root, text="Add Book", command=add_book, bg="lightgreen").pack(pady=5)

    tk.Label(root, text="🔍 Search Book by Title").pack()
    search_entry = tk.Entry(root)
    search_entry.pack()
    tk.Button(root, text="Search", command=search_book, bg="lightblue").pack(pady=5)

    tk.Label(root, text="🗑 Delete Book (Enter ID)").pack()
    delete_entry = tk.Entry(root)
    delete_entry.pack()
    tk.Button(root, text="Delete Book", command=delete_book, bg="tomato").pack(pady=5)

    tk.Label(root, text="✏️ Update Book").pack()

    tk.Label(root, text="Book ID").pack()
    update_id_entry = tk.Entry(root)
    update_id_entry.pack()

    tk.Label(root, text="New Title").pack()
    update_title_entry = tk.Entry(root)
    update_title_entry.pack()

    tk.Label(root, text="New Author").pack()
    update_author_entry = tk.Entry(root)
    update_author_entry.pack()

    tk.Label(root, text="New Year").pack()
    update_year_entry = tk.Entry(root)
    update_year_entry.pack()

    tk.Button(root, text="Update Book", command=update_book, bg="orange").pack(pady=5)

    tk.Label(root, text="📚 All Books").pack()
    list_box = tk.Listbox(root, width=80, height=12)
    list_box.pack()

    tk.Button(root, text="Show All Books", command=load_books, bg="yellow").pack(pady=10)

    root.mainloop()


# ------------------- LOGIN WINDOW ------------------- #

login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("350x250")

tk.Label(login_window, text="Login", font=("Arial", 18)).pack(pady=10)

tk.Label(login_window, text="Username").pack()
username_entry = tk.Entry(login_window)
username_entry.pack()

tk.Label(login_window, text="Password").pack()
password_entry = tk.Entry(login_window, show="*")
password_entry.pack()

tk.Button(login_window, text="Login", command=login_user, bg="lightgreen").pack(pady=10)

login_window.mainloop()

