# Publishing this repository

Step-by-step from the scaffold in this archive to a public GitHub
repository linked from the paper.

## 0. Customise placeholders before the first commit

Search the whole tree for the literal string `<USER>` and replace
with your GitHub username:

```bash
grep -rl "<USER>" .            # see what would change
grep -rl "<USER>" . | xargs sed -i 's|<USER>|YOUR-GITHUB-USERNAME|g'
```

(`sed -i ''` on macOS.)

Likewise check:

- `README.md` — email, affiliations, BibTeX entry
- `CITATION.cff` — author details, repository URL
- `LICENSE` — copyright year and holder names
- `config/config.yaml` — file paths to your raw-data location

## 1. Drop in your real artefacts

Replace the stubs with your actual implementation and data:

- **`code/*.py`** — each module currently raises `NotImplementedError`
  with a description of the expected contract. Replace with your
  existing pipeline code.
- **`results/*.csv`** — currently header-only. Drop in your real
  per-tag tables. Schemas are documented in `results/README.md`.
- **`figures/`** — your existing PDFs for `fig1`, `fig3`, `fig6`,
  `fig7`, `fig8`, `fig9` (see `figures/README.md`). `fig4_*` are
  already included.

## 2. Confirm no raw data has slipped in

```bash
# Run a sanity check before the first push
du -sh .                                          # repo should be small (<5 MB)
git status                                        # no SWaT.A* files should appear
find . -name '*.pcap' -o -name 'SWaT.A1*'         # should print nothing
```

## 3. Initialise git and push

```bash
cd swat-drift-study
git init -b main
git add .
git commit -m "Initial public release for Array submission"

# Create an empty repo on GitHub first (do NOT initialise it with a
# README, LICENSE, or .gitignore — this repo already has them).
git remote add origin https://github.com/<USER>/swat-drift-study.git
git push -u origin main
```

## 4. Mint a DOI on Zenodo

Follow [`ZENODO_DOI.md`](ZENODO_DOI.md).

## 5. Insert the DOI and URL into the manuscript

In `paper/main.tex`, search for the placeholders:

- `[INSERT-ZENODO-DOI]`         → the Zenodo concept DOI URL
- `[INSERT-GITHUB-URL]`         → `https://github.com/<USER>/swat-drift-study`
- `[INSERT-RELEASE-IDENTIFIER]` → iTrust release label, see paper §3.2
- `[INSERT-DATE]`               → date of iTrust confirmation, see paper §3.3

Rebuild and re-upload the PDF as part of the submission.

## Checklist before submission

- [ ] All `<USER>` placeholders replaced
- [ ] `code/*.py` stubs replaced with real implementation
- [ ] `results/*.csv` populated with real data
- [ ] All figure PDFs present in `figures/`
- [ ] `paper/main.pdf` rebuilt from the source with the DOI inserted
- [ ] First GitHub release tagged (e.g. `v1.0.0`)
- [ ] Zenodo deposit shows up and the DOI resolves
- [ ] Repo size is small (<5 MB); no `.pcap`, no SWaT raw files
- [ ] README renders correctly on the GitHub repo page
- [ ] "Cite this repository" button on GitHub shows expected metadata
