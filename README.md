# Yafta

![Yafta](documentation/image1.png)

Yafta (يافطة, Egyptian Arabic for a shop sign) is a bold Arabic and Latin display face drawn with a round marker nib. It is made for ad headlines, thumbnails, price tags and social posts.

- Arabic letters lean and swing like quick marker lettering: curved teeth, sweeping tails, and a lam-alef written as one continuous ribbon.
- Covers the Google Fonts Arabic Core and Latin Core glyph sets, including Arabic, Persian and Urdu letters, vowel marks, plus veh (ڤ) for loanwords and brand names, and three sets of figures.
- One style: Regular.

![Specimen](documentation/image2.png)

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
