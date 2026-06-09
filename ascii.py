import argparse
import sys
import time
import shutil
from PIL import Image, ImageEnhance
import numpy as np

RAMP = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/|()1{}[]?-_+~<>i!lI;:,\"^`'. "

def build_lines(image: Image.Image, width: int, grayscale: bool) -> list[str]:
  # Boost contrast so we use the full range of the ramp
  gray = ImageEnhance.Contrast(image.convert("L")).enhance(1.5)

  orig_w, orig_h = gray.size
  # Characters are ~2x taller than wide, so, multiply height by 0.45 to fix proportions
  new_h = max(1, int((orig_h / orig_w) * width * 0.45))  

  resized_gray = gray.resize((width, new_h), Image.LANCZOS)
  resized_color = image.convert("RGB").resize((width, new_h), Image.LANCZOS)

  gray_pixels = np.array(resized_gray)
  color_pixels = np.array(resized_color)

  lines = []

  for ri, row in enumerate(gray_pixels):
    line = ""
    for ci, pv in enumerate(row):
      char = RAMP[int((pv / 255) * (len(RAMP) - 1))]
      if grayscale:
        line += char
      else:
        r, g, b = color_pixels[ri][ci]
        line += f"\033[38;2;{r};{g};{b}m{char}\033[0m"
    lines.append(line)
  return lines

def print_lines(lines: list[str], animate: bool) -> None:
  for line in lines:
    print(line)
    if animate:
      sys.stdout.flush()
      time.sleep(0.03)
  print("\033[0m", end="")

def save_lines(lines: list[str], path: str) -> None:
  import re
  ansi_escape = re.compile(r"\033\[[0-9;]*m")
  clean = "\n".join(ansi_escape.sub("", line) for line in lines)
  with open(path, "w", encoding="utf-8") as f:
    f.write(clean)
  print(f"Saved to {path}")

def main():
  terminal_width = shutil.get_terminal_size((80, 24)).columns

  parser = argparse.ArgumentParser(
    description="Convert an image to ASCII art and print it in your terminal."
  )

  parser.add_argument(
    "image",
    help="Path to the image file (JPG, PNG, WEBP, BMP, etc.)"
  )

  parser.add_argument(
    "--width",
    type=int,
    default=terminal_width,
    help=f"Output width in characters (default: your terminal width, currently {terminal_width})"
  )

  parser.add_argument(
    "--grayscale",
    action="store_true",
    help="Render without color"
  )

  parser.add_argument(
    "--animate",
    action="store_true",
    help="Print line by line with a short delay"
  )

  parser.add_argument(
    "--output",
    metavar="FILE",
    help="Save as a .txt file instead of printing to terminal"
  )

  args = parser.parse_args()

  try:
    image = Image.open(args.image).convert("RGB")
  except FileNotFoundError:
    print(f"Error: file not found — {args.image}")
    sys.exit(1)
  except Exception as e:
    print(f"Error opening image: {e}")
    sys.exit(1)

  lines = build_lines(image, args.width, args.grayscale)

  if args.output:
    save_lines(lines, args.output)
  else:
    print_lines(lines, args.animate)

if __name__ == "__main__":
  main()