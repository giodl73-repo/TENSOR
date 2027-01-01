# 06 · Publish Local fields and reciprocity

The [tested course](https://github.com/giodl73-repo/TENSOR/commit/64ef67bc93dcd1e91a728424f7ed69e468ec6670)
is on `codex/volume-xiii`. Its base is the
[Volume XII merge](https://github.com/giodl73-repo/TENSOR/commit/31c5e78575c9510acf8341d7320ca3680d6076da).
The [clean checkpoint](05-checkpoint.md) records the grade, proof,
browser, catalog and search checks. The release notes, direct start
link and older-edition links are documentation changes. They leave
the student ZIP, game and article files unchanged.

## Before publishing

    py -3.12 -X utf8 .local/volume-xiii/verify-public.py --previous
    py -3.12 -X utf8 check_repository.py
    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check . --json
    git diff --check
    git diff --cached --check

Before this release the public home linked to 1200. All three public
ZIPs, their SHA-256 receipts and every compressed member agreed with
the rebuilt [earlier editions](04-edition.md#earlier-archives).
Retain all three when adding 1300.

## Deployment evidence

Open a pull request against `main`. The [Course workflow](../../../../.github/workflows/course.yml)
runs **Verify course and offline edition** and **Check repository and
reader search**. Merge the reviewed head after both pass. The
[run history](https://github.com/giodl73-repo/TENSOR/actions/workflows/course.yml)
records the actual revisions, job conclusions and deployment. The
publish job runs on the push to main.

    $site = "https://giodl73-repo.github.io/TENSOR/"
    $chrome = "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
    node check_delivery_browser.cjs .local/browser $chrome $site
    node check_seminar_browser.cjs .local/browser $chrome $site
    node check_skillpaks_browser.cjs .local/browser $chrome $site

After publication, compare the site with the [tested inventory](05-checkpoint.md#clean-source-and-hosted-behavior).
Verify that the [home page](https://giodl73-repo.github.io/TENSOR/)
points to the [new archive](https://giodl73-repo.github.io/TENSOR/TENSOR-1300.zip)
and [book](https://giodl73-repo.github.io/TENSOR/reciprocity-book.html).
Follow [1200](https://giodl73-repo.github.io/TENSOR/workshop-what-traces-determine.html)
to [1201](https://giodl73-repo.github.io/TENSOR/which-error-is-smaller.html),
compare the [exam](https://giodl73-repo.github.io/TENSOR/output/pdf/defend-the-splitting-rule.pdf)
and [proof file](https://giodl73-repo.github.io/TENSOR/proofs/Reciprocity.lean),
and open [Copper I](https://giodl73-repo.github.io/TENSOR/skillpaks/#level-29).
Recompute all four ZIP hashes, extract the public student package and
repeat the delivery check on its file URL with the network blocked.

This release covers GitHub and Pages. The FOLIO catalog stays in
isolated local staging. Record future mounted-reader checks, physical
device observations, independent mathematical review and teaching
results separately.
