# 04 · Local delivery and reader compatibility

This is local verification of the 1,200-lesson writing pass. The input
is `faf067c5b7292c21a90e3fb2d020a2c1842484a8` with the
[lessons](02-recovery.md) and [optional Red levels](03-skillpaks.md).
Only workshop 1100 changes among earlier lessons. It links to 1101 while
keeping the return to 1001. The original lesson names, concept anchors
and path order stay stable. This wave does not deploy a site or write to
a mounted library.

## Earlier archives

    git archive --format=zip --output=.local/volume-xii/legacy-1000.zip 53e1d8cba1a35333e1f2e036d27817cb66359612
    git archive --format=zip --output=.local/volume-xii/legacy-1100.zip 14e322535c06ef0ebbb0c04cb4d6715706c8732d
    py -3.12 -X utf8 .local/volume-xii/archives.py

The local helper extracted both archives into separate directories,
ran each original `package_course.py` using Python 3.12, and compared
SHA-256. The [course workflow](../../../../.github/workflows/course.yml)
uses the same two revisions. Both downloads matched their earlier digests.

| Edition | Files | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| 1,000 | 1,137 | 5,428,978 | `3412fc8efc06f98825963d6b447aaca7e8b6d601f3d4bedd7c99954988fce155` |
| 1,100 | 1,251 | 6,018,276 | `2ab5e93703d7068d9c97b5aec1d41c2c14ee2c99d24dd4f98f5f6c44761423b5` |

## Local edition

Use a fresh staging directory for each build. The download resolves
relative to the staged home so the local link serves the actual new ZIP.
The extracted package has no self-download link. Its guides, handouts
and proofs work offline. The optional game and oral guide stay separate.

The first documentation check flagged two stale headings in the
returning-reader guide. Correcting them allowed the initial two builds
to pass. The third build restored the planned name of the Red region.
The final two include the three review links at the start of the book.

    py -3.12 -X utf8 check_repository.py --site .local/volume-xii/site4
    py -3.12 -X utf8 check_repository.py --site .local/volume-xii/site5
    py -3.12 -X utf8 .local/volume-xii/zip-check.py

Both builds produced 1,383 identical files in each site. The course
contained 1,346 HTML pages, 24,336 local links, 1,200 concept cards and
2,447 illustrations after the foundations. The ZIP contained 1,365
files in 6,604,918 bytes. Its SHA-256 was
`747ba6c7c97e1c815b884bc597bcb1574f6dd8fe1ec16615e9798a42b4374312`.
The local inspection script checked the receipt, every path, archive
integrity and file contents before and after extraction. It counted
nine PDFs, two Lean files, four stylesheets, two scripts, the license
and a start guide in addition to the HTML. An initial readback looked
for the volume title on the final workshop. The corrected assertion
checks that workshop's own heading, “Defend a reconstruction theorem”.

To repeat the interaction checks, start the server in another shell.
The port below was assigned on loopback for the final run. Extract
the ZIP before using the file URL.

    py -3.12 -u -m http.server 62733 --bind 127.0.0.1 --directory .local/volume-xii/site4
    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    $local = "http://127.0.0.1:62733/"
    node check_delivery_browser.cjs C:/src/FOLIO $edge $local
    node check_seminar_browser.cjs C:/src/FOLIO $edge $local
    node check_skillpaks_browser.cjs C:/src/FOLIO $edge $local
    node check_delivery_browser.cjs C:/src/FOLIO $edge file:///E:/src/tensor/.local/volume-xii/download/TENSOR/

The server and extracted copy passed at 390 and 1250 px with scripts
and 360 px without scripts. The disk run rejected any HTTP request.
The [test](../../../../check_delivery_browser.cjs) followed a concept,
a curve, the handoff at 1100, the final defense and the return through
the seminar to Volume X. It checked that all three review links in the
book guide were visible. The hosted test checked
both proof files, both new and previous defenses, and the ZIP digest.
The oral guide passed six settings, including 320 px with scripts off
and doubled text at 720 px. The full campaign passed on disk and on
loopback. The server was stopped after the checks.

## Portable edition

FOLIO input `8fa7f379f7c71113ff516da58953bfbea99dedeb`.
OCTAVO input `9d7ef1d5e26a97f26c2932e9fcb88375526e2969`.
The 1,100-lesson comparison catalog has SHA-256
`9a8112bd3a179f06a2b40cd2fbae00f0a95141b09ac759f383712fa10f176a00`.
Keep its earlier figures separate. The local pass copied that cache,
refreshed 101 changed or new lessons, then refreshed the ten edited
answers again. To capture all figures from a fresh checkout, omit the
last list of filenames as in [lesson production](../../../../lesson-production.md#export-to-folio).
The browser uses one Recovery path. Each of its two portable checklists
holds 24 readings, with reciprocal links across the break at stop 6.

The two capture commands below give the equivalent replay with the final
files. The ten listed in the second command were rechecked after the
second reading. The local Python invocation used the existing OCTAVO
dependencies without installing anything into a sibling project.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    $files = py -3.12 -X utf8 -c "from check_lessons import Curriculum, ROOT; c=Curriculum(); c.feed((ROOT/'curriculum.html').read_text(encoding='utf-8-sig')); print(*c.lessons[1099:1200],sep=chr(10))"
    node capture_folio_snapshot.cjs C:/src/FOLIO $edge .local/volume-xii/figures $files
    node capture_folio_snapshot.cjs C:/src/FOLIO $edge .local/volume-xii/figures workshop-beyond-the-trace.html forget-the-horizontal-coordinate.html an-orientation-for-three-roots.html the-orbit-and-the-odd-move.html two-computations-of-one-trace.html workshop-same-factors-different-lattices.html three-jobs-in-one-recovery-proof.html assemble-the-multiplicity-proof.html different-maps-at-different-places.html workshop-what-traces-determine.html
    $drive = ".local/volume-xii/edition-final/tensor-drive/TENSOR"
    $reading = ".local/volume-xii/edition-final/catalog/tensor/reading.json"
    $previous = ".local/volume-xi/edition/catalog/tensor/reading.json"
    py -3.12 -X utf8 -c "import sys,runpy,pathlib;sys.path[:0]=[str(pathlib.Path(sys.argv[1]).parent),'C:/src/OCTAVO/.local/tensor-tools'];sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')" export_folio.py --drive-folder $drive --catalog $reading --fonts C:/Windows/Fonts --figures .local/volume-xii/figures
    py -3.12 -X utf8 check_publication.py --drive-folder $drive --catalog $reading --previous-catalog $previous
    node check_folio_browser.cjs C:/src/FOLIO $edge $drive $reading
    py -3.12 -X utf8 .local/volume-xii/edition-final/.local/preview_tensor.py --folio C:/src/FOLIO --drive-root .local/volume-xii/edition-final/tensor-drive --check

Catalog SHA-256
`b0f87a7c53a677c33ee6d85abc7c1ffae23cbf781fe86dae0c895626a1847386`.
All 2,321 earlier work IDs and 121 ordered reading lists survived.
The [catalog check](../../../../check_publication.py) verified 10,320
asset bindings for 2,533 works. It read 2,533 Markdown and 2,533 HTML
documents, 1,333 covers with their thumbnails and 2,588 figure PNGs.
The local FOLIO consumer fixture used simulated storage. It verified
1,200 lessons, 1,200 concepts, 133 routes and the registered cover art.

All 2,533 works passed with scripts disabled and enabled at 356 px,
then at 1220 px with two columns and 80% text. All network requests
were blocked in the isolated reader frames. No physical device, mounted
Drive, remote library or live deployment was used for this verification.
