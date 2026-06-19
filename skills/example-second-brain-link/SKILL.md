---
name: second-brain-link
description: >
  Ingest any link (video, social post, article), abstract its core ideas, and
  cross-reference them against a local notes folder to surface connections and
  action items. Use when the user pastes one or more URLs and asks to connect them
  to their notes, or says "second-brain this link". Token-safe: transcripts and
  page text go to temp files, never into the chat.
---

# second-brain-link (generic example)

This is a sanitized example skill. It shows the shape, not a production tool.

## Anti-patterns (read first)

1. **Never print transcripts or full article text into the chat.** Save to a temp
   file, read back only the salient lines.
2. **Do not just summarize.** The output is real cross-references to the user's notes
   with explicit file names, not a recap.
3. **Do not ignore current priorities.** Read the user's active index and project
   HUBs, not only old logs.
4. **CLI first.** Prefer command-line tools over heavier integrations.

## Steps

1. **Classify and ingest each URL into a temp file.**
   ```
   WORKDIR=$(mktemp -d)
   ```
   - Video: pull captions if available, else transcribe the audio locally.
   - Article: fetch the page, extract the body to a markdown file in `$WORKDIR`.
   - Social post: fetch the post text and top context.

2. **Extract two or three core theses per source**, reading only the temp files
   (use a line limit or a grep, never paste the whole thing).

3. **Cross-reference the notes folder**, in order: project HUBs, indexes, structured
   memory, then full-text search as a fallback. Collect the matching file names.

4. **Output (conclusions only):**
   - TL;DR, two or three lines across all sources.
   - Theses and connections, with explicit note file names.
   - Action items: which notes or HUBs to update.

5. **Optional write-back:** append a dated note with frontmatter and links, then
   remove the temp dir.

## Notes

The interesting part is step 3. A summary is cheap; connecting new input to what the
user already knows is the actual leverage.
