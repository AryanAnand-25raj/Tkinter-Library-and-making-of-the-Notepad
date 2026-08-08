"""
Notepad — a lightweight text editor built with Python's Tkinter.

Features:
    - New / Open / Save / Save As
    - Unsaved-changes tracking (asterisk in title, exit confirmation)
    - Cut / Copy / Paste / Select All / Undo / Redo
    - Find & Replace
    - Word wrap toggle
    - Font size control
    - Light / Dark / Solarized themes, plus custom text and background color pickers
    - Status bar (line/column, character count)
    - Keyboard shortcuts (Ctrl+N/O/S/Z/Y/F, etc.)

Run:
    python notepad.py
"""

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, colorchooser


class Notepad:
    DEFAULT_FONT_SIZE = 14
    UNTITLED = "Untitled"

    THEMES = {
        "Light": {
            "bg": "#ffffff",
            "fg": "#1e1e1e",
            "insertbackground": "#1e1e1e",
            "select_bg": "#cce4ff",
            "status_bg": "#f0f0f0",
            "status_fg": "#333333",
        },
        "Dark": {
            "bg": "#1e1e1e",
            "fg": "#e6e6e6",
            "insertbackground": "#e6e6e6",
            "select_bg": "#3a3d41",
            "status_bg": "#252526",
            "status_fg": "#cccccc",
        },
        "Solarized": {
            "bg": "#fdf6e3",
            "fg": "#657b83",
            "insertbackground": "#657b83",
            "select_bg": "#eee8d5",
            "status_bg": "#eee8d5",
            "status_fg": "#586e75",
        },
    }

    def __init__(self, root: tk.Tk):
        self.root = root
        self.file_path: str | None = None
        self.font_size = self.DEFAULT_FONT_SIZE
        self.is_modified = False
        self.theme_name = "Light"

        self._configure_window()
        self._build_text_area()
        self._build_status_bar()
        self._build_menu()
        self._bind_shortcuts()
        self._bind_events()

        self._update_title()
        self._update_status_bar()
        self.apply_theme(self.theme_name)



    def _configure_window(self):
        self.root.title(f"{self.UNTITLED} - Notepad")
        self.root.geometry("900x650")
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)

    def _build_text_area(self):
        self.text_area = tk.Text(
            self.root,
            wrap="word",
            undo=True,
            font=("Consolas", self.font_size),
            padx=10,
            pady=10,
        )
        self.text_area.pack(fill="both", expand=True, side="top")

    def _build_status_bar(self):
        self.status_bar = tk.Label(
            self.root, text="", anchor="e", relief="sunken", bd=1
        )
        self.status_bar.pack(fill="x", side="bottom")

    def _build_menu(self):
        menu_bar = tk.Menu(self.root)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="New", accelerator="Ctrl+N", command=self.new_file)
        file_menu.add_command(label="Open...", accelerator="Ctrl+O", command=self.open_file)
        file_menu.add_command(label="Save", accelerator="Ctrl+S", command=self.save_file)
        file_menu.add_command(label="Save As...", accelerator="Ctrl+Shift+S", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app)

        edit_menu = tk.Menu(menu_bar, tearoff=0)
        edit_menu.add_command(label="Undo", accelerator="Ctrl+Z", command=self.text_area.edit_undo)
        edit_menu.add_command(label="Redo", accelerator="Ctrl+Y", command=self.text_area.edit_redo)
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", accelerator="Ctrl+X", command=lambda: self.text_area.event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", accelerator="Ctrl+C", command=lambda: self.text_area.event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", accelerator="Ctrl+V", command=lambda: self.text_area.event_generate("<<Paste>>"))
        edit_menu.add_command(label="Select All", accelerator="Ctrl+A", command=self.select_all)
        edit_menu.add_separator()
        edit_menu.add_command(label="Find & Replace...", accelerator="Ctrl+F", command=self.find_replace)

        view_menu = tk.Menu(menu_bar, tearoff=0)
        self.word_wrap_var = tk.BooleanVar(value=True)
        view_menu.add_checkbutton(
            label="Word Wrap", variable=self.word_wrap_var, command=self.toggle_word_wrap
        )
        view_menu.add_command(label="Increase Font Size", accelerator="Ctrl+=", command=lambda: self.change_font_size(1))
        view_menu.add_command(label="Decrease Font Size", accelerator="Ctrl+-", command=lambda: self.change_font_size(-1))
        view_menu.add_separator()

        theme_menu = tk.Menu(view_menu, tearoff=0)
        self.theme_var = tk.StringVar(value=self.theme_name)
        for name in self.THEMES:
            theme_menu.add_radiobutton(
                label=name,
                variable=self.theme_var,
                value=name,
                command=lambda n=name: self.apply_theme(n),
            )
        view_menu.add_cascade(label="Theme", menu=theme_menu)

        view_menu.add_command(label="Text Color...", command=self.pick_text_color)
        view_menu.add_command(label="Background Color...", command=self.pick_background_color)

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)

        menu_bar.add_cascade(label="File", menu=file_menu)
        menu_bar.add_cascade(label="Edit", menu=edit_menu)
        menu_bar.add_cascade(label="View", menu=view_menu)
        menu_bar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menu_bar)

    def _bind_shortcuts(self):
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-S>", lambda e: self.save_as_file())
        self.root.bind("<Control-f>", lambda e: self.find_replace())
        self.root.bind("<Control-a>", lambda e: self.select_all())
        self.root.bind("<Control-equal>", lambda e: self.change_font_size(1))
        self.root.bind("<Control-minus>", lambda e: self.change_font_size(-1))

    def _bind_events(self):
        self.text_area.bind("<<Modified>>", self._on_text_modified)
        self.text_area.bind("<KeyRelease>", lambda e: self._update_status_bar())
        self.text_area.bind("<ButtonRelease>", lambda e: self._update_status_bar())


    def _on_text_modified(self, event=None):
        if self.text_area.edit_modified():
            self.is_modified = True
            self._update_title()
            self.text_area.edit_modified(False)

    def _update_title(self):
        name = self.file_path if self.file_path else self.UNTITLED
        marker = "*" if self.is_modified else ""
        self.root.title(f"{marker}{name} - Notepad")

    def _update_status_bar(self):
        index = self.text_area.index(tk.INSERT)
        line, col = index.split(".")
        char_count = len(self.text_area.get("1.0", "end-1c"))
        self.status_bar.config(
            text=f"Line {line}, Column {int(col) + 1}   |   {char_count} characters"
        )

    def _confirm_discard_changes(self) -> bool:
        """Returns True if it's OK to proceed (discard/save handled)."""
        if not self.is_modified:
            return True
        response = messagebox.askyesnocancel(
            "Unsaved Changes", "You have unsaved changes. Save before continuing?"
        )
        if response is None:
            return False
        if response:
            self.save_file()
            return not self.is_modified
        return True

    def new_file(self):
        if not self._confirm_discard_changes():
            return
        self.text_area.delete("1.0", tk.END)
        self.file_path = None
        self.is_modified = False
        self._update_title()
        self._update_status_bar()

    def open_file(self):
        if not self._confirm_discard_changes():
            return
        file_path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
        except OSError as exc:
            messagebox.showerror("Error Opening File", str(exc))
            return
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert(tk.END, content)
        self.file_path = file_path
        self.is_modified = False
        self._update_title()
        self._update_status_bar()

    def save_file(self):
        if self.file_path:
            self._write_to_path(self.file_path)
        else:
            self.save_as_file()

    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
        )
        if file_path:
            self._write_to_path(file_path)

    def _write_to_path(self, path: str):
        try:
            content = self.text_area.get("1.0", tk.END)
            with open(path, "w", encoding="utf-8") as file:
                file.write(content)
        except OSError as exc:
            messagebox.showerror("Error Saving File", str(exc))
            return
        self.file_path = path
        self.is_modified = False
        self._update_title()

    def exit_app(self):
        if self._confirm_discard_changes():
            self.root.destroy()


    def select_all(self):
        self.text_area.tag_add("sel", "1.0", tk.END)
        return "break"

    def find_replace(self):
        find_text = simpledialog.askstring("Find", "Find what:")
        if not find_text:
            return
        replace_text = simpledialog.askstring("Replace", "Replace with:") or ""

        content = self.text_area.get("1.0", tk.END)
        occurrences = content.count(find_text)
        if occurrences == 0:
            messagebox.showinfo("Find & Replace", f'"{find_text}" not found.')
            return

        new_content = content.replace(find_text, replace_text)
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert("1.0", new_content.rstrip("\n") + "\n" if new_content.endswith("\n") else new_content)
        self.is_modified = True
        self._update_title()
        messagebox.showinfo("Find & Replace", f"Replaced {occurrences} occurrence(s).")


    def toggle_word_wrap(self):
        self.text_area.config(wrap="word" if self.word_wrap_var.get() else "none")

    def change_font_size(self, delta: int):
        self.font_size = max(6, self.font_size + delta)
        self.text_area.config(font=("Consolas", self.font_size))

    def apply_theme(self, name: str):
        theme = self.THEMES.get(name)
        if not theme:
            return
        self.theme_name = name
        self.theme_var.set(name)

        self.text_area.config(
            bg=theme["bg"],
            fg=theme["fg"],
            insertbackground=theme["insertbackground"],
            selectbackground=theme["select_bg"],
        )
        self.status_bar.config(bg=theme["status_bg"], fg=theme["status_fg"])
        self.root.config(bg=theme["status_bg"])

    def pick_text_color(self):
        color = colorchooser.askcolor(title="Choose Text Color")[1]
        if color:
            self.text_area.config(fg=color, insertbackground=color)

    def pick_background_color(self):
        color = colorchooser.askcolor(title="Choose Background Color")[1]
        if color:
            self.text_area.config(bg=color)

    def show_about(self):
        messagebox.showinfo(
            "About Notepad",
            "Notepad\nA lightweight text editor built with Python and Tkinter.",
        )


def main():
    root = tk.Tk()
    Notepad(root)
    root.mainloop()


if __name__ == "__main__":
    main()