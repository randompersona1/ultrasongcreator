from whisperx.schema import SingleSegment
from pathlib import Path

from whisperx import alignment

lyrics = Path("song/lyrics.txt").read_text().split()

out = []
for i in lyrics:
    out.append(SingleSegment(text=i, start=0.0, end=0.0))
result = alignment.align(out, align_model_metadata=, model="small", device="cpu", audio="song/vocals.mp3")
