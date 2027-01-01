# 03 · Deliver the course and preserve existing readers

Input TENSOR `53e1d8cba1a35333e1f2e036d27817cb66359612` plus
[the 100 lessons](01-seminar.md) and [four Black Belt stripes](02-skillpaks.md).
Commands below ran at the TENSOR root on Windows. All staging paths are
local scratch space. The [production guide](../../../../lesson-production.md)
gives the reproducible commands for a new checkout.

## Two browser builds

    py -3.12 -X utf8 check_repository.py --site .local/volume-xi/site1
    py -3.12 -X utf8 check_repository.py --site .local/volume-xi/site2
    py -3.12 -u -m http.server 0 --bind 127.0.0.1 --directory .local/volume-xi/site2
    node check_delivery_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:49645/
    node check_seminar_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:49645/

The two builds agreed byte for byte on `TENSOR-1100.zip`, 1,251 files,
6,018,276 bytes, SHA-256
`2ab5e93703d7068d9c97b5aec1d41c2c14ee2c99d24dd4f98f5f6c44761423b5`.
The package includes all eight handouts and the Lean file. The hosted build
adds the oral guide, 14 SkillPaks files, a map link, the ZIP and its receipt.
The gallery and belt contrast adjustments between builds affect the pilot only.

The [delivery check](../../../../check_delivery_browser.cjs) fetched the
receipt, exam and proof source, opened a concept and a curve, reached 1100
by keyboard, checked the sealed answer, then returned through 1001 to
workshop 1000. It passed at 390 and 1250 px with scripts and 360 px without.
The same three widths worked after extracting the ZIP, blocking network
access and opening the local pages. Archive inspection checked unique
relative names, PDF count, final workshop bytes, Lean bytes and absence of
the two browser companions. The [oral test](../../../../check_seminar_browser.cjs)
passed at 1250, 360 and 720 px with scripts, the last at doubled text,
and at 320, 375 and 1280 px without scripts.

## Prior download

    git archive --format=zip --output=.local/volume-xi/legacy-source.zip 53e1d8cba1a35333e1f2e036d27817cb66359612
    py -3.12 -m zipfile -e .local/volume-xi/legacy-source.zip .local/volume-xi/edition-1000
    py -3.12 -X utf8 .local/volume-xi/edition-1000/package_course.py

The old tree produced `TENSOR-1000.zip`, 1,137 files, 5,428,978 bytes,
SHA-256 `3412fc8efc06f98825963d6b447aaca7e8b6d601f3d4bedd7c99954988fce155`.
This matches the original public download. The [workflow](../../../../.github/workflows/course.yml)
checks out the same commit separately and verifies both checksums before
publishing. Local preview builds need only the new edition.

## Staged FOLIO edition

FOLIO was at `8fa7f379f7c71113ff516da58953bfbea99dedeb`. OCTAVO was at
`9d7ef1d5e26a97f26c2932e9fcb88375526e2969`. The previous reading catalog
had SHA-256 `f556f49e988bf926382ebfa198711ac7ee8fa4b004712da19e1b25352b68df4e`.
Copied its separate figure cache, then refreshed the changed workshop and
100 new lessons. The capture argument list below is the ordered filename
slice for 1000 through 1100. The temporary Python module path supplied the
export dependencies without changing another project.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    $files = py -3.12 -X utf8 -c "from check_lessons import Curriculum, ROOT; c=Curriculum(); c.feed((ROOT/'curriculum.html').read_text(encoding='utf-8-sig')); print(*c.lessons[999:1100],sep=chr(10))"
    node capture_folio_snapshot.cjs C:/src/FOLIO $edge .local/volume-xi/figures $files
    $drive = ".local/volume-xi/edition/tensor-drive/TENSOR"
    $reading = ".local/volume-xi/edition/catalog/tensor/reading.json"
    py -3.12 -X utf8 -c "import sys,runpy;sys.path.insert(0,'C:/src/OCTAVO/.local/tensor-tools');sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')" export_folio.py --drive-folder $drive --catalog $reading --fonts C:/Windows/Fonts --figures .local/volume-xi/figures
    py -3.12 -X utf8 check_publication.py --drive-folder $drive --catalog $reading --previous-catalog E:/src/tensor-coordination/verification/edition/catalog/tensor/reading.json
    node check_folio_browser.cjs C:/src/FOLIO $edge $drive $reading
    py -3.12 -X utf8 .local/volume-xi/edition/.local/preview_tensor.py --folio C:/src/FOLIO --drive-root .local/volume-xi/edition/tensor-drive --check

The first export refused the 48-item list because the portable contract
caps links at 40. Split the reader sequence at the sixth stop and linked
the two 24-item halves. Both directions and all 48 items in order passed.
The browser still has one Synthesis path. All 2,109 old identities and
109 earlier route sequences survived. The refreshed catalog had SHA-256
`9a8112bd3a179f06a2b40cd2fbae00f0a95141b09ac759f383712fa10f176a00`.

The checker verified 9,442 asset bindings across 2,321 works. These comprise
2,321 Markdown files, 2,321 portable HTML files, 1,221 full covers and as
many thumbnails, plus 2,358 figure PNGs. All works passed at 356 px with
scripts off and on, then at 1220 px in two columns. A local fixture supplied
the catalog and simulated remote storage for the FOLIO consumer. It read
1,100 lessons, 1,100 concepts, 121 routes and the registered artwork.

No mounted Drive or new public FOLIO catalog was used. Physical Android
and learner testing remain open. See [the wave](../WAVE.md) for release status.
