# Linux System Monitoring Toolkit

A modular command-line toolkit written in Python for monitoring Linux system resources using the `/proc` filesystem.

---

## Features

- Memory Usage Monitor
- Disk Usage Monitor
- Disk Write Statistics
- CPU Read Statistics
- Process Statistics
- Process Tree Explorer
- Top Resource Consuming Processes
- Unified Command Line Interface

---

## Project Structure

```
.
├── toolkit.py
├── Modules
│   ├── memory.py
│   ├── disk.py
│   ├── disk_written.py
│   ├── process_stat.py
│   ├── pid.py
│   ├── readstat.py
│   └── top.py
```

---

## Usage

```bash
python3 toolkit.py memory
python3 toolkit.py disk
python3 toolkit.py process
python3 toolkit.py tree
python3 toolkit.py top
python3 toolkit.py read
python3 toolkit.py write
```
---
## Screenshots
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/a64ea1e5-e210-477f-86e5-1db404881c62" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/0e020882-608e-4475-a88c-842483408f3d" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/c1392cbd-524e-4114-8bf0-3a5b4ad84577" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/3a4c9d73-46be-4ea0-ba53-acada649bd3d" />




---
---

## Technologies

- Python 3
- Linux
- /proc Filesystem
- argparse
- Git

---

## Concepts Learned

- Linux Process Management
- Reading `/proc`
- Modular Python Programming
- Command Line Interfaces
- Argument Parsing
- Git & GitHub Workflow

---

## Future Improvements

- Colored terminal output
- Better table formatting
- Logging support
- Export reports to CSV
- Interactive TUI dashboard

---

Developed as part of my Linux Systems Programming learning roadmap.
