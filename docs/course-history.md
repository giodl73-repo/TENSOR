# How the course moved

TENSOR began as [a course in RADIX](https://github.com/giodl73-repo/RADIX/pull/20).
The first four volumes entered the main branch together. The next six volumes
and the pass through earlier research readings followed in seven local checkpoints.
The RADIX column includes local source identifiers for provenance. The TENSOR
column names commits in this repository.

## Import record

| Checkpoint | RADIX source commit | TENSOR commit |
| --- | --- | --- |
| PR 20 · Volumes I–IV | `0e819cb4e4022169713de5ce76a2aba179b97bd1` | `f676d722363ebef59ff9a425aa0f673deb9a007a` |
| V · Correspondence | `aca1a90157bb446d3cd1b9c4a3b31e009cad7b23` | `96fd91f7a6d44054c955d70ac38e08e56ad0e46e` |
| VI · Local to global | `c139b8acd13ffa353c7e55fea533e5179dd13527` | `a03a9e958f58c71304a749a1a2c35b0b3ced24fb` |
| VII · Geometry | `d867f164822168fa19fd06b142847df7e9647ce5` | `ee70b927846438c5e8586535c9f8b0ccf206b613` |
| VIII · Symmetry and spectra | `d0d36f1ca290e9596b4fe13050f96a1ea600f2e9` | `60a2bfebf5412467a722968d3ec2c97cb67d8e1e` |
| Earlier readings in 70 lessons | `33fb8480bb1851e2dea494eb9852a883cf225f44` | `63be4c397232df63bae5eed7958fece964554b02` |
| IX · Tensors and geometry | `aa1b0f9eac5752778ffdd942687004fde6e0e0af` | `12a58bd4343e524e8006d081fbefc1bc7001b13b` |
| X · Research | `f6d5acd260e98b952975c12adfe4a59ffe185742` | `efb031c8a99f700fcba40beb0551a598a5cba51e` |

The split used `git subtree split --quiet --prefix=projects/tensor f6d5acd260e98b952975c12adfe4a59ffe185742`
from RADIX. The source subtree and the new root tree matched for all eight
checkpoints. The final tree was `ec85edabc1a14ea128f092bcd0d6083e65f5e220`
with 1,181 tracked files. The standalone changes follow that import and are
described in the [acceptance record](../ACCEPTANCE.md). The original teaching
pages and handouts retain their filenames and credits.

## Volume V and the Langlands path

The [Correspondence book](../correspondence-book.html) added 100 lessons, the
[first 32-lesson path](../langlands-path.html) and the [twist assessment](../output/pdf/defend-the-twist.pdf).
The editorial mean was 29.27/32. Revisit [the teaching review](../curriculum-review.md)
and run `python check_twists.py` for the twist examples.

## Volume VI and the local to global path

The [next book](../local-global-book.html) added the conductor, reflection
sign, central values and [a separate exam key](../output/pdf/defend-the-center.pdf).
The editorial mean was 29.47/32. Reviewers distinguished exact computations
from numerical estimates. The [check](../check_twists.py) compares both.

## From the geometry book to the research workshop

Volumes VII–X extended the independent arithmetic checks to families of
curves, spectra, convolution and a rank-four comparison. Their editorial means
were 29.94, 30.04, 30.37 and 30.25 out of 32. The reading pass added 28
source comparisons in the original 400 lessons and 42 in Volumes V–VIII.
The [current review](../curriculum-review.md) lists the questions still
needing reader evidence. The [source guide](../openai-math.html) connects
the examples to the pinned statements.

The last local RADIX course package had SHA-256
`d5915b43c77e9809f567a64c3885f973559a1a8b41ce8bd8b4863db0dd54ba43`.
The corresponding staged FOLIO catalog had SHA-256
`39a244d94383a7a741de82b985f3774bc62c79da1cc728c011ed2b8e69a69b53`.
The new package has its own license and home page footer. Use the previous
catalog as the identity baseline when verifying the standalone export.
