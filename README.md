# Yafta (يافطة)

[![Release](https://img.shields.io/github/v/release/elalmy/yafta)](https://github.com/elalmy/yafta/releases/latest)
[![License: OFL 1.1](https://img.shields.io/badge/license-OFL--1.1-blue)](OFL.txt)

**[Try it and download](https://ahmed-abdelhamed.com/yafta-font/)** (Arabic page) · **[Latest release](https://github.com/elalmy/yafta/releases/latest)** · **[بالعربي](#بالعربي)**

![Yafta](documentation/image1.png)

Yafta (يافطة, Egyptian Arabic for a shop sign) is a bold Arabic and Latin display face drawn with a round marker nib. It is made for ad headlines, thumbnails, price tags and social posts.

- Arabic letters lean and swing like quick marker lettering: curved teeth, sweeping tails, and a lam-alef written as one continuous ribbon.
- Covers the Google Fonts Arabic Core and Latin Core glyph sets, including Arabic, Persian and Urdu letters, vowel marks, plus veh (ڤ) for loanwords and brand names, and three sets of figures.
- One style: Regular.

![Specimen](documentation/image2.png)

## Using the font

Download the ZIP from the [latest release](https://github.com/elalmy/yafta/releases/latest), then install `Yafta-Regular.ttf`. For websites, host [`Yafta-Regular.woff2`](fonts/webfonts/Yafta-Regular.woff2) yourself:

```css
@font-face {
  font-family: "Yafta";
  src: url("Yafta-Regular.woff2") format("woff2");
  font-display: swap;
}
```

## AI disclosure

The design direction, style choices, review and approval are by Ahmed Abdelhamed. The letter skeletons, the pen model, the build scripts, the spacing and this documentation were produced with Claude, an AI assistant by Anthropic, working from that direction. No existing font was used as a source for the outlines.

## Building

The drawings are code. `sources/drawing/` holds the stroke centrelines and the pen, and `sources/build_sources.py` turns them into `sources/Yafta-Regular.ufo`.

```
pip install -r requirements.txt
./build.sh
```

Output goes to `fonts/ttf` and `fonts/webfonts`.

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. See [OFL.txt](OFL.txt) or https://openfontlicense.org

## بالعربي

<div dir="rtl">

يافطة خط عربي ولاتيني عريض مرسوم بروح قلم الماركر، معمول لعناوين الإعلانات والصور المصغّرة وبطاقات الأسعار. مجاني للاستخدام الشخصي والتجاري برخصة SIL Open Font License.

- [جرّب الخط وحمّله من صفحته](https://ahmed-abdelhamed.com/yafta-font/)
- [كل المنتجات اللي بنيتها](https://ahmed-abdelhamed.com/products/)

</div>

## Author

Designed and maintained by [Ahmed Abdelhamed](https://ahmed-abdelhamed.com/en/about/). Found a problem with a letter or a joining form? [Open an issue](https://github.com/elalmy/yafta/issues).
