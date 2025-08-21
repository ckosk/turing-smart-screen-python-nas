#!/usr/bin/env python3
"""
Create a clean NAS-themed background image for the Turing Smart Screen
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create a 320x480 image (portrait orientation for 3.5" screen)
width, height = 320, 480
background_color = (25, 25, 35)  # Clean dark gray
accent_color = (0, 120, 200)     # Subtle blue accent
text_color = (255, 255, 255)     # White text

# Create the base image
img = Image.new('RGB', (width, height), background_color)
draw = ImageDraw.Draw(img)

# Add a very subtle gradient effect
for y in range(height):
    # Create a very subtle gradient from top to bottom
    factor = y / height
    r = int(background_color[0] + factor * 3)
    g = int(background_color[1] + factor * 3)
    b = int(background_color[2] + factor * 5)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Add a clean top accent bar
draw.rectangle([0, 0, width, 50], fill=accent_color)

# Add "NAS MONITOR" text in the top bar
try:
    # Try to use a system font
    font = ImageFont.truetype("arial.ttf", 18)
except:
    font = ImageFont.load_default()

draw.text((20, 15), "NAS MONITOR", font=font, fill=text_color)

# Save the background
output_path = "res/themes/NASDisplay/background.png"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
img.save(output_path)
print(f"Created clean NAS background image: {output_path}")
