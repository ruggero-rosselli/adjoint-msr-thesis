# Figures reproduced in Section 2.3

Extracted and integrated on 21 September 2026 from the user-supplied papers.
Each PNG preserves the complete figure artwork and its original labels, with
surrounding article text and the original caption excluded. New manuscript
captions explain the figures and attribute them to the original authors, figure
numbers and copyright holders. The rights statements below transcribe the
source notices; this file does not record publisher permission grants.

Crop bounds are PDF points measured from the lower-left corner. The source
pages and final crops were rendered and inspected. Crops are exported at 450 dpi
to retain only the visible artwork: direct PDF inclusion was found to retain
invisible article text outside the crop in the manuscript text extraction.
There is no recolouring, redrawing, relabelling or separate scaling of panels.
Rendering does not add detail to the original graphics; the manuscript scales
each complete figure uniformly.

## Reproduction commands

Run from the repository root. Intermediates and diagnostic logs stay in the
ignored `build/section23-figures/` directory.

```sh
mkdir -p build/section23-figures
```

## Aufiero et al. (2014): Figure 15

Temperature, velocity and power density 3.39 s after a single-pump failure. Preserve both panels, all colour scales and the timestamp. The caption explains the green below-melting-point region and that phase change is not modelled.

- Asset: `figures/background/aufiero2014_pump_failure.png`.
- Bibliography key: `Aufiero2014OpenFOAM`.
- Source: [Aufiero et al. (2014)](https://doi.org/10.1016/j.ces.2014.03.003), printed p. 399, PDF page 10.
- Local paper: `storage/IH7T93HV/Aufiero et al. - 2014 - Development of an OpenFOAM model for the Molten Sa.pdf`.
- Crop: `48 511 285 739`.
- Source SHA-256: `078d68c87b8f766c4a41195f41b90eb5746eb99ecadff9144b22ce55cb121d2a`.
- Figure SHA-256: `10260877a17db8649ab79c8e47b46d5496901a3e529c83fe89a408e548de2391`.

The source states © 2014 Elsevier Ltd. All rights reserved.

```sh
pdfseparate -f 10 -l 10 'storage/IH7T93HV/Aufiero et al. - 2014 - Development of an OpenFOAM model for the Molten Sa.pdf' \
  build/section23-figures/aufiero2014_pump_failure-source-%d.pdf \
  2>build/section23-figures/aufiero2014_pump_failure-extract.log
pdfcrop --bbox '48 511 285 739' --clip \
  build/section23-figures/aufiero2014_pump_failure-source-10.pdf build/section23-figures/aufiero2014_pump_failure-crop.pdf
pdftoppm -r 450 -singlefile -png \
  build/section23-figures/aufiero2014_pump_failure-crop.pdf figures/background/aufiero2014_pump_failure
```

## Krpan et al. (2026): Figure 34

Added on 22 September 2026, replacing the flowchart below in the manuscript.
The complete horizontal temperature field at `z = 1.32 m`, with the original
close-up, coordinates and three temperature scales. This is the salt/graphite
temperature calculation from Section 5.2.5, not a water-mock-up flow result.
The figure is included at `0.9\linewidth` so that the channel detail and legends
remain readable; the caption gives the plane, coordinate units and attribution.
The full manuscript builds with `make pdf`; the integrated Figure 2.6 on printed
p. 20 (PDF p. 34) was rendered and checked. The subsection has no overfull boxes,
and its citations and figure reference resolve.

- Asset: `figures/background/krpan2026_temperature.png`.
- Bibliography key: `Krpan2026MSRE`.
- Source: [Krpan et al. (2026)](https://doi.org/10.1016/j.anucene.2026.112314), printed p. 15, PDF page 15, Figure 34.
- Local paper: `storage/N3RE42L2/Krpan et al. - 2026 - A full-resolution multiphysics model of the Molten Salt Reactor Experiment.pdf`.
- Crop: `108 317 488 508`.
- Source SHA-256: `53c92edf312081808d1ef00833d182a6a22d37de15cb879f9f2ecc91a3390426`.
- Figure SHA-256: `1cbe3232a77a83ffd0716301d8ee1bfed46797cce713002c392a345ae39b32e5`.

The source states © 2026 the authors, published by Elsevier under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

```sh
mkdir -p build/krpan-review
pdfseparate -f 15 -l 15 'storage/N3RE42L2/Krpan et al. - 2026 - A full-resolution multiphysics model of the Molten Salt Reactor Experiment.pdf' \
  build/krpan-review/temperature-source-%d.pdf \
  2>build/krpan-review/extract.log
pdfcrop --bbox '108 317 488 508' --clip \
  build/krpan-review/temperature-source-15.pdf build/krpan-review/temperature-crop.pdf
pdftoppm -r 450 -singlefile -png \
  build/krpan-review/temperature-crop.pdf figures/background/krpan2026_temperature
```

## Krpan et al. (2026): Figure 3, earlier illustration

The complete Serpent–GeN-Foam coupling flowchart, retaining the original labels
and convergence criterion. Kept as an earlier asset; no longer included in the
manuscript following its replacement with Figure 34 on 22 September 2026.

- Asset: `figures/background/krpan2026_coupling.png`.
- Bibliography key: `Krpan2026MSRE`.
- Source: [Krpan et al. (2026)](https://doi.org/10.1016/j.anucene.2026.112314), printed p. 5, PDF page 5.
- Local paper: `storage/N3RE42L2/Krpan et al. - 2026 - A full-resolution multiphysics model of the Molten Salt Reactor Experiment.pdf`.
- Crop: `58 582 270 739`.
- Source SHA-256: `53c92edf312081808d1ef00833d182a6a22d37de15cb879f9f2ecc91a3390426`.
- Figure SHA-256: `9b7482f6fc32a05b72ac96cf0f03e9c471b2056ce74410e3b047672335c2af1b`.

The source states © 2026 the authors, published by Elsevier under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

```sh
pdfseparate -f 5 -l 5 'storage/N3RE42L2/Krpan et al. - 2026 - A full-resolution multiphysics model of the Molten Salt Reactor Experiment.pdf' \
  build/section23-figures/krpan2026_coupling-source-%d.pdf \
  2>build/section23-figures/krpan2026_coupling-extract.log
pdfcrop --bbox '58 582 270 739' --clip \
  build/section23-figures/krpan2026_coupling-source-5.pdf build/section23-figures/krpan2026_coupling-crop.pdf
pdftoppm -r 450 -singlefile -png \
  build/section23-figures/krpan2026_coupling-crop.pdf figures/background/krpan2026_coupling
```

## Laureau et al. (2017): Figure 2

The complete fission-matrix illustration, including the regional geometry, matrix, populations and legend. The caption explicitly distinguishes its generation index g from the energy-group notation in the thesis.

- Asset: `figures/background/laureau2017_fission_matrix.png`.
- Bibliography key: `Laureau2017TFM`.
- Source: [Laureau et al. (2017)](https://doi.org/10.1016/j.nucengdes.2017.02.022), printed p. 114, PDF page 3.
- Local paper: `storage/LKGKSLBG/Laureau et al. - 2017 - Transient coupled calculations of the Molten Salt Fast Reactor using the Transient Fission Matrix ap.pdf`.
- Crop: `120 531 467 729`.
- Source SHA-256: `bbad8dbcef13e9f63615a5faf5ec0a21d846ea10f6a52abbdaae8e94d750e0ec`.
- Figure SHA-256: `b6150bcf330932992766deb6ecbaeb5add36c5e99f0f6ce836e6645b4cbcac04`.

The source states © 2017 Elsevier B.V. All rights reserved.

```sh
pdfseparate -f 3 -l 3 'storage/LKGKSLBG/Laureau et al. - 2017 - Transient coupled calculations of the Molten Salt Fast Reactor using the Transient Fission Matrix ap.pdf' \
  build/section23-figures/laureau2017_fission_matrix-source-%d.pdf \
  2>build/section23-figures/laureau2017_fission_matrix-extract.log
pdfcrop --bbox '120 531 467 729' --clip \
  build/section23-figures/laureau2017_fission_matrix-source-3.pdf build/section23-figures/laureau2017_fission_matrix-crop.pdf
pdftoppm -r 450 -singlefile -png \
  build/section23-figures/laureau2017_fission_matrix-crop.pdf figures/background/laureau2017_fission_matrix
```
