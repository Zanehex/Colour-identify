# Colour-identify

A quick project that finds shades of blue on your screen and draws boxes around them.

## How it works

1. It captures your monitor as a frame and sends it to be masked.
2. The mask converts the frame from RGB to HSV and checks each pixel against a hue range. Pixels in range become white in the mask, everything else black.
3. The mask goes to `find_boxes(mask, 8)`, which looks for groups of pixels of a set size (8 is the group size). The box coordinates are then drawn on the live image.

## Installation

```powershell
git clone https://github.com/Zanehex/Colour-identify.git
cd Colour-identify
pip install -r requirements.txt
```

## Usage

1. Open `live.py` and find `monitor = sct.monitors[2]`. Change the number to the monitor you want to track (`1` is your primary monitor, `2` is the second). If you only have one monitor, use `1`.
2. Run `python live.py`.

A window opens showing the mask and a live view of the monitor. The feed is live, so move things around and watch it update. The view window can be resized but the mask can't. Press `q` to quit.