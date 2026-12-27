# Demo narration (Ava Multilingual, 1.3x)

Adds a voice-over to the five portfolio demo videos with Microsoft's `en-US-AvaMultilingualNeural` voice at `+30%` speed (1.3x). The lines and their start times are in `narrate.py` (`LINES`).

## Run (Windows, from this folder)

```powershell
pip install edge-tts          # ffmpeg must be on PATH
python narrate.py videos
```

Each `videos/<name>.mp4` gets a `videos/<name>-narrated.mp4`. The lead engine video keeps its music at 35% under the voice. A line that runs past the next scene prints a warning; shorten that line and run again.

## Where the narrated videos go

| Narrated file | Replace in repo |
|---|---|
| studyapp-demo-narrated.mp4 | StudyApp `docs/demo/studyapp-demo.mp4` |
| rag-pipeline-demo-narrated.mp4 | RAG-APP-Production-Ready `docs/demo/rag-pipeline-demo.mp4` |
| thesis-os-demo-narrated.mp4 | thesis-os_ `docs/demo/thesis-os-demo.mp4` |
| teams-ticket-agent-demo-narrated.mp4 | edgarjoshua22 `demo/teams-ticket-agent-demo.mp4` |
| ig-lead-engine-demo-narrated.mp4 | IG_Lead_WebApp `brag-output/brag-v1.1.mp4` |

The GIF previews in the READMEs have no sound, so they stay as they are. Delete this `narration/` folder once the narrated videos are pushed.
