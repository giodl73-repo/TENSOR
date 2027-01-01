# Pulse 04 · Public delivery

## Gate

From a clean checkout of the [public repository](https://github.com/giodl73-repo/TENSOR),
run the following commands. Use a fresh output directory.

    python -X utf8 check_repository.py --site .local/site
    charter-repo check . --json
    git diff --check
    git status --short

Compare the hosted checksum and download with the local build. Follow links
from the [home](https://giodl73-repo.github.io/TENSOR/), use a lab, open a
concept, a handout and the [seminar](https://giodl73-repo.github.io/TENSOR/docs/proposals/grand-unified-seminar.html).
Test the previous RADIX destination before linking to the new home.

## First public edition

The first public main commit `825a7401b84750e017fb0f850bc278d760318f89`
passed the [Linux check and deployment](https://github.com/giodl73-repo/TENSOR/actions/runs/53100984899).
The preflight compared all 1,140 staged files with the archive and the
three additional public files. A review of the eight imported commits and
1,207 current files found no matching credentials, private keys or personal
home paths in the checked patterns.

    git -c credential.helper= -c core.autocrlf=false clone --single-branch https://github.com/giodl73-repo/TENSOR.git fresh
    cd fresh
    git fsck --full
    git diff --check HEAD^ HEAD
    charter-repo check . --json
    py -3.12 -X utf8 check_repository.py --site .local/site
    git status --short

The unauthenticated clone was clean after validation. CHARTER had zero findings,
recognized six roles, six decision sections and the verification map. Repeating
`charter-repo setup .` in the source checkout preserved the startup and
acceptance files. The fresh ZIP and the hosted download matched the
[first local digest](pulse-01.md) and every decompressed entry. The old
RADIX directory and new repository returned HTTP 200.

## Navigation check

An initial browser probe counted 900 items by an optional search attribute.
The first book uses the ordered list without that attribute. Checking the
actual list structure found all 1,000 entries. The probe reached the cofinite
concept, changed the field in the first lesson, recovered from an empty
search and reached workshop 1,000 at 390 and 1,250 px, plus 360 px without
scripts. The seminar checks also passed all six views on the public site.

After that deployment, use direct lesson URLs for readers on GitHub.
Expose the ZIP and seminar from the course home and keep the returning
reader prompts in [one guide](../../../../docs/returning-readers.md).
The updated ZIP is 5,428,978 bytes with 1,137 entries, SHA-256
`3412fc8efc06f98825963d6b447aaca7e8b6d601f3d4bedd7c99954988fce155`.
The new home is the only changed archive member compared with the first deployment.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    py -3.12 -X utf8 check_repository.py --site .local/review
    node check_delivery_browser.cjs C:/src/FOLIO $edge https://giodl73-repo.github.io/TENSOR/
    node check_seminar_browser.cjs C:/src/FOLIO $edge https://giodl73-repo.github.io/TENSOR/
    git diff --check

The local preview and the [updated public deployment](https://github.com/giodl73-repo/TENSOR/actions/runs/53102380182)
at `b2c097866cfc60cdfaceaca308399d35eed4dbd4` passed the three course
views and six seminar views. Both scripts used Edge 159.0.4402.78. All
1,137 ZIP members and the served checksum matched. The course, first curve,
lesson 401, final workshop, concept page, handout, license and proposal
all returned HTTP 200. A repeat build targeting the existing output directory
exited 2 without overwriting that directory. The later package run reproduced
the updated digest.

The [RADIX handoff](https://github.com/giodl73-repo/RADIX/pull/21),
[launcher registration](https://github.com/giodl73-repo/NETWORK/pull/87)
and [profile link](https://github.com/giodl73-repo/giodl73-repo/pull/30)
merged with their reviewed files. The original source remains available.
The [open teaching and proof questions](../../../../ACCEPTANCE.md) remain
separate from delivery.
