# File-Type-Identification
# File Type Identification Tool

A simple Python program that identifies a file's type using its **magic number** (file signature) instead of its file extension.

## Features

* Detects common file types such as PDF, PNG, JPEG, GIF, ZIP, and EXE.
* Reads the file's header in binary mode.
* Works even if the file extension is incorrect.

## Usage

Run the program:

```bash
python magic.py
```

Enter the file path when prompted:

```text
Enter file path: C:\Users\Username\Downloads\file.pdf
```

Example output:

```text
File Type: PDF
```

## How It Works

The program reads the first few bytes of a file and compares them with known file signatures (magic numbers) to determine the actual file type.


