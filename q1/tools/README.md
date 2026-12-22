# Browser helpers (paste into the page; lost when the tab closes)

## Voices, tab seed (aistudio.google.com/generate-speech)
Saved audio: IndexedDB db "vo", store "a", key "D41,D40,D01,D42" -> data:audio/wav;base64 URL. Saved batches as of 21:00 on 22 Dec: at least 9 Deal Desk batches (36 scripts).
FIRST after a restart: open the db, list the keys, and only record what is missing.
Per batch: set textarea[aria-label="Speech block text"], click Run, wait until document.querySelector('audio').src is longer than 100000 (it fills only after the clip has played once, about 2 min).
Order: rest of the Deal Desk scripts, then style = documentary narrator, then U01-U84 from media q1/uh_text.json in groups of 4.

## Images, tab-2 (flow.google.com project 90a8a942...)
Prompts: media q1/flow_uh.json (21 batches: ids, sc, p). Insert with execCommand insertText in .ProseMirror, click button[aria-label="Start generation"].
Batch 0 was sent at about 21:05 on 22 Dec just as the laptop went offline: check whether its 16 images exist BEFORE sending again.
