# BlockRun.ai Brand Kit

**A service marketplace for agents: discover, route, and use pay-as-you-go APIs.**

Official brand assets for BlockRun.ai.

## Live Preview

**[View Brand Kit →](https://blockrunai.github.io/branding/)**

Interactive page with download buttons for all assets.

## Brand Colors

| Color | Hex | Usage |
|-------|-----|-------|
| Primary Black | `#0F1419` | Logo on light backgrounds |
| Primary White | `#FFFFFF` | Logo on dark backgrounds |
| Secondary Blue | `#2563EB` | Accent, links, CTAs |
| Dark Blue | `#1D4ED8` | Hover states |

## Assets

Every file below is written by `export-png.py` from the three drawings in `index.html` (the logo, the simplified logo for 32px and below, and the logo with the name). To change the logo, change it there and run the script.

```
├── svg/                    # Vector files
│   ├── logo-{black,white,primary}.svg          # The logo ("primary" is the blue one)
│   ├── logo-small-{black,white,primary}.svg    # Simplified, for 32px and below
│   └── wordmark-{black,white,primary}.svg      # Logo + name
│
├── png/                    # Logos, 16 to 1024px (16 and 32 use the simplified logo)
│   ├── logo-{black,white,primary}-*.png        # Transparent background
│   ├── logo-black-on-white-*.png
│   ├── logo-primary-on-white-*.png
│   ├── logo-white-on-black-*.png
│   └── logo-white-on-blue-*.png
│
├── wordmark/               # Logo + name, 50 to 400px high
│   └── wordmark-{black,white,primary}-*h.png
│
├── favicon/                # Black on transparent (16 and 32 use the simplified logo)
│   ├── favicon.ico               # 16, 32 and 48 in one file
│   ├── favicon-{16,32,48,180,192,512}.png
│   └── apple-touch-icon.png      # 180px, on white (iOS needs an opaque icon)
│
└── social/                 # Social media
    ├── profile-400.png             # Profile picture, dark
    ├── profile-light-400.png       # Profile picture, light
    ├── twitter-profile-400.png     # Same as profile-400.png
    ├── og-image-1200x630.png       # Open Graph image, dark
    └── og-image-light-1200x630.png # Open Graph image, light
```

```bash
pip install cairosvg pillow
python export-png.py           # write every file
python export-png.py --check   # say which files no longer match index.html
```

## Logo Motion

The animated logo lives in [`motion/`](motion/). **[View the web version →](https://blockrunai.github.io/branding/motion/)**

| Use | Files |
|-----|-------|
| Web pages | `motion/blockrun-logo-motion.js` |
| Video on a white or black background | `motion/video/*.mp4` |
| Video editing, transparent background | `motion/transparent/*.mov` (ProRes 4444) |

```html
<script src="blockrun-logo-motion.js" defer></script>
<blockrun-logo wordmark style="height:64px"></blockrun-logo>
```

Leave out `wordmark` for the logo alone. Set the size with CSS `height` and the color with CSS `color`. `play` can be `load` (default), `hover` or `loop`.

## Previous Version (v1)

The earlier Speed Block logo is kept in [`v1/`](v1/) for reference. **[View the v1 brand kit →](https://blockrunai.github.io/branding/v1/)**

`v1/` holds the previous brand kit page and its `svg/`, `png/`, `wordmark/`, `favicon/` and `social/` files. Use the current logo for new work.

## Usage Guidelines

- **Clear space**: Maintain minimum padding equal to one quarter of the logo's height
- **Minimum size**: 16px (use the simplified favicon version at 32px and below)
- **Dark backgrounds**: Use white logo
- **Light backgrounds**: Use black or blue logo
- **Don't**: Rotate, skew, add effects, or use colors outside the brand palette

## Quick Download

Visit the [live brand kit](https://blockrunai.github.io/branding/) to download individual assets with one click.
