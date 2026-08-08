# Notepad

A lightweight text editor built with Python's Tkinter — a clean rebuild of the classic Windows Notepad, with a few extras.

## Features

- New / Open / Save / Save As
- Unsaved-changes tracking — title bar shows `*` and prompts before you lose work
- Cut, Copy, Paste, Select All, Undo, Redo
- Find & Replace
- Word wrap toggle
- Adjustable font size
- Light / Dark / Solarized themes, plus custom text and background color pickers
- Status bar showing line, column, and character count
- Keyboard shortcuts for every common action

## Screenshot

![Notepad screenshot](screenshots/notepad.png)

_Take a screenshot of the app running, save it as `notepad.png` inside a `screenshots/` folder in the repo root, and commit it. The line above will then render automatically on GitHub — it must be a path relative to the repo, never a local path like `C:\Users\...`._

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

- [ ] Multiple tabs
- [ ] Syntax highlighting for common file types
- [ ] Recent files list

## License

MIT — see [LICENSE](LICENSE).- Python 3.10+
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
