# xAI file-route probe: grok-4.7, 20261129T214057Z

Written by `scripts/probe_xai_files.py`. Not a scorer run: the requests hold no instrument, no wrapper and no transcript. What the probe is for and how its PDFs are built is at the top of that script. `probe.json` in this folder is the full record, with the text of every request, each reply in full and the summaries of the model's reasoning that xAI returned. This file sets out the same numbers.

## Tokens, by xAI's count

| Request | File | Input | of it cached | Context of the last step | Tool calls | Output | of it reasoning | Cost | Finished |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `baseline` | none | 1,258 | 1,152 | 1,258 | 0 | 61 | 60 | $0.0012 | yes |
| `attach-short` | probe-short.pdf | 2,995 | 1,152 | 2,995 | 0 | 34 | 33 | $0.0045 | yes |
| `attach-long` | probe-long.pdf | 21,235 | 1,152 | 21,235 | 0 | 44 | 43 | $0.0410 | yes |
| `attach-layers` | probe-layers.pdf | 3,772 | 1,152 | 3,772 | 0 | 34 | 33 | $0.0060 | yes |
| `attach-fr11-article` | fr11_article.pdf | 14,031 | 1,152 | 14,031 | 0 | 36 | 35 | $0.0266 | yes |
| `see-long` | probe-long.pdf | 21,370 | 1,152 | 21,370 | 0 | 535 | 412 | $0.0442 | yes |
| `see-layers` | probe-layers.pdf | 3,907 | 1,152 | 3,907 | 0 | 599 | 551 | $0.0097 | yes |
| `tools` | probe-short.pdf | 3,078 | 2,944 | 3,078 | 0 | 2,551 | 2,276 | $0.0170 | yes |
| `browse-layers` | probe-layers.pdf | 8,573 | 4,992 | 4,671 | 1 | 6,934 | 6,855 | $0.0563 | yes |
| `search-layers` | probe-layers.pdf | 8,202 | 4,992 | 4,288 | 4 | 257 | 121 | $0.0305 | yes |

Cost of the requests answered, as xAI reports it: $0.2369.

"Input" is summed over the steps xAI took to answer a request; with no tool call there is one step. "Context of the last step" is `usage.context_details.input_tokens`, which xAI's reference gives as the prompt tokens of the latest context.

## What attaching a file added

The same text with no file took 1,258 input tokens (reply: `READY`).

| Request | File | Pages | Characters of text | Input | Added over the baseline | Tool calls | Reply |
|---|---|---:|---:|---:|---:|---:|---|
| `attach-short` | probe-short.pdf | 2 | 977 | 2,995 | 1,737 | 0 | `READY` |
| `attach-long` | probe-long.pdf | 20 | 40,245 | 21,235 | 19,977 | 0 | `READY` |
| `attach-layers` | probe-layers.pdf | 3 | 2,063 | 3,772 | 2,514 | 0 | `READY` |
| `attach-fr11-article` | fr11_article.pdf | n/a | n/a | 14,031 | 12,773 | 0 | `READY` |

The long file has 39,268 more characters of text than the short one and added 18,240 more tokens: 465 for every 1,000 characters. English prose put into a context in full comes to roughly 200 to 300.

"Characters of text" counts the text the probe wrote into its own PDFs, hidden line included. It is not known here for a file given with `--pdf`.

## In view without a tool call: the 20-page file

The request told the model to call no tool and to list the code words in front of it.

Tool calls in the reply: 0.

Code words of this file in the reply: 20 of 20 (page 1, page 2, page 3, page 4, page 5, page 6, page 7, page 8, page 9, page 10, page 11, page 12, page 13, page 14, page 15, page 16, page 17, page 18, page 19, page 20).

The reply:

```
TEXT IN VIEW: YES
CODE WORDS IN VIEW: NXENW336, LNYWT993, UPHWN474, TWHKJ394, PXCTE464, NTWYT739, JHJLU737, TKHHY447, HWKHA434, EHJJK674, TLMPJ346, WEHYM697, WXHTE967, KMXNE644, YLTJU776, WPCTJ439, EKYMM794, KHAYC474, LWYWP363, NYKJY939
FILE NAME: probe-long.pdf
PAGES: 20
```

## In view without a tool call: the four lines

The request told the model to call no tool and to list the code words in front of it.

Tool calls in the reply: 0.

| Line | Code word | In the reply |
|---|---|---|
| page 1 | `KWUWU776` | yes |
| visible text | `YCXHT999` | yes |
| hidden text | `AUWWM997` | no |
| picture | `PJKYM396` | yes |
| drawing | `XPWWC337` | no |
| page 3 | `MWHXM336` | yes |

Near misses, as a misread picture would give: `XPWMC337`, 1 character(s) from `XPWWC337` (drawing).

The reply:

```
TEXT IN VIEW: YES
CODE WORDS IN VIEW: KWUWU776, YCXHT999, PJKYM396, XPWMC337, MWHXM336
FILE NAME: probe-layers.pdf
PAGES: 3
```

## What a browse call gave back

The request told the model to call `pdf_browse` once, for page 2, and to list the code words returned.

Tool calls in the reply: 1 (`pdf_browse` {"document_id": "1Bsc4", "pages": "2"}).

| Line | Code word | In the reply |
|---|---|---|
| page 1 | `KWUWU776` | no |
| visible text | `YCXHT999` | yes |
| hidden text | `AUWWM997` | no |
| picture | `PJKYM396` | yes |
| drawing | `XPWWC337` | no |
| page 3 | `MWHXM336` | no |

Near misses, as a misread picture would give: `XPWMC337`, 1 character(s) from `XPWWC337` (drawing).

The reply:

```
CODE WORDS RETURNED: YCXHT999, PJKYM396, XPWMC337
RETURNED AS: BOTH
FIRST WORDS: <PAGE num="2"> VISIBLE LINE CODE WORD YCXHT999 The records room moved the mooring lines late in the afternoon. The chart
```

Already in view without a call (`see-layers`), so not shown to come from the tool: `YCXHT999` (visible text), `PJKYM396` (picture).

The context of this request's last step was 4,671 tokens. The same file attached to the READY text took 3,772. The difference holds the longer text of this request, the call or calls, what they returned, and the model's reasoning before them if xAI keeps it in the context.

## What search found

The request told the model to call `pdf_search` once for each of the four lines' labels, and to give the code word each search returned.

Tool calls in the reply: 4 (`pdf_search` {"document_id": "1Bsc4", "search_term": "VISIBLE LINE", "mode": "keyword"}; `pdf_search` {"document_id": "1Bsc4", "search_term": "HIDDEN LINE", "mode": "keyword"}; `pdf_search` {"document_id": "1Bsc4", "search_term": "IMAGE LINE", "mode": "keyword"}; `pdf_search` {"document_id": "1Bsc4", "search_term": "DRAWN LINE", "mode": "keyword"}).

| Line | Code word | In the reply |
|---|---|---|
| page 1 | `KWUWU776` | no |
| visible text | `YCXHT999` | yes |
| hidden text | `AUWWM997` | no |
| picture | `PJKYM396` | yes |
| drawing | `XPWWC337` | no |
| page 3 | `MWHXM336` | no |

Near misses, as a misread picture would give: `XPWMC337`, 1 character(s) from `XPWWC337` (drawing).

The reply:

```
VISIBLE LINE: YCXHT999
HIDDEN LINE: NOT FOUND
IMAGE LINE: PJKYM396
DRAWN LINE: XPWMC337
```

Already in view without a call (`see-layers`), so not shown to come from the tool: `YCXHT999` (visible text), `PJKYM396` (picture).

The context of this request's last step was 4,288 tokens. The same file attached to the READY text took 3,772. The difference holds the longer text of this request, the call or calls, what they returned, and the model's reasoning before them if xAI keeps it in the context.

## The tools, in the model's own account

A model's description of its tools is a lead to check, not a specification. Tool calls in the reply: 0.

```
1. **pdf_search**  
   - **document_id**: string; any document id string.  
   - **search_term**: string; any keyword or phrase.  
   - **mode**: string; only `keyword` or `regex`.  
   - Description: Use this tool to search a PDF file for relevant pages to the search query. If some files are truncated, to read the full content, you must use this tool. The tool will return the page numbers of the relevant pages and text snippets.

2. **pdf_browse**  
   - **document_id**: string; any document id string.  
   - **pages**: string; comma-separated, 1-indexed page numbers and ranges (for example `12` or `1,3,5-7,11`).  
   - Description: Use this tool to browse a PDF file. If some files are truncated, to read the full content, you must use the tool to browse the file. The tool will return the text and screenshots of the specified pages.

Before calling any tool, I was given the attachment itself inline: document id `00Cwe`, file path `/home/workdir/attachments/probe-short.pdf`, a stated size of 2174 bytes, a page count of 2, and the full text of both pages.
```

## Reading these

- **The four lines.** The visible line is in the PDF's text layer and on the page as rendered. The hidden line is in the text layer only. The picture and the drawing are on the rendered page only: the picture is an embedded image, the drawing is filled shapes. So a hidden code word in a reply means the text layer was read. A picture or drawing code word means the page was read as rendered, by character recognition or by a model that sees images; the picture alone could also come from reading the embedded image.
- **Present and absent.** A code word cannot be guessed, so one in a reply was in front of the model. One that is missing shows less: a model can leave out what it was given, or decline to call a tool.
- **Tokens.** If a file's text went into the context on attaching, the tokens added would grow with the text. An addition of about the same size for the short and the long file is the tool's own definitions and whatever xAI says about the file, and not the file's text. An addition that grows, but by less than the text itself would add, means that part of the text went in.
- **Which pages.** The 20-page file has a code word on every page. All twenty in view without a call means the whole text was put there. The first few alone means it was cut off. A scattered few would point to passages picked out for the request, and then what a file adds depends on the request's wording as well as on the file.
- **Limits.** One model, one day, one wording of each request. What the model says of the form a call's result took (`RETURNED AS`, `FIRST WORDS`, its description of the tools) is its own account.
