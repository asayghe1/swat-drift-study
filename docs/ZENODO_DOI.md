# Minting a Zenodo DOI for this repository

The Array submission requires a citeable artifact. The cleanest route
is GitHub ↔ Zenodo integration, which mints a DOI per release.

## One-time setup

1. Push this repository to GitHub (see [`PUBLISHING.md`](PUBLISHING.md)).

2. Sign in at <https://zenodo.org> using your GitHub account.

3. Visit <https://zenodo.org/account/settings/github/> and flip the
   toggle next to `<USER>/swat-drift-study` to **On**.

## Per-release workflow

Each GitHub *release* triggers a new Zenodo deposit and a new DOI.

```bash
# Tag and push
git tag -a v1.0.0 -m "Submission to Array, May 2026"
git push origin v1.0.0

# Then on GitHub:
#   Releases → Draft a new release → tag v1.0.0 → fill in notes → Publish
```

Zenodo will pick up the release within ~1 minute, archive a snapshot,
and mint a versioned DOI (e.g. `10.5281/zenodo.12345678`) plus a
"concept DOI" that always resolves to the latest version.

## Inserting the DOI into the manuscript

The manuscript currently has placeholders. After the deposit goes
through:

1. Copy the **concept DOI** (the one that resolves to the latest
   version, shown at the top of the Zenodo record).

2. In `paper/main.tex`, search for `[INSERT-ZENODO-DOI]` (Data
   Availability section, ~line 1196) and replace with the DOI URL,
   e.g. `https://doi.org/10.5281/zenodo.12345678`.

3. Search for `[INSERT-GITHUB-URL]` and replace with
   `https://github.com/<USER>/swat-drift-study`.

4. Rebuild the manuscript.

## Anonymous / blind review

If your venue requires anonymous artifact links during review:

- Zenodo: tick **"Restricted"** at deposit time and share the access
  request link, not the DOI, with the editor. After acceptance, flip
  to open.
- GitHub: use <https://anonymous.4open.science> as a proxy; submit the
  proxy URL to reviewers. Once accepted, publish the real repo and
  swap the link in the camera-ready.

Array is single-blind, so this is usually not necessary — but worth
knowing.

## Updating the deposit after revision

Tag and release `v1.1.0` (or whatever). Zenodo automatically versions
the DOI; the concept DOI in your paper continues to resolve to the
latest version, so no manuscript edits are needed for minor updates.
