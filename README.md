![ARCHon AI Story Kit](assets/banner.png)

# ARCHon AI Story Kit

Plan an original animated AI story before you spend time or money making it. Free, from [ARCHon](https://archonbrain.tech).

AI can draw a scene in seconds. It also forgets which hand has the scar, puts a person in two places, and swaps the room between shots. This kit is the planning system we use to catch that early.

**See a result:** [Born in a Bunker, our full story on Facebook](https://www.facebook.com/reel/1396796166860902). It's the story that taught us much of this, and it's older than some of these worksheets.

## The map

| Step | What happens | Who does it |
|---|---|---|
| 1. Brainstorm | Three "What if...?" ideas | **You pick one** |
| 2. Look-alikes | Check that nobody made the same story | AI |
| 3. Script | Simple words, start in the danger | AI |
| 4. Maps | One top-down map per place | AI |
| 5. Cast and props | One sheet per character and important thing | AI |
| 6. Plot holes | A second AI tries to break the story | **You approve the script** |
| 7. Voice | An AI voice reads it, another AI checks it | **You OK the cost** |
| 8. Pictures and motion | One style, then make it move | AI |
| 9. Check | Watch every scene and fix it | AI |
| 10. Post | | **You watch it and set the date** |

The kit has worksheets for steps 1 to 6, a Blender starter for step 8, and a checklist for step 10. It does not make the voice, the pictures or the posts for you.

## Start (5 minutes)

You need [Python 3.9 or newer](https://www.python.org/downloads/). Nothing else to install.

1. Click the green **Code** button above, then **Download ZIP**. Unzip it.
2. Open the unzipped folder, the one with `story.py` in it. On Windows, click the address bar, type `powershell` and press Enter. On Mac, right-click the folder and choose **New Terminal at Folder**. Then run:

```
python story.py new "My Story"
```

3. Open the new `My Story` folder and fill in `01-idea.md`. Any AI chat can help.
4. Mark each worksheet as you finish it, and check what's next:

```
python story.py done "My Story" idea
python story.py status "My Story"
```

5. When worksheets 01 to 11 are done, read your script once more. Then say yes in your own words:

```
python story.py approve "My Story" --words "Yes, start."
```

Run `status` again and it says **READY**. Save worksheet 12 for later, when the video is finished. If you edit a worksheet after approving, the kit asks you to check and approve again. That's on purpose.

If `python` isn't found, type `py` on Windows, or `python3` on Mac and Linux.

### With Claude Code

Run `python install.py`, restart Claude Code, then type `/archon-story`. It walks you through the worksheets one by one.

### Stop your own scripts from starting too early

Put this at the top of your voice or render script, in the same folder as `story.py`:

```python
from story import require
require("My Story")   # stops here until the plan is done and you approved it
```

## Make it move (optional)

A small paper-puppet rig for Blender, with a demo character called Pip. A puppet's art never changes between shots, so your character stays the same.

Install [Blender](https://www.blender.org/download/) first. Then, from the kit folder:

```
python -m pip install pillow
cd blender
python make_parts.py
blender -b -P demo.py -- 24
```

That last command saves one picture per second in `blender/preview`. Leave out `-- 24` to make every frame, then join them into a video. You need [FFmpeg](https://ffmpeg.org/download.html) for this part:

```
ffmpeg -framerate 24 -i frames/%04d.png -pix_fmt yuv420p pip.mp4
```

If `blender` isn't found, use its full path. On Windows that is usually `& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"` in PowerShell. Tested with Blender 5.3 on Windows; not yet tried on Mac or Linux. If `pip` refuses to install on Mac or Linux, run `python3 -m venv .venv` and `source .venv/bin/activate` first.

To use your own character, replace the PNGs in `blender/parts` and keep the same names. `make_parts.py` won't draw over them.

## Why original matters

YouTube and Meta both limit earnings on copied or mass-produced videos, and YouTube can remove a whole channel from its earning program. Using AI is allowed. Copying is the problem. Worksheet 2 and worksheet 12 cover this, with links to the official rules.

**Nothing here promises income or views.** It's a planning system.

## License

Code and worksheets: [MIT](LICENSE), so use them and change them, and keep the copyright notice. The ARCHon name and logo, and the Arch and Fin characters in the banner, are not part of that license. Please don't use them as your own.

Made by [ARCHon](https://archonbrain.tech). If it helps your story, a star helps other people find it.
