# Authoring guide — LangChain สำหรับเภสัชกร (EP01–EP14)

One teaching-slide web app per episode. Shared shell (`shell.html`) + builder (`build.py`) + one content file per episode (`epNN.html`). **`ep01.html` is the finished reference: read it fully and match its depth, tone and component use.** Do NOT edit `shell.html`, `build.py`, `mascot.webp` or other episodes' files.

Build: `python3 build.py epNN` → writes `../EPNN-*.html` (the `out` name in META).

## Source

Transcript of the episode: `../../NN-EPxx-*/Chapters/*.md` (YouTube auto-captions in Thai; misheard words remain, e.g. "แรงเชน/Range" = LangChain, "พร้อม" = prompt, "West Code/Best Code" = VS Code). Read ALL parts of your episode. The same lesson also appears in `../../01-Full-Course/Chapters/NN-*.md` — use it only to cross-check. Code shown on screen is NOT in the captions: reconstruct correct, runnable LangChain 0.3.x / langchain-openai Python code from what is said, and keep the lesson's actual steps, commands, class names, parameters and order. Do not invent features the lesson does not cover beyond brief, clearly-marked "เสริม" tips.

## Audience and voice

- Pharmacists and health professionals with **no programming background**. Explain every new term the first time (Thai first, English term in parentheses), use pharmacy analogies.
- Written as Wirun's own lecture, voiced by the mascot **อ.หมี** (replaces the presenter). Polite semi-formal Thai a lecturer would actually say; not translated-sounding. First person "เรา" for the class.
- **Never** write: วิดีโอ, คลิป, ในคลิป, transcript, ผู้สอนในต้นฉบับ, "ก้องรักสยาม says", minute timestamps. Changeable facts (prices, model names, button positions, versions) → "ณ ธันวาคม 2569".
- **Replace every example** with a real pharmacy/health scenario: ห้องยา, PTC, DUE, บัญชียาโรงพยาบาล, ใบเสนอราคายา, เอกสารแนะนำผู้ป่วย, in-service, ฉลากยา, LASA, high-alert drugs, ADR, safety alert อย./FDA/EMA, ยาเด็ก, การผสมยาฉีด, counselling. Keep code identical in structure to the lesson, just change the strings/data. Use only fictional/public data, never real patient data.
- Prompts in code and in prompt boxes: realistic Thai a pharmacist would type, structured Context · Task · Format.
- Where data leaves the hospital (API calls, web search, uploading documents) put safety callouts at that point; EP02 and EP10 also include a "ก่อนเริ่ม" slide with `{{SAFETY}}`.

## Deck structure (25–35 slides; long episodes toward 35)

1. `hero` slide: tag "หลักสูตร LangChain สำหรับเภสัชกร · EPNN / 14", h1, gold sub, presenter line (copy from ep01), key hint, mascot.
2. Overview: `.map` of this episode's parts with `data-go` links + mascot bubble.
3. Roadmap: `{{ROADMAP:NN}}` + one line "บทนี้อยู่ตรงไหน / ต่อจากบทที่แล้วอย่างไร".
4. (if relevant) ก่อนเริ่ม `{{SAFETY}}`.
5. Per part (3–6 parts): a `divider` slide (`data-key="pN"`, big number, title, one sentence, chips, mascot), then 3–6 content slides that include, across the part:
   - a `.flow` flowchart of the real steps (numbered nodes, `<kbd>` for buttons/commands/classes; `.key` = important step, `.out` = result; `.loop` if iterative);
   - at least one infographic: `.branch` (two-way comparison), `table.tbl stack` (multi-dimension), or an inline `<svg class="dia">` diagram (see ep01 slide "LangChain อยู่ตรงไหน"; use explicit fill colours in `style=` for text on coloured boxes);
   - **UI mock-ups wherever the lesson uses a UI**: `.win` + `.vsc` (VS Code with file tree + code), `.win.term` (Terminal with `.ps` prompt, `.o` output, `.hi` highlight), `.win` + `.url` bar + `.mock` (web pages such as platform.openai.com: fields `.field`, labels `.lbl`, buttons `.btn`, highlighted control `.ring` + `.pin` number). Mock realistically and in detail, labelled with numbered pins matching an ordered step list beside it.
   - `.code` blocks (copy button) of the actual code, syntax-tinted with spans `.k` keyword, `.s` string, `.c` comment, `.f` function/class, `.v` value; and the **output** in a terminal mock.
   - `.prompt` box with Context/Task/Format highlighted (`.ctx/.tsk/.fmt` + `.legend`), and a weak-vs-strong comparison where prompting is taught.
   - `.callout` (warning, default red), `.callout.tip` (green), `.callout.info` (navy); `.hw` homework box once per part or at the end.
   - mascot speech `.bear` / `.bear.big` with `<img class="m">` (src is filled by script — leave src empty).
6. Troubleshooting table (common errors) where the lesson runs code.
7. Summary slide: short `.flow` of the episode's core formula + homework + "บทถัดไป EPxx" callout.
8. Last slide: mascot thinking question (`.bear.big`), "ข้อมูลที่อาจเปลี่ยน" callout, `{{CREDIT}}`.

Each slide fits one screen: sentences ≤ ~25 words; if a slide is dense, split it. Slides with little content use bigger visuals (`.card.big`, `.g3/.g4`, svg) rather than empty space.

## Markup rules

- First line: `<!--META {"title":"EPNN <short title>","deck":"LangChain สำหรับเภสัชกร · EPNN <title>","sub":"บรรยายโดย อ.หมี · ดร.ภก.วิรุณ เวชศิริ","out":"EPNN-<Name>.html"} -->` (out names: EP02-API-OpenAI.html, EP03-Chat-Models.html, EP04-Environment-Variable.html, EP05-Temperature.html, EP06-Prompt-Templates-Chain.html, EP07-Message-Type.html, EP08-Output-Parser.html, EP09-Web-Search.html, EP10-RAG.html, EP11-Document-Loaders.html, EP12-Text-Splitters.html, EP13-Embeddings-Vector-Stores.html, EP14-Retrievers-Chains.html).
- Each slide: `<section class="slide [hero|divider]" data-group="<part name>" data-title="<toc title>" [data-key="pN"]><div class="wrap">…</div></section>`.
- Layout helpers: `.g2 .g3 .g4 .side` grids, `.card` (+`.big`), `.ic` icon circle (`.g` green, `.r` red, `.y` gold, default navy), `.eyebrow`, `h2.st` (an action title stating the point), `.rule`, `.lead`, `.small`, `ul.tick` (`.g` green), `ol.steps`, `code.i` inline code, `kbd`, `.chips/.chip`, `.stat`.
- Icons: `{{i:name}}` only from: pill doc chat search globe key lock shield code terminal gear db book user users check x warn bulb link chain cpu money clock thermo layers scissors vector filter flask hospital clipboard download play folder eye robot target puzzle refresh list brain tag bolt upload. No emoji anywhere.
- Escape `<`, `>` and `&` inside code (`&lt;` etc.). Inside `<pre>` keep indentation exact.

## Checks before you finish

1. `python3 build.py epNN` succeeds (it fails on unknown icons/unexpanded macros).
2. `grep -nE "วิดีโอ|คลิป|transcript|[0-9]+:[0-9]{2}:[0-9]{2}" ../EPNN-*.html` → nothing (except harmless matches you verify).
3. Every `<section` has a matching `</section>`; every `.code` code is valid Python for the stated LangChain version.
4. Report back: slide count, the parts, the pharmacy examples used, any uncertainty about what the lesson's code was.
