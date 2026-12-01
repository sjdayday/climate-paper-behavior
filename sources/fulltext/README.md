# Paper inputs for scoring: transcripts and PDFs

What a scorer is given for each paper, how it is made, and where it falls short. A scorer prompt has three parts: the instrument (the operational strip, `../paper-behavior-codebook_v0.2_operational-strip.md`), the paper (this folder) and the task wrapper (`../scorer-task-wrapper_v1.txt`). `scripts/run_scorer.py` puts them together and sends them. Nothing here states the study's hypothesis.

## What is here

| Paper | Transcript | PDF given to the scorer | Pages | Made from |
|---|---|---|---|---|
| LS11 | `ls11_fulltext.txt` | `../loehlescafetta1206.5845v1.pdf`, unchanged | 47 | the same file |
| FR11 | `fr11_fulltext.txt` | `fr11_article.pdf` | 8 | `../Foster_2011_Environ._Res._Lett._6_044022.pdf` with its first page, the publisher's download cover sheet, removed |

sha256, as built on 2026-11-27 with poppler 24.02.0 and qpdf 11.9.0:

```
5479128ad9babd6f7e926b5dae0550e92eede1a32fc173f4c780f13a2039e348  ls11_fulltext.txt
27b04df2d80b07adbf87ebdbdf0502cb4002747f3bd36fb312ecc67acceb74e4  fr11_fulltext.txt
1ec6c4463b865539d28397a110ce3aab9a781d071efd95f0b800d6fe74c80d4a  fr11_article.pdf
2b7b17d5c1df1b9c85f284e01de2db6b5c4e20a7eebaec6dd55aa10b1edb32dd  ../loehlescafetta1206.5845v1.pdf
```

## The rule (candidate amendment r34, pending sign-off)

For every paper the scorer receives two renderings of the same pages: a transcript, and the PDF the transcript was extracted from.

1. **The transcript is made mechanically** by `scripts/extract_fulltext.py`. Text is extracted page by page with poppler's `pdftotext`, each page is prefixed with `=== ARCHIVE PAGE n ===`, and only character-level cleanup is applied: control characters, soft hyphens and form feeds removed, ligatures expanded, unusual spaces made ordinary, blank lines collapsed. Nothing is summarised, re-typed or omitted. Words split across lines stay split, and printed page numbers and running heads stay in the text.
2. **Text order is the PDF's content-stream order** (`pdftotext -raw`). The script also extracts each page with poppler's layout analysis and reports how far the two word orders agree. Where they agree the order is not in doubt. Where they disagree, the page is checked against the PDF, and the paper is extracted in layout order (`--order layout`) only if content-stream order is wrong. The order used is recorded in the transcript's header.
3. **Front matter that is not part of the article is removed from the PDF first**, and the removal is recorded in the table above. A publisher's cover sheet is not the paper, and it can carry the downloader's IP address and the download time. The transcript is extracted from the trimmed PDF, so the two stay page-for-page identical.
4. **The transcript is the authority for quotations and page anchors; the PDF is a reference copy** for what plain text cannot carry: figures, typeset equations, tables and symbols. `ARCHIVE PAGE n` is page n of the PDF. Page numbers printed on the pages are not used.
5. **Graphical evidence is anchored by its caption.** The scorer quotes the figure's caption from the transcript and cites the page of the figure. This is the one addition to codebook §3, which otherwise asks for a verbatim quotation or an attested absence.
6. **If the two renderings differ in wording**, the scorer quotes the transcript and says so.

Rules 4 to 6 reach the scorer as the header of every transcript. The header's text is the `NOTE` template in the script, so every transcript carries the same wording.

Quotations are checked with `scripts/check_quotes.py`, which reports the page each quote is found on. It ignores only what cannot change the wording: case, line breaks, a hyphen splitting a word across two lines, the style of quotation marks, dashes and degree signs, and a full stop ending the quote.

**Status.** Pending sign-off, and in use for standalone runs meanwhile. Adding the PDF changes what the scorer sees (page images as well as text), so:

- results are not comparable with text-only runs, including the August equivalence probe;
- the rule has to apply to every paper and every scorer model in a comparison;
- the input modality belongs in the configuration record (candidate r28), and text-only against text-plus-PDF is a natural configuration arm (candidate r29);
- cost rises: a PDF page is sent as an image of up to about 1,570 tokens plus its own text, so LS11 adds roughly 90K input tokens per run to a transcript of about 18K.

r34 defines the paper part of the payload, candidate r32 the instrument part and candidate r35 the task wrapper. All three are recorded in `../paper-behavior-codebook_v0.2_operational-strip.NOTES.md` and, since 2026-11-30, in the amendment register (`../paper-behavior-codebook_amendment-register.md`, Part D), which is their place of record.

## Why both renderings

The codebook counts graphical results as evidence (P3's "numeric, tabular, or graphical"; tiers that rest on error bars or on several records plotted together). A text-only scorer cannot see that evidence. In LS11 all six main figures are images on pages 31 to 36, and the text layer holds only their labels. Typeset equations and some symbols do not survive text extraction either.

The transcript stays the authority because quotations have to be checkable by machine against one fixed text, and because explicit page markers are more reliable than counting pages in a PDF.

## Notes on each paper

**LS11.** Pages 1–20 are the main text, 21–28 the references, 29–30 Table 1 and the figure legends, 31–36 the figures, 37–47 the supplement. Printed page numbers restart at 1 on page 37, which is why they are not used as anchors. The two text orders agree on every page except 43 (a table) and 45 (equation 3), where neither order is readable and the PDF is needed. Twelve symbol-font glyphs in equation 3 have no Unicode mapping and are left as extracted. Sixteen lines end in a hyphen where a word or compound breaks across lines.

**FR11.** The published article has 8 pages. The downloaded PDF has 9: page 1 is IOP's cover sheet, which gives the downloader's IP address and the download time. `fr11_article.pdf` is that file without page 1 (`qpdf --deterministic-id IN --pages . 2-z -- OUT`), so archive pages equal the printed page numbers 1–8. Layout order puts text in the wrong sequence on most pages: it starts with the right-hand column on pages 1, 2, 3 and 8 and interleaves the columns on pages 4 and 5 (its word-order agreement with content-stream order runs from 50% to 94% across the eight pages). Content-stream order reads correctly throughout: every page of the transcript was read for continuity across columns and page breaks, and page 4 was compared with the rendered page.

## What the transcripts do not do well

- Superscripts and subscripts are flattened or set on a line of their own: "R2", "CO2", and "0.8o" followed by "C" for 0.8 °C.
- Figure captions and tables sit where the content stream has them, which can interrupt a sentence at the top of a page.
- Equations come through as loose symbols. Tables come through as rows of values without rules.
- Degree signs appear as the PDF encodes them (º, ◦, or a letter o).
- Output depends on the poppler version. The committed transcripts are the pinned artifacts; a rebuild with another version may differ in spacing.

## The older transcripts in the equivalence harness

`src/fable-vs-opus/equivalence-harness/` (v1, the August probe) and `equivalence-harness-v2/` (the crossed re-test, not yet run) each hold an `ls11_fulltext.txt` and an `fr11_fulltext.txt`. The two folders' copies are identical. They are left untouched: the v1 copies are what the August probe's Opus runs were given, and the v2 copies are pinned by that folder's `MANIFEST.sha256`. They should not be used for new runs.

- **LS11 harness copy.** A faithful extraction (93% of its sentences match this folder's transcript word for word; the rest differ only in how superscripts and page breaks fall). It omits the references (pages 21–28) and page 47, so E2–E4 cannot be scored from it, and it has 13 control characters inside words, which defeat exact-match quote checking.
- **FR11 harness copy.** Not the published text. Its abstract and conclusions are verbatim, but only 28% of its sentences (20 of 72) occur in the published article. Its section headings differ from the article's, it cites a paper the article does not cite (Easterling and Wehner 2009), it describes a collinearity check the article does not report (a condition number), and two sections are replaced by bracketed summaries. It has 2,273 words against the article's roughly 5,000.

What follows from the FR11 finding:

- The August probe's Opus runs scored the harness copy. What the other side of that comparison read is not established. The Fable baseline is Pilot Exhibit 2, which gives its source as the published article as fetched in its session and whose page anchors agree with the published pages; yet every paper quotation in it also occurs in the harness copy. The fourteen FR11 claims are verbatim in the harness copy, so the comparison of levels does not depend on the answer. The comparison of FR11 tiers and of its E and P items does. LS11 is not in doubt in this way: its harness copy is a faithful extraction. *(Corrected 2026-11-28. As first written, this said the probe compared two models on identical inputs. That was an assumption the repo does not establish. Only the crossed re-test, which has not been run, puts both models through one payload.)*
- The original pilot exhibit for FR11 (`history/pilot-exhibit-2_FR11.md`, which was in `pilot/` until 2026-11-30) is not affected: its quotations and page anchors agree with the published article.
- The tier-basis edition of that exhibit drew nine supporting phrases from the harness copy. They were replaced from this folder's transcript on 2026-11-27 (see its erratum).
- The crossed re-test should be run on this folder's transcripts. That changes the harness payload and its manifest, so it is a decision to take with r32 and r34, not one made here.

## Rebuilding

```
python3 scripts/extract_fulltext.py sources/loehlescafetta1206.5845v1.pdf sources/fulltext/ls11_fulltext.txt
qpdf --deterministic-id sources/Foster_2011_Environ._Res._Lett._6_044022.pdf --pages . 2-z -- sources/fulltext/fr11_article.pdf
python3 scripts/extract_fulltext.py sources/fulltext/fr11_article.pdf sources/fulltext/fr11_fulltext.txt
echo '"a quotation to look for"' | python3 scripts/check_quotes.py sources/fulltext/fr11_fulltext.txt
```

Needs poppler-utils (`pdfinfo`, `pdftotext`) and qpdf.
