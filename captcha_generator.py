"""Generate random CAPTCHA text and create a Pillow image from supplied text."""

import secrets

from PIL import Image, ImageDraw, ImageFont


# Uppercase and lowercase letters plus digits that are easy to tell apart.
# We leave out O/o and I/i/l because they can look like 0, 1, or each other.
# The answer will be case-sensitive so uppercase and lowercase stay distinct.
CHARACTERS = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz23456789"

# These dimensions are measured in pixels: width first, then height.
IMAGE_WIDTH = 420
IMAGE_HEIGHT = 140


def generate_text(length=5):
    """Return a random challenge containing ``length`` letters and digits.

    ``length`` defaults to 5, so calling generate_text() makes a five-character
    challenge. A different positive length can be passed when needed.
    """
    if length < 1:
        # An empty CAPTCHA would give the user nothing to answer.
        raise ValueError("The CAPTCHA length must be at least 1.")

    # Start with an empty string. We will add one character to it each time
    # the loop repeats.
    captcha_text = ""

    # range(length) makes this loop repeat exactly length times.
    for character_number in range(length):
        # Pick one character at random from the characters allowed above.
        # secrets.choice is designed to make unpredictable choices.
        chosen_character = secrets.choice(CHARACTERS)

        # Add the newly chosen character to the end of the answer string.
        captcha_text = captcha_text + chosen_character

    # Send the completed text back to the part of the program that called us.
    return captcha_text


def create_captcha_image(captcha_text):
    """Draw the supplied text on a simple background and return the image."""
    # Create a new RGB image. RGB means each pixel has red, green, and blue values.
    # The third value is the background color, written as a hexadecimal color code.
    image = Image.new("RGB", (IMAGE_WIDTH, IMAGE_HEIGHT), "#f1f5fb")

    # ImageDraw gives us drawing tools for the new image.
    drawing = ImageDraw.Draw(image)

    # Load Pillow's built-in font at 48 pixels tall. This avoids needing a
    # separate font file on the computer.
    font = ImageFont.load_default(size=48)

    # Ask Pillow how much space the text needs when drawn with this font.
    text_bounds = drawing.textbbox((0, 0), captcha_text, font=font)
    text_width = text_bounds[2] - text_bounds[0]
    text_height = text_bounds[3] - text_bounds[1]

    # Calculate a position that places the text in the middle of the image.
    text_x = (IMAGE_WIDTH - text_width) // 2
    text_y = (IMAGE_HEIGHT - text_height) // 2

    # Draw the text in a dark blue color so it contrasts with the light background.
    drawing.text((text_x, text_y), captcha_text, font=font, fill="#183153")

    # Return the finished Pillow image. The GUI will display it in a later phase.
    return image
