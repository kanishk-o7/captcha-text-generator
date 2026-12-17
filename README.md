# CAPTCHA Text Generator and Verification System

A desktop CAPTCHA demonstration built with Python, Tkinter, and Pillow. The application generates a short text challenge, displays it as an image, and checks the user's answer.

> **Educational use only.** This project demonstrates a basic verification flow. It is not suitable for protecting a production website or service.

## Features

- Generates a random five-character challenge using letters and digits that are easier to distinguish.
- Draws the challenge on a light background with Pillow.
- Provides a Tkinter interface for entering and checking an answer.
- Limits the answer field to five characters and checks letter case.
- Allows users to generate a new challenge and copy the challenge text to the clipboard.
- Displays feedback for empty, incomplete, incorrect, and correct answers.

## Technology

- Python 3.9 or newer
- Tkinter
- Pillow

Tkinter is included with many Python installations. Some Linux distributions provide it as a separate package.

## Project structure

```text
SIP2 project/
├── main.py                 # Tkinter application and user interactions
├── captcha_generator.py    # Random challenge text and Pillow image creation
├── verifier.py             # Case-sensitive answer checking
├── requirements.txt        # Python package requirements
├── .gitignore              # Excludes Python cache and local environment files
└── README.md               # Project documentation
```

## Installation

Open a terminal in the project folder and create a virtual environment:

```text
python -m venv .venv
```

Activate it on Windows PowerShell:

```text
.venv\Scripts\Activate.ps1
```

On macOS or Linux, activate it with:

```text
source .venv/bin/activate
```

Install Pillow:

```text
python -m pip install -r requirements.txt
```

## Run

Start the application from the project folder:

```text
python main.py
```

## Use the application

1. Read the characters in the CAPTCHA image.
2. Enter all five characters, preserving uppercase and lowercase.
3. Select **Verify answer** to see the result.
4. Select **New challenge** to generate another image and clear the previous answer.
5. Select **Copy challenge text** to copy the current answer to the system clipboard.

## How it works

`captcha_generator.py` selects random characters and uses Pillow to draw them into an image. `main.py` displays the image and collects input through Tkinter. `verifier.py` compares the submitted answer with the current challenge. The answer is stored in the running application while the challenge is active.

## Security and accessibility

This local demo is not production bot protection. The **Copy challenge text** button intentionally reveals the answer, and the application has no server-side controls such as attempt limits or challenge expiry. A simple image CAPTCHA may also be readable by automated tools and inaccessible to some users. Real services should use a broader security design and provide accessible alternatives.
