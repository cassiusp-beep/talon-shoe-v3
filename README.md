# Shoe V3: strap-on sensor attachment (TALON)

## Current version: v3j
- **Print files (PLA):** models/talon_v3_attach_v3j_L.stl, models/talon_v3_attach_v3j_R.stl. B-rep: models/talon_v3_attach_v3j_LEFT.step.
- **Print job:** export/analysis_v3j/plate4_PLA/job.3mf. One plate, 2 L + 2 R, medial wall down. About 12.3 h, an estimate: check the time in Bambu Studio.
- **Gates:** models/talon_v3_attach_v3j_frame.json (17 of 17 PASS; cradle widened 2 mm per side for the breadboard nubs).
- **Build:** `"../Shoe V2/.venv/bin/python" scripts/derive_placement.py && "../Shoe V2/.venv/bin/python" scripts/attach_v3j.py`. params.json is the single source of truth.

## Fallback: v3i
models/*v3i*, scripts/attach_v3i.py. It passes every gate but has the wire tunnel that Cassius ruled out.

## Folders
- **scripts/:**
  - attach_v3j.py / attach_v3i.py: the builds;
  - derive_placement.py: writes params.json;
  - make_shoe_standin_v3e.py: the stand-in shoe;
  - make_check_mesh.py: coarse meshes for checks;
  - memguard.py: memory cap for every heavy job;
  - material_analysis_v3j.py: print time.
- **models/:** v3j (current), v3i (fallback), and the stand-in shoe shoe_v3e_*.
- **rhino/:** versioned .3dm files. **renders/:** review images. **export/:** slicer jobs.
- **docs/:**
  - decisions.md: Cassius's decisions;
  - MISTAKES.md: logged mistakes and rules;
  - LOG.md: the history;
  - review briefs and print-time analyses.
- **sources/:** Veruzka's sketch, the recording and transcript, the mock-up screenshots, and the v13e reference renders.
- **archive/:** v3a–v3h scripts, models, renders, docs and sketches (history, read-only).

## Git
This folder is the live repo: https://github.com/cassiusp-beep/talon-shoe-v3 (public).
- After a change: `git add -A && git commit -m "..." && git push`. Push big print files one per commit.
- `.gitignore` keeps out the slicer exports (except the current plate job), archive/, sources/ (recording, screenshots), check meshes, the v3i print STLs and older Rhino files.
- The plate job export/analysis_v3j/plate4_PLA/job.3mf is tracked, so a re-slice shows up as a change.
- The older copy in the V2 repo (branch shoe-v3, folder shoe-v3/) is a snapshot from 2026-12-06 and won't be updated.

## Chat history
docs/chat/: the full Shoe V3 conversation with Claude (cleaned), so teammates can see why things are the way they are. Regenerate with `scripts/export_chat.py`.
