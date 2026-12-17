# CAPTCHA Text Generator and Verification System

A beginner-friendly college project built with Python, Tkinter, and Pillow. The finished app will show a randomly generated text CAPTCHA image, let a user type the characters they see, and check the answer.

> **Learning demo:** A simple image CAPTCHA can be read by automated tools. This app also has a button that copies the answer to the clipboard, which bypasses the challenge. These features are for learning and should not be used as protection for a real website or service.

## Project status

**Phase 1 — Project setup:** complete. Python, Pillow, and Tkinter were checked, and the dependency list and this README were created.

**Phase 2 — Text generation:** complete. `generate_text()` creates a random challenge using the allowed characters.

**Phase 3 — Image generation:** complete. `create_captcha_image()` draws supplied text in the center of a Pillow image.

**Phase 4 — Basic GUI:** complete. `main.py` displays the generated image and an answer field.

**Phase 5 — Verification and feedback:** complete. `verifier.py` checks the entered answer, and the GUI displays a success, retry, or input-length message. The field is limited to five characters and answers are case-sensitive.

**Phase 6 — Refresh and polish:** complete. The New challenge button generates a fresh image, clears the answer field, and resets the feedback message. A copy button copies the current challenge text to the clipboard for demonstration and accessibility during development.

The project was developed one small step at a time across these six phases.

## Planned folder structure

```text
SIP2 project/
├── main.py                 # Tkinter window and user interaction
├── captcha_generator.py    # Random challenge text and Pillow image
├── verifier.py             # Checks the user's answer
├── requirements.txt        # External Python packages needed
└── README.md               # Project guide
```

### What each module will do

- **`main.py`** creates the window, displays the CAPTCHA and answer field, checks submissions, refreshes challenges, and copies challenge text to the clipboard.
- **`captcha_generator.py`** creates random challenge text and draws supplied text into a Pillow image.
- **`verifier.py`** compares the submitted text with the generated answer.
- **`requirements.txt`** lists packages that must be installed. Tkinter is included with many Python installations; on some Linux systems it is installed separately.
- **`README.md`** explains the project, setup, and how to run it.

## Requirements

- Python 3.9 or newer
- Tkinter
- Pillow

The setup check for this project found Python 3.13.9, Pillow 12.0.0, and Tkinter available.

## Setup

Open a terminal in the project folder. Install dependencies listed in `requirements.txt` with:

```text
python -m pip install -r requirements.txt
```

This project currently needs Pillow. `python -m pip` runs Python's package installer, `install` asks it to install packages, and `-r requirements.txt` tells it to read package requirements from the named file.

## Run the app

Start the current version from this folder with:

```text
python main.py
```

The current version displays a CAPTCHA image and answer field, checks the submitted answer, and shows feedback.

## How the finished app will work

1. The generator chooses a short sequence of characters.
2. Pillow draws those characters into an image.
3. Tkinter displays the image and provides a text field.
4. The user enters the characters and submits the answer.
5. The verifier compares the entered text with the stored challenge, and Tkinter displays the result.

## Development phases

1. **Project setup** — Prepare the folder and confirm the Python dependencies. *(Complete.)*
2. **Text generation** — Create a function that returns a random CAPTCHA string. *(Complete.)*
3. **Image generation** — Draw the generated string into a Pillow image. *(Complete.)*
4. **Basic GUI** — Display the CAPTCHA image and an answer field in Tkinter. *(Complete.)*
5. **Verification and feedback** — Check the answer and show a success or retry message. *(Complete.)*
6. **Refresh and polish** — Add a new-challenge button and handle empty input. *(Complete.)*

## Security and accessibility notes

This is a local educational demo. A real service needs additional protections, such as limiting repeated attempts and expiring challenges. CAPTCHAs can also create barriers for people who cannot read the image, so real services should offer accessible alternatives.
