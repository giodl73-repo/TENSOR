# Pulse 01 · Independent checkout

## Input and recovery

The import used the following commands from RADIX and the new TENSOR checkout.

    git subtree split --quiet --prefix=projects/tensor f6d5acd260e98b952975c12adfe4a59ffe185742
    git fsck --full
    git rev-parse HEAD^{tree}
    py -3.12 -X utf8 -c "from package_course import course_files;course_files()"

The root tree `ec85edabc1a14ea128f092bcd0d6083e65f5e220` contains 1,181
tracked files. The root at each [mapped revision](../../../../docs/course-history.md)
matches its RADIX subdirectory. At TENSOR `efb031c8a99f700fcba40beb0551a598a5cba51e`
the package lookup raised FileNotFoundError for a license above the checkout.
Link the scoped license from the course home and require the package traversal
to find it. The original grants and handout credits remain intact.

## Checks on the standalone changes

    py -3.12 -X utf8 count_points.py 5 7 13
    py -3.12 -X utf8 count_points.py 2
    py -3.12 -X utf8 count_points.py 9
    py -3.12 -X utf8 count_points.py 5 7
    py -3.12 -X utf8 package_course.py
    py -3.12 -X utf8 package_course.py

Eight points at each prime, traces −2, 0 and 6. Both bad inputs exited 2.
Retrying gave the two original counts. Each package run checked 1,000
scorecards, 1,000 examples, 1,122 HTML pages, 19,967 local links and 1,000
concepts. Both ZIPs gave SHA-256
`a142e0f49e81861cb96cd8318d38c52c61f1e5d7db39e452593a07c8fc428053`.
The list of 1,137 entries matches the previous ZIP. Decompressed bytes changed
only for LICENSE.md, START-HERE.txt and index.html. The handouts and lesson
pages are identical.

    py -3.12 -X utf8 check_twists.py
    py -3.12 -X utf8 check_geometry.py
    py -3.12 -X utf8 check_spectra.py
    py -3.12 -X utf8 check_convolution.py
    py -3.12 -X utf8 check_research.py

All five passed. Cases include 61 twists, 649 smooth settings, 6,875 tensor
coefficients, 520 binary one- and two-copy contractions and the rational
bound on the derivative. See [production](../../../../lesson-production.md)
for scope. Further mathematical review remains open.

## Repository setup

The first `charter-repo check . --json` found the acceptance record missing.
`charter-repo setup .` kept the existing README and six roles and added
startup instructions and a blank record. The five missing evidence items
were resolved by recording the actual fixtures and results. Recheck setup
and a clean copy in [public delivery](pulse-04.md).
