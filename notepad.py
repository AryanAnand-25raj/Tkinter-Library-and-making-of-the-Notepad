import tkinter as tk
from tkinter import filedialog, messagebox


def new_file():
    text_area.delete("1.0", tk.END)
    window.title("Untitled - Notepad")


def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)
        window.title(f"{file_path} - Notepad")


def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        content = text_area.get("1.0", tk.END)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        window.title(f"{file_path} - Notepad")
        messagebox.showinfo("Saved", "File saved successfully!")


def cut_text():
    text_area.event_generate("<<Cut>>")


def copy_text():
    text_area.event_generate("<<Copy>>")


def paste_text():
    text_area.event_generate("<<Paste>>")


def select_all():
    text_area.tag_add("sel", "1.0", tk.END)


def exit_app():
    window.destroy()


window = tk.Tk()
window.title("Untitled - Notepad")
window.geometry("800x600")

text_area = tk.Text(
    window,
    wrap="word",
    undo=True,
    font=("Arial", 14)
)
text_area.pack(fill="both", expand=True)

menu_bar = tk.Menu(window)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)

edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Cut", command=cut_text)
edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)
edit_menu.add_command(label="Select All", command=select_all)

menu_bar.add_cascade(label="File", menu=file_menu)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

window.config(menu=menu_bar)
window.mainloop()