# Pulse 02 · Browser and reader

## Fixtures

Use [the import](../WAVE.md) with the standalone changes, FOLIO
`8fa7f379f7c71113ff516da58953bfbea99dedeb` and OCTAVO
`9d7ef1d5e26a97f26c2932e9fcb88375526e2969`.
In PowerShell, set `$verify` to the local verification directory,
`$prior` to the previous catalog with [the recorded digest](../../../../docs/course-history.md)
and `$sources` to a directory containing the pinned reading files.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node check_tensor_labs.cjs C:/src/FOLIO $edge
    node check_study_browser.cjs C:/src/FOLIO $edge
    py -3.12 -X utf8 check_gln_sources.py --checkout C:/src/gln
    py -3.12 -X utf8 check_openai_sources.py --source-dir $sources --gln-checkout C:/src/gln --packet C:/src/TENSOR-sources

The browser exercised 15,476 lab states, reset and script-free diagrams.
All eight paths and 1,000 concepts passed with scripts on and off. Lessons
301–1,000 passed the 360 and 1,250 px layout, concept and keyboard checks.

The gln comparison at `9924a353b78b2920c20fdf585ae0e302d6206451`
matched 29 signatures and 103 source links in 51 lessons. The openai/math
comparison at `a2bbc6fd79ca59f967fa6599169d1e688ca75185` matched 56
fingerprints, 11 pairs of headers, 278 readings in 182 lessons, 68 guide
links and the two local PDF inputs. These are text, link and digest checks.
No Lean build, comparator run or axiom audit was performed.

## Staged edition

    $edition = "$verify/edition"
    $assets = "$edition/tensor-drive/TENSOR"
    $catalog = "$edition/catalog/tensor/reading.json"
    node capture_folio_snapshot.cjs C:/src/FOLIO $edge "$verify/figures"
    $env:PYTHONPATH = "C:/src/OCTAVO/.local/tensor-tools"
    py -3.12 -X utf8 export_folio.py --drive-folder $assets --catalog $catalog --fonts C:/Windows/Fonts --figures "$verify/figures"
    py -3.12 -X utf8 check_publication.py --drive-folder $assets --catalog $catalog --previous-catalog $prior
    py -3.12 -X utf8 "$edition/.local/preview_tensor.py" --folio C:/src/FOLIO --drive-root "$edition/tensor-drive" --check
    node check_folio_browser.cjs C:/src/FOLIO $edge $assets $catalog

The staged OCTAVO preview read 1,000 lessons, 1,000 concepts and 109 routes,
including the registered covers and thumbnails. All 2,109 identities, 109
route sequences and 8,572 asset bindings checked out. Each work was opened at
356 px with scripts off and on and at 1,220 px in two columns. No layout
findings across 6,327 views. The reading links now open the browser
edition. The final staged catalog for TENSOR `825a7401b84750e017fb0f850bc278d760318f89`
has SHA-256 `f556f49e988bf926382ebfa198711ac7ee8fa4b004712da19e1b25352b68df4e`.
Real device, mounted storage, synchronization and publication through OCTAVO
remain separate checks.
