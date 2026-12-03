# PC Shutdown Timer

A lightweight Windows desktop application for scheduling automatic PC shutdowns.

## Features

- Schedule shutdown using hours, minutes and seconds
- Cancel a scheduled shutdown
- Input validation and error handling
- Simple dark-themed graphical interface
- Custom application icon
- Standalone Windows application

## Technologies

- Python
- CustomTkinter
- Subprocess
- PyInstaller

## Running from source

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Project structure

```text
PC_Shutdown/
├── assets/
│   └── icon.ico
├── main.py
├── app.py
├── shutdown.py
├── requirements.txt
└── README.md
```

## Planned features

- Live countdown timer
- Scheduled shutdown time display
- Quick timer presets
- Restart option
- Improved application state management

## Platform

Windows