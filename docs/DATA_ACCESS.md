# Data Access

The raw SWaT historian and network captures used in this study are
**not** redistributed here. They are property of iTrust at Singapore
University of Technology and Design (SUTD) and are made available
under their own licence and access conditions.

## How to obtain the SWaT dataset

1. Visit the iTrust testbed page:
   <https://itrust.sutd.edu.sg/itrust-labs_datasets/>

2. Request access to the SWaT dataset. iTrust requires that you
   register and sign a data-use agreement before download.

3. The captures used in this paper are:

   | Repository ID | iTrust release         | Recording date | Role                     |
   |---------------|------------------------|----------------|--------------------------|
   | C1            | `SWaT.A11_OTDataset_Feb_26` | 2026-02-19     | normal                   |
   | C2            | `SWaT.A11_OTDataset_Feb_26` | 2026-02-20     | normal                   |
   | C3            | `SWaT.A12_HMI_20260311`     | 2026-03-11     | normal-then-attack (first 4 h used) |

4. Place the downloaded files under the path you configure as
   `paths.raw_data_root` in [`config/config.yaml`](../config/config.yaml).
   The default is `./raw_data/`.

## A note on the SWaT.A10 / A11 prefix

The Excel files in the SWaT.A11 release carry an internal filename
prefix of `SWaT.A10` (e.g. `SWaT.A10_HMI_20260219.xlsx`). This is a
packaging artefact from an earlier internal versioning; the
documented release label is **A11**, and capture dates, time windows,
and record counts match the A11 documentation. The pipeline matches
files by date and content, not by the A10/A11 prefix.

## What you get if you only clone this repo

You can fully inspect the analysis pipeline, read the derived results,
and regenerate the figures **from the released derived tables** in
`results/` without ever obtaining the raw data. The pipeline only
needs the raw data if you want to reproduce the derivation from
scratch.

## License

The raw SWaT data is governed by the iTrust licence; nothing in this
repository overrides or extends that licence. Do not commit any
file from the SWaT release to this repository (`.gitignore` is
configured to catch the common patterns, but you should still check).
