# Hue Citadel Display

![HUẾ THƯƠNG in Bold, and NGỌ MÔN in Light, Regular and Bold](images/hue-citadel-display.png)

Display capitals drawn for Huế, its festivals and its large public moments. Stems flare at head and foot like the column bases of the Đại Nội halls. Round letters turn on a lacquer-panel corner, and the circumflex is a roof with upturned eaves.

**[Download the fonts](https://github.com/vansaonguyen/hue-citadel-display/releases/latest/download/HueCitadelDisplay.zip)** · [See the typeface in use](https://hue-citadel-type.vercel.app)

## What is in the fonts

- Three weights: Light, Regular and Bold, plus a variable font for the web
- 137 characters, with every Vietnamese letter and tone mark
- Figures, punctuation, & @ % $ € ₫ * and eight arrows for signs
- Capitals only: small letters you type appear as capitals

![All 137 characters in Bold](images/characters.png)

## Install

1. [Download the zip](https://github.com/vansaonguyen/hue-citadel-display/releases/latest/download/HueCitadelDisplay.zip) and open it.
2. Select the three `.otf` files.
3. On macOS, open them and choose Install in Font Book. On Windows, right-click them and choose Install.

## Use on the web

Copy [`HueCitadelDisplayVF.woff2`](fonts/variable/HueCitadelDisplayVF.woff2) to your site. It holds every weight from 300 to 700.

```css
@font-face {
  font-family: "Hue Citadel Display";
  src: url("HueCitadelDisplayVF.woff2") format("woff2");
  font-weight: 300 700;
  font-display: swap;
}

h1 {
  font-family: "Hue Citadel Display", sans-serif;
  font-weight: 700;
}
```

## Requests and feedback

Missing a character, or found something to improve? [Open an issue](https://github.com/vansaonguyen/hue-citadel-display/issues) and say where you use the typeface. A screenshot helps.

## Build from source

The [`sources`](sources) folder holds the Light and Bold masters as UFO files. Regular is interpolated between them. With Python 3 installed:

```sh
pip install fontmake
sh sources/build.sh
```

The new fonts appear in a `build` folder. Curves and spacing match the released fonts to within a few units of the 1000-unit em.

## License

The fonts are free to use, in commercial work too, under the [SIL Open Font License 1.1](OFL.txt). You may change them and share them under the same license. You may not sell the fonts on their own.

Design by [Sao Nguyen](https://www.linkedin.com/in/saonguyen/)
