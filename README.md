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

```
├── svg/                    # Source vector files
│   ├── logo-primary.svg
│   ├── logo-white.svg
│   └── logo-black.svg
│
├── png/                    # Rasterized logos (16-1024px)
│   ├── logo-primary-*.png
│   ├── logo-white-*.png
│   ├── logo-black-*.png
│   ├── logo-black-on-white-*.png
│   ├── logo-white-on-black-*.png
│   ├── logo-white-on-blue-*.png
│   └── logo-primary-on-white-*.png
│
├── favicon/                # Favicons
│   ├── favicon-16.png
│   ├── favicon-32.png
│   ├── favicon-48.png
│   ├── favicon-180.png
│   ├── favicon-192.png
│   ├── favicon-512.png
│   └── apple-touch-icon.png
│
└── social/                 # Social media assets
    ├── profile-400.png           # Profile picture (dark)
    ├── twitter-profile-400.png   # Twitter/X profile
    └── og-image-1200x630.png     # Open Graph image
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
