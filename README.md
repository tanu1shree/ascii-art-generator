<div align="center">

# ASCII Art Generator 𓂂🎨᤻ᜒ
![ASCII Art Generator Demo](./assets/demo.gif)

Convert any image to colored ASCII art directly in your terminal, full color or grayscale, with an animate flag that draws it line by line.
</div>

---

## Getting Started

```bash
git clone https://github.com/tanu1shree/ascii-art-generator.git
cd ascii-art-generator
pip install pillow numpy
```

## Usage

```bash
python ascii.py photo.jpg
python ascii.py photo.jpg --grayscale
python ascii.py photo.jpg --animate
python ascii.py photo.jpg --output art.txt
python ascii.py photo.jpg --width 80
```

## Flags

| Flag | Description |
|------|-------------|
| `--width` | Output width in characters (default: your terminal width) |
| `--grayscale` | Render without color |
| `--animate` | Print line by line with a short delay |
| `--output FILE` | Save as .txt file instead of printing |

## Requirements

- Python 3.8+
- Pillow
- NumPy
- A terminal that supports ANSI color codes (any modern terminal)
