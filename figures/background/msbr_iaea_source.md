# MSBR graphite-channel schematic

`msbr_iaea.png` reproduces Figure 6, printed page 48 (PDF page 58), of
*Status of Molten Salt Reactor Technology*, IAEA Technical Reports Series
No. 489 (2023), bibliography key `IAEA2023MSR`.

This is the two-zone, single-fluid MSBR concept proposed at ORNL in 1971,
not the MSRE experimental reactor. The report credits J. Křepel, Paul Scherrer
Institute; the manuscript retains that attribution. The image illustrates the
salt passages through the graphite moderator without adding or changing labels.

- Source: <https://www-pub.iaea.org/MTCD/Publications/PDF/STI-DOC-010-489_web.pdf>
- Extracted: 15 September 2026.
- Source PDF SHA-256: `d87f6a4d98b27fdcba6d6cd219998d917e55e9076d9089938151e299f4184b2d`.
- PNG SHA-256: `f45216b39a2fc3754c9386edac5f0401d678ed89cc14d080a731f7c3b3c7ac23`.

The report and intermediates are cached under the ignored `build/` directory.
Crop coordinates are PDF points measured from the lower-left media-box corner.
Rendering at 300 dpi removes the surrounding page's hidden text; it does not
increase the detail in the source illustration.

```sh
gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pdfwrite \
  -dFirstPage=58 -dLastPage=58 \
  -sOutputFile=build/chapter2-review/msbr-source-normalised.pdf \
  build/chapter2-review/IAEA2023_MSR.pdf
pdfcrop --bbox '174 490 337 647' --clip \
  build/chapter2-review/msbr-source-normalised.pdf \
  build/chapter2-review/msbr-figure-crop.pdf
pdftoppm -r 300 -singlefile -png \
  build/chapter2-review/msbr-figure-crop.pdf figures/background/msbr_iaea
```

The source page and extracted image were rendered and visually checked.
