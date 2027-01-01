# 06 · Publish Volume XII on TENSOR

## Release scope

The release starts at `f8f9e36d2d2f45dc0942391271a4a33475f4f914`
on `codex/volume-xii`. The fetched public base was
`14e322535c06ef0ebbb0c04cb4d6715706c8732d`. The [course and search
checkpoint](05-checkpoint.md) records the reviewed lessons, student
download, instructor checks and previous-edition comparison. This step
publishes TENSOR through GitHub and Pages. The reader catalog remains
staged. A mounted library update is a separate operation.

The reader links now open [Volume XII](https://giodl73-repo.github.io/TENSOR/recovery-book.html),
[Red I](https://giodl73-repo.github.io/TENSOR/skillpaks/#level-25) and
the [1,200-lesson download](https://giodl73-repo.github.io/TENSOR/TENSOR-1200.zip).
The original preview and print guide now identify Copper I and later
levels as proposals. These presentation changes leave the student package,
browser companion, review hashes and teaching sequence unchanged.

## Checks before merging

    $chrome = "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
    py -3.12 -X utf8 docs/proposals/graduate/plan.py --write
    py -3.12 -X utf8 docs/proposals/graduate/plan.py
    py -3.12 -X utf8 docs/proposals/graduate/print_guide.py --fonts C:/Windows/Fonts
    py -3.12 -X utf8 docs/proposals/graduate/check_evidence.py --pdf --lean .local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe
    node docs/proposals/graduate/check_browser.cjs .local/browser $chrome
    node check_skillpaks_browser.cjs .local/browser $chrome
    py -3.12 -X utf8 check_repository.py --site .local/volume-xii/release/site
    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check . --json
    git diff --check
    git diff --cached --check

The preview passed its 900 objectives, 36 trials, 108 proposed SkillPaks,
filters and CSV checks. Twelve invalid plans and two broken maps were
rejected. The print check found all 12 bookmarks and 63 reading links.
The cover was checked visually. The updated guide has SHA-256
`d4dcb4123527b572e768ef48f73bbafb3613159856e748f092448e0f854df46f`.
Chrome completed the seven playable maps and all 28 trials, including
the save migrations at levels 20 and 24.

## Delivery evidence

Use the [Course workflow](../../../../.github/workflows/course.yml) on
the reviewed pull request head and again on the merge. Require both
verification jobs before merging. Only the push to main publishes
the site. The pull request and [workflow runs](https://github.com/giodl73-repo/TENSOR/actions/workflows/course.yml)
record the head, merge, job outcomes and deployment. Verify the public
site independently of the runner.

    $site = "https://giodl73-repo.github.io/TENSOR/"
    node check_delivery_browser.cjs .local/browser $chrome $site
    node check_seminar_browser.cjs .local/browser $chrome $site
    node check_skillpaks_browser.cjs .local/browser $chrome $site

Compare the three public receipts and downloaded ZIPs against the
[checked archives](04-edition.md). Extract the public 1,200-lesson ZIP,
then repeat the delivery check with the extracted TENSOR directory as
a file URL and external requests blocked. Confirm a reader can travel
from the previous workshop to the first problem, open the defense and
return to the seminar. These checks cover delivery. Classroom outcomes,
external research verification and physical device trials remain open.
