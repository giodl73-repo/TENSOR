# Contributing to TENSOR

Open [one curve](one-curve.html), change the prime and explain the count you
expect. Use the [teaching panel](.roles/ROLE.md) to identify a concrete learner
problem. Include the smallest example that exposes it, a second case and the
evidence that the change helped.

1. Read [lesson production](lesson-production.md) before editing lessons. Keep
   existing paths, IDs and browser progress keys. Update a scorecard only after
   reviewing what the reader now sees.
2. Run `python -X utf8 check_repository.py` with Python 3.12 or later and
   `git diff --check`. Use the [acceptance record](ACCEPTANCE.md) to select
   additional print, keyboard, export and source checks. Record both a failing
   case and a successful recovery where behavior changes.
3. Include source revisions, assumptions and the limits of any calculation.
   Keep unlicensed papers, private source packets, credentials, generated ZIPs,
   local catalogs, editor state and review screenshots outside Git.

By contributing you offer your own software, scripts and ordinary technical
documentation under MIT and your original course prose, illustrations and
teaching materials under CC BY-NC 4.0. Preserve authorship, source-specific
terms and the [scoped license](LICENSE.md). Identify third-party material
and the permission to distribute it before including any copy.
