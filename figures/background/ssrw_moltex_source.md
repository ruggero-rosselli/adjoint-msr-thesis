# SSR-W reactor cutaway

`ssrw_moltex.png` reproduces the labelled reactor cutaway on slide 5 of Rory
O'Sullivan's *Waste Burning Performance of the Moltex Stable Salt Reactor
Wasteburner (SSR-W)*, 5th G4SR Conference, Ottawa, 4 October 2024,
bibliography key `OSullivan2024SSRW`.

The illustration shows fuel-pin assemblies immersed in a separate coolant salt.
The crop preserves the complete reactor cutaway and its labels, excluding the
slide title, bullet list and footer. The manuscript caption retains the source's
copyright attribution: © 2024 Moltex Energy.

- Source: <https://www.moltexenergy.com/wp-content/uploads/Moltex-G4SR-Wasteburning-performance-of-the-Moltex-SSR-W%E2%80%8B.pdf>
- Downloaded and extracted: 15 September 2026.
- Source PDF SHA-256: `ee2e19f7a8cb49719b56e5fe3d73a9be8887352d7d30d3703df5886507594868`.
- PNG SHA-256: `248133c52804f99811d5f75ac6e0ba612aac4ea29317775a8ed0902da9f8104e`.

The original PDF and intermediates are cached under the ignored `build/`
directory. Crop coordinates are PDF points from the lower-left corner.
Rendering at 300 dpi excludes the hidden text outside the crop; it does not
increase the detail in the original image.

```sh
pdfseparate -f 5 -l 5 build/chapter2-review/Moltex2024SSRW.pdf \
  build/chapter2-review/moltex-source-%d.pdf
pdfcrop --bbox '506 81 910 424' --clip \
  build/chapter2-review/moltex-source-5.pdf \
  build/chapter2-review/ssrw-figure-crop.pdf
pdftoppm -r 300 -singlefile -png \
  build/chapter2-review/ssrw-figure-crop.pdf figures/background/ssrw_moltex
```

The source slide and extracted image were rendered and visually checked.
