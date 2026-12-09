# Barcode Generator

A Python application that generates Code 128B barcode images.

## Requirements

- Python 3.x
- Pillow

## Installation

Clone the repository and open its folder:

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows (Command Prompt):**
```bat
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

Install the required dependency:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python barcode.py
```

Enter the value when prompted. The generated barcode image will be saved as `barcode_output.png` in the current folder.

## Notes

- The application uses the Pillow library to create and save the barcode image.
- The virtual environment folder (`venv/`) should not be committed to GitHub.
