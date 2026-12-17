"""Tkinter window for displaying a CAPTCHA challenge."""

import tkinter as tk

from PIL import ImageTk

from captcha_generator import create_captcha_image, generate_text
from verifier import verify_answer

# Keep the challenge and the maximum answer length set to the same number.
CAPTCHA_LENGTH = 5


def main():
    """Create the window, show one CAPTCHA image, and start Tkinter."""
    # Create the main application window.
    root = tk.Tk()
    root.title("CAPTCHA Text Generator")
    root.geometry("520x420")
    root.configure(bg="#f1f5fb")

    # Add a heading at the top of the window.
    heading = tk.Label(
        root,
        text="CAPTCHA Text Generator",
        font=("Arial", 20, "bold"),
        bg="#f1f5fb",
        fg="#183153",
    )
    heading.pack(pady=(22, 8))

    # Tell the user what to do with the image.
    instructions = tk.Label(
        root,
        text="Type the characters shown in the image:",
        font=("Arial", 12),
        bg="#f1f5fb",
        fg="#334155",
    )
    instructions.pack(pady=(0, 12))

    # StringVar is a Tkinter text variable. We use it to store the current
    # challenge so the refresh function can replace it and checking can read it.
    captcha_answer = tk.StringVar()

    # This Label will hold the CAPTCHA image. The image is filled in below.
    image_label = tk.Label(root, bg="#f1f5fb")
    image_label.pack(pady=(0, 14))

    # Add a label and an Entry widget for the user's answer.
    answer_label = tk.Label(
        root,
        text="Your answer:",
        font=("Arial", 11),
        bg="#f1f5fb",
        fg="#334155",
    )
    answer_label.pack(pady=(0, 6))

    answer_entry = tk.Entry(
        root,
        font=("Arial", 16),
        justify="center",
        width=CAPTCHA_LENGTH + 2,
    )
    answer_entry.pack()
    answer_entry.focus_set()

    # Tkinter calls this function after each key is released in the Entry.
    # If typing or pasting made the answer too long, remove characters after
    # the fifth one. Entry positions start at zero, so position 5 is character 6.
    def limit_answer_length(event):
        current_text = answer_entry.get()

        if len(current_text) > CAPTCHA_LENGTH:
            answer_entry.delete(CAPTCHA_LENGTH, tk.END)

    # Bind means "connect this event to this function." KeyRelease happens
    # after a key is released, so the function sees the updated text.
    answer_entry.bind("<KeyRelease>", limit_answer_length)

    # This label is updated by check_answer() to show the result.
    result_label = tk.Label(
        root,
        text="Enter the characters and select Verify answer.",
        font=("Arial", 10),
        bg="#f1f5fb",
        fg="#64748b",
    )
    result_label.pack(pady=(0, 14))

    # This function creates and displays a new challenge whenever called.
    def create_new_challenge():
        # Generate a new answer and save it in the Tkinter text variable.
        new_answer = generate_text(CAPTCHA_LENGTH)
        captcha_answer.set(new_answer)

        # Draw the new answer, then convert the Pillow image for Tkinter.
        new_image = create_captcha_image(new_answer)
        new_tkinter_image = ImageTk.PhotoImage(new_image)

        # Replace the image currently shown in the Label.
        image_label.configure(image=new_tkinter_image)

        # Keep the new image alive by saving a reference on the Label.
        image_label.image = new_tkinter_image

        # A fresh challenge should start with an empty answer and neutral message.
        answer_entry.delete(0, tk.END)
        result_label.configure(
            text="Enter the characters and select Verify answer.",
            fg="#64748b",
        )
        answer_entry.focus_set()

    # Copy the current answer to the system clipboard so it can be pasted elsewhere.
    def copy_challenge_text():
        root.clipboard_clear()
        root.clipboard_append(captcha_answer.get())
        result_label.configure(
            text="Challenge text copied. You can paste it into another app.",
            fg="#334155",
        )

    # This function runs when the user presses the Verify button.
    def check_answer():
        # Read the text currently entered by the user.
        user_answer = answer_entry.get()

        # Do not try to verify an empty answer or spaces only.
        if user_answer.strip() == "":
            result_label.configure(
                text="Please type the characters first.",
                fg="#a16207",
            )
            return

        # Require all five characters before comparing the answer.
        if len(user_answer.strip()) != CAPTCHA_LENGTH:
            result_label.configure(
                text="Please enter exactly 5 characters.",
                fg="#a16207",
            )
            return

        # Read the current answer from StringVar and ask verifier.py to compare.
        if verify_answer(user_answer, captcha_answer.get()):
            result_label.configure(
                text="Correct! The CAPTCHA was verified.",
                fg="#15803d",
            )
        else:
            result_label.configure(
                text="That answer does not match. Check the letter case and try again.",
                fg="#b91c1c",
            )
            # Select the current text so the user can replace it easily.
            answer_entry.selection_range(0, tk.END)
            answer_entry.focus_set()

    # Put both buttons in a frame so they can sit next to each other.
    buttons_frame = tk.Frame(root, bg="#f1f5fb")
    buttons_frame.pack(pady=8)

    # The New challenge button connects a click to the refresh function.
    new_challenge_button = tk.Button(
        buttons_frame,
        text="New challenge",
        font=("Arial", 10, "bold"),
        command=create_new_challenge,
    )
    new_challenge_button.pack(side="left", padx=5)

    # This button copies the current challenge answer to the clipboard.
    copy_button = tk.Button(
        buttons_frame,
        text="Copy challenge text",
        font=("Arial", 10, "bold"),
        command=copy_challenge_text,
    )
    copy_button.pack(side="left", padx=5)

    # The Verify button connects a click to the answer-checking function.
    verify_button = tk.Button(
        buttons_frame,
        text="Verify answer",
        font=("Arial", 10, "bold"),
        bg="#2563eb",
        fg="white",
        command=check_answer,
    )
    verify_button.pack(side="left", padx=5)

    # Create the first challenge before Tkinter starts waiting for user actions.
    create_new_challenge()

    # Start Tkinter's event loop so the window stays open and responds to input.
    root.mainloop()


# Run main() only when this file is started directly with Python.
if __name__ == "__main__":
    main()
