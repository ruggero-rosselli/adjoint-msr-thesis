# MSFR fuel-circuit schematic

`msfr_iaea.png` reproduces Figure 107, printed page 270 (PDF page 280), of
*Status of Molten Salt Reactor Technology*, IAEA Technical Reports Series
No. 489 (2023), bibliography key `IAEA2023MSR`.

The report credits the figure to E. Merle, Laboratoire de Physique Subatomique
et de Cosmologie. The manuscript caption retains this attribution. The extraction
preserves the schematic and its labels and excludes the report's surrounding
text and caption. Rendering the crop at 300 dpi also excludes the hidden text
outside the PDF crop. It does not add detail to the source image.

- Original report: <https://www-pub.iaea.org/MTCD/Publications/PDF/STI-DOC-010-489_web.pdf>
- Figure extracted: 10 September 2026.
- Source PDF SHA-256: `d87f6a4d98b27fdcba6d6cd219998d917e55e9076d9089938151e299f4184b2d`.
- Rendered PNG SHA-256: `f35f4d9d70efdd5e440614b5b528bd7e3a1a47fc9e333fccfa155c3380374da8`.

The report is cached in the ignored `build/chapter2-review/` directory. Extraction
from the repository root uses a single-page PDF intermediate and a crop in PDF
points, measured from the lower-left corner:

```sh
gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pdfwrite \
  -dFirstPage=280 -dLastPage=280 \
  -sOutputFile=build/chapter2-review/msfr-source-normalised.pdf \
  build/chapter2-review/IAEA2023_MSR.pdf
pdfcrop --bbox '125 145 382 323' --clip \
  build/chapter2-review/msfr-source-normalised.pdf \
  build/chapter2-review/msfr-figure-crop.pdf
pdftoppm -r 300 -singlefile -png \
  build/chapter2-review/msfr-figure-crop.pdf figures/background/msfr_iaea
```

Both the source page and the extracted figure were rendered and visually checked.
