# Notepad

A lightweight text editor built with Python's Tkinter — a clean rebuild of the classic Windows Notepad, with a few extras.

## Features

- New / Open / Save / Save As
- Unsaved-changes tracking — title bar shows `*` and prompts before you lose work
- Cut, Copy, Paste, Select All, Undo, Redo
- Find & Replace
- Word wrap toggle
- Adjustable font size
- Status bar showing line, column, and character count
- Keyboard shortcuts for every common action

## Screenshot

_Add a screenshot here — take one of the app running and drop it in a `screenshots/` folder, then reference it:_
`![Notepad screenshot](screenshots/notepad.png)`

## Requirements

- Python 3.10+
- Tkinter (bundled with standard Python installs on Windows/macOS; on Linux install via `sudo apt install python3-tk`)

No external dependencies — pure standard library.

## Usage

```bash
git clone https://github.com/AryanAnand-25raj/notepad.git
cd notepad
python notepad.py
```

## Keyboard Shortcuts

| Action        | Shortcut         |
|---------------|-------------------|
| New           | `Ctrl+N`          |
| Open          | `Ctrl+O`          |
| Save          | `Ctrl+S`          |
| Save As       | `Ctrl+Shift+S`     |
| Find & Replace| `Ctrl+F`          |
| Select All    | `Ctrl+A`          |
| Increase Font | `Ctrl+=`          |
| Decrease Font | `Ctrl+-`          |

## Project Structure

```
notepad/
├── notepad.py      # Application source
├── README.md
├── LICENSE
└── .gitignore
```

## Roadmap

- [ ] Dark mode
- [ ] Multiple tabs
- [ ] Syntax highlighting for common file types
- [ ] Recent files list

## License

MIT — see [LICENSE](LICENSE).
