# 04 · Browser, download and portable reader

The comparison revision is `31c5e78575c9510acf8341d7320ca3680d6076da`.
The authoring copy under `.local/volume-xiii/pilot` began at that Git
archive. The manifest allowed only reviewed differences and verified
the original bytes of every target before applying them. Local inspection
scripts and generated downloads remain outside the source distribution.

## Local edition

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    py -3.12 -X utf8 check_repository.py --site .local/volume-xiii/site-b
    py -3.12 -X utf8 .local/volume-xiii/zip-check.py --pilot
    node check_delivery_browser.cjs C:/src/FOLIO $edge file:///E:/src/tensor/.local/volume-xiii/download-a/TENSOR/
    $local = "http://127.0.0.1:51420/"
    node check_delivery_browser.cjs C:/src/FOLIO $edge $local
    node check_seminar_browser.cjs C:/src/FOLIO $edge $local

The first build used `site-a` and the candidate root. The second uses the
integrated checkout. To repeat the browser check, serve the staged site on
a loopback port and use that URL. The student ZIP has 1,479 entries,
including 1,458 HTML files, ten PDFs and three Lean files. It measures
7,186,127 bytes. SHA-256
`02af331f3cefa0be5142c4dca820e2fa4fd93d514476e168d67f1aebfaecb38b`.
Every ZIP member passed CRC, safe path, case uniqueness, source byte
and extracted-byte comparisons. The separate character, oral companion,
graduate preview and instructor Lean files stay out of the ZIP.

The served and extracted courses passed at 390 and 1250 px with scripts
and 360 px without. The disk run blocked network requests. Both reached
the concept directory, counted points, visited the seminar and recovery
defenses, followed the link to 1201 and opened the solution at 1300.
The oral companion passed its desktop, phone, 200% text and static checks.
The fourth Copper trial, like the other trials, is separate from the
download. The first trial received a fresh branch problem after site A.
Use the final site for the campaign.

## Earlier archives

    py -3.12 -X utf8 .local/volume-xiii/legacy.py

For each pin below the local script used `git archive --format=zip`,
extracted a fresh folder, ran its own `py -3.12 -X utf8 package_course.py`,
compared the result with the [workflow receipt](../../../../.github/workflows/course.yml)
and checked all compressed entries. All three matched. The workflow
rebuilds them independently on Linux and verifies four receipts.

| Edition | Revision | SHA-256 |
| --- | --- | --- |
| 1000 | `53e1d8cba1a35333e1f2e036d27817cb66359612` | `3412fc8efc06f98825963d6b447aaca7e8b6d601f3d4bedd7c99954988fce155` |
| 1100 | `14e322535c06ef0ebbb0c04cb4d6715706c8732d` | `2ab5e93703d7068d9c97b5aec1d41c2c14ee2c99d24dd4f98f5f6c44761423b5` |
| 1200 | `31c5e78575c9510acf8341d7320ca3680d6076da` | `747ba6c7c97e1c815b884bc597bcb1574f6dd8fe1ec16615e9798a42b4374312` |

## Portable edition

FOLIO revision `8fa7f379f7c71113ff516da58953bfbea99dedeb`.
OCTAVO tools checkout `9d7ef1d5e26a97f26c2932e9fcb88375526e2969`.
The baseline catalog has SHA-256
`b0f87a7c53a677c33ee6d85abc7c1ffae23cbf781fe86dae0c895626a1847386`.
A local copy of the prior image cache was checked against the reviewed
lesson hashes. Re-capture the changed 1200 and new lessons 1201–1300.
These commands show the project-relative reproduction after integration.

    $files = Get-Content -Raw .local/volume-xiii/renew.json | ConvertFrom-Json
    node capture_folio_snapshot.cjs C:/src/FOLIO $edge .local/volume-xiii/figures $files
    $drive = ".local/volume-xiii/edition/tensor-drive/TENSOR"
    $reading = ".local/volume-xiii/edition/catalog/tensor/reading.json"
    $previous = ".local/volume-xii/edition-final/catalog/tensor/reading.json"
    py -3.12 -X utf8 -c "import sys,runpy,pathlib;sys.path[:0]=[str(pathlib.Path(sys.argv[1]).parent),'C:/src/OCTAVO/.local/tensor-tools'];sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')" export_folio.py --drive-folder $drive --catalog $reading --fonts C:/Windows/Fonts --figures .local/volume-xiii/figures
    py -3.12 -X utf8 check_publication.py --drive-folder $drive --catalog $reading --previous-catalog $previous
    node check_folio_browser.cjs C:/src/FOLIO $edge $drive $reading
    py -3.12 -X utf8 .local/volume-xiii/edition/.local/preview_tensor.py --folio C:/src/FOLIO --drive-root .local/volume-xiii/edition/tensor-drive --check

The export preserves 2,533 earlier work IDs and 133 ordered route lists.
It contains 1,300 lessons, 1,300 cards and 145 checklists with 11,201
asset bindings. The browser path remains continuous. The reader uses
**Measure a prime** and **Assemble the places**, linked lists of 24
readings apiece with the second half starting at 1251.

The new local catalog has SHA-256
`f57e3c40e2f065ddeb6d9e41f6421a70bbbd171c8f586d9c6dfffd9e8e270331`.
At 356 px with scripts off and on, and at 1220 px in two columns,
all 2,745 works loaded with zero findings. The local FOLIO adapter
verified the counts, edition pins, document bytes, covers and thumbnails.
The preview used local metadata and a separate directory. No mounted
library or external catalog was changed. Test the mounted reader and
physical Android hardware separately before claiming those results.
