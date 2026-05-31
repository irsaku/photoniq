# PhotonIQ

**AI-powered SiC wafer defect detection for sustainable semiconductor manufacturing**

> *Detect. Classify. Optimize.*

## Net Zero Tech Competition 2026 — Circular Economy Category

### The Problem

Silicon carbide (SiC) power semiconductors are critical for EV, solar, and grid
applications. But SiC wafers have ~4-7% electrically active threading dislocations
(EA-TDs) that cause device failure — **wasting 180 kg CO₂ of embodied carbon per
scrapped wafer**.

Current screening methods fail in heavily-doped substrates.

### Our Solution

PhotonIQ uses **confocal subsurface defect-PL spectromicroscopy** (Kurniawan et al.,
Nanoscale Adv. 2026, CR ≈ 700) + ML to nondestructively identify EA-TDs *before*
wafer dicing.

| Metric | Value |
|--------|-------|
| Detection CR | ≈ 700 (vs. 5 conventional) |
| Spatial resolution | ≈ 1.3 μm FWHM |
| EA-TD lifetime | τ ≈ 2 ns (classified by TCSPC) |
| Wafers saved/year | ~1,500 (industry scale) |
| CO₂ avoided | ~270 tonnes/year |

## Quick Demo

```bash
pip install -e .
python demo/demo.py
```

## Citation

Kurniawan et al., "Nondestructive detection and identification of electrically active
threading dislocations in n+-SiC substrates," *Nanoscale Adv.* **8**, 331 (2026).
DOI: [10.1039/D5NA00970G](https://doi.org/10.1039/D5NA00970G)
