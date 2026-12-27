"""Add Ava Multilingual narration (1.3x) to the portfolio demo videos.

Run where Microsoft's Edge voice service is reachable (e.g. your PC):
    pip install edge-tts      # and ffmpeg on PATH
    python narrate.py <folder with the demo .mp4 files>
Writes <name>-narrated.mp4 next to each video.
"""
import asyncio, subprocess, sys, pathlib, json
import edge_tts

VOICE, RATE = "en-US-AvaMultilingualNeural", "+30%"
LINES = {
    "studyapp-demo": [(0.3, "Two hundred pages of handouts, and the exam is on Friday."),
        (3.4, "Upload your PDFs, even scanned ones. Every page is read, chunked and embedded."),
        (7.0, "Then it builds a learning path, paced to your exam date."),
        (10.6, "Ask the tutor anything. It answers from your own handouts, and shows the page."),
        (14.4, "Quiz yourself, earn XP, and keep your streak."),
        (17.6, "StudyApp. React Native, FastAPI, Gemini and Supabase.")],
    "rag-pipeline-demo": [(0.3, "One PDF in. Searchable knowledge out."),
        (3.4, "An Inngest event runs two durable steps: chunk the PDF, then embed and store it in Qdrant."),
        (9.8, "If a step fails, it retries. Finished steps never run twice."),
        (13.8, "Ask a question, and the closest chunks come back with their sources."),
        (18.2, "A production RAG pipeline in Python, FastAPI, Inngest and Qdrant.")],
    "thesis-os-demo": [(0.3, "Writing a thesis? Bring a whole panel."),
        (3.4, "Thesis init reads real papers and suggests topics you can actually do."),
        (7.6, "Council runs ten specialist reviewers at once, and tracks every finding."),
        (12.4, "Then a mock panel asks the hard questions before your defense does."),
        (16.6, "Thesis OS. A Claude Code plugin with seventeen agents.")],
    "teams-ticket-agent-demo": [(0.3, "Two hundred tickets a shift. Which one first?"),
        (3.4, "Paste a ticket, and the agent walks you through the fix, based on past tickets like it."),
        (9.6, "Tickets for the same job order get put in order, and ones that no longer apply are marked expired."),
        (15.4, "Built in Copilot Studio, for Teams and Copilot.")],
    "ig-lead-engine-demo": [(0.3, "Follows, likes, comments, DMs. Who do you message first?"),
        (3.3, "IG Lead Engine turns Instagram activity into today's to-do list."),
        (6.3, "Open a lead and see the chat, the stage, and the next step."),
        (11.2, "One tap copies the welcome DM. The coach still presses send."),
        (15.2, "And it counts people, not messages.")],
}

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))

def has_audio(p):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(p)])
    return bool(json.loads(out).get("streams"))

async def main(folder):
    folder = pathlib.Path(folder)
    for name, lines in LINES.items():
        video = folder / f"{name}.mp4"
        if not video.exists(): print("skip", name); continue
        clips = []
        for i, (start, text) in enumerate(lines):
            clip = folder / f".{name}-{i}.mp3"
            await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(clip))
            nxt = lines[i + 1][0] if i + 1 < len(lines) else dur(video)
            if start + dur(clip) > nxt + 0.2: print(f"warning: {name} line {i} runs {start + dur(clip) - nxt:.1f}s long")
            clips.append((start, clip))
        args = ["ffmpeg", "-v", "error", "-y", "-i", str(video)] + sum([["-i", str(c)] for _, c in clips], [])
        parts = [f"[{i+1}:a]adelay={int(s*1000)}|{int(s*1000)},volume=1.0[n{i}]" for i, (s, _) in enumerate(clips)]
        mix = "".join(f"[n{i}]" for i in range(len(clips)))
        if has_audio(video):  # keep the music, quieter under the voice
            parts.append("[0:a]volume=0.35[m]"); mix = "[m]" + mix; n = len(clips) + 1
        else:
            n = len(clips)
        parts.append(f"{mix}amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.95[a]")
        subprocess.run(args + ["-filter_complex", ";".join(parts), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                               "-c:a", "aac", "-b:a", "160k", "-shortest", str(folder / f"{name}-narrated.mp4")], check=True)
        for _, c in clips: c.unlink()
        print("done", name)

asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "."))
