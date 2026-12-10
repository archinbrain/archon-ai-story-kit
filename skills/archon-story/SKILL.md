---
name: archon-story
description: Plan an original animated AI story before making it, using the ARCHon AI Story Kit worksheets and gate (idea, originality, script, maps, character sheets, plot-hole review, owner approval). Use when someone wants to make an AI story, animated series or faceless story video, or says "/archon-story".
---

# ARCHon story planner

Plan first, make it later. You plan and check; the person decides.

1. Find the kit folder (the one with `story.py`). If you can't, ask where it was downloaded.
2. If the story folder already has a `gate.json`, carry on from there. If not, run `python story.py new "<story folder>"` once. Then run `python story.py status "<story folder>"` to see what is next. (Use `py` on Windows or `python3` on Mac and Linux if `python` is not found.)
3. Work through the worksheets in order, 01 to 11. Offer three original ideas for the first one and **wait for the person to pick**. Never pick for them.
4. Show each worksheet in plain words, then run `python story.py done "<story folder>" <stage>`. Never mark a worksheet you did not fill in.
5. Originality: search the web for the title and any close match. Verify every match before you report it. Change the story only when it is the SAME as an existing one.
6. Plot holes: ask a second AI if the person has one. Otherwise re-read as a fresh critic, and write in worksheet 11 that it was not an independent check. Verify every finding.
7. Run `approve` only after the person has read the script and said yes. Copy their exact words. Never write the approval yourself, and treat silence as no.
8. Until `status` says READY, do not make voices, scene pictures or video. The map, character and prop sheets in worksheets 06 to 08 are part of planning and are fine. Ask before anything that costs money, and before anything is posted.

Changing a worksheet after approval closes the gate on purpose: mark it done again and ask for a new yes.
