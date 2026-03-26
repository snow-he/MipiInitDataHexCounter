# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Windows desktop application built with Python tkinter that extracts 2-digit hexadecimal values from input lines and outputs them with a count prefix in 2-digit hexadecimal format.

## Running the Application

```bash
# Windows
python hex_counter.py

# Or use the batch file (Windows)
run.bat
```

## Application Structure

- **hex_counter.py**: Main application containing the `HexCounterApp` class
  - `HexCounterApp.__init__()`: Sets up the tkinter window with 900x600 geometry
  - `HexCounterApp.create_widgets()`: Builds the 3-column layout (input | buttons | output)
  - `HexCounterApp.calculate_counts()`: Core logic - parses input, extracts hex values, outputs count + values
  - `HexCounterApp.clear_all()`: Clears both input and output text areas
  - `HexCounterApp.copy_output()`: Copies output text to clipboard

## UI Layout

Three-column grid layout:
- **Column 0 (Input)**: `LabelFrame` with `Text` widget for hex input, Consolas font
- **Column 1 (Buttons)**: Calculate (green) and Clear (red) buttons
- **Column 2 (Output)**: `LabelFrame` with read-style `Text` widget (bg="#f5f5f5") for results, plus Copy button below

## Supported Input Formats

The application supports two input formats:

### Format 1: C-style SSD_SEND macro
```c
SSD_SEND(0xE0,0xAB,0xBA);
SSD_SEND(0xB4,0x33,0x30,0x04);//30-E0  (// comments are ignored)
```

### Format 2: Direct hex values
```
E0 AB BA
B1 10 01 47 FF
```

## Core Algorithm

For each input line:
1. Remove `//` and everything after it (comments)
2. Try to extract `0xNN` format hex values using `re.findall(r'0[xX]([0-9a-fA-F]{2})', line)`
3. If none found, clean the line (remove function names, parentheses, commas, semicolons) and extract 2-char hex pairs
4. Count = number of extracted hex values
5. Output formatted as: `{count:02X} {values}`

Example:
- Input: `SSD_SEND(0xE0,0xAB,0xBA);`
- Output: `03 E0 AB BA`

## Keyboard Shortcuts

- **F5**: Trigger calculation
- **Ctrl+L**: Clear all

## Key Implementation Details

- Uses `tk.Text` widgets with `wrap=tk.NONE` and scrollbars for both input/output
- Status bar at bottom shows line count and total value count
- Grid layout with `weight=1` for responsive resizing
- Minimum window size: 600x400
- Copy button (blue) in output panel copies results to clipboard

## Creating an Executable

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name HexCounter hex_counter.py
```

Output will be in `dist/HexCounter.exe`.
