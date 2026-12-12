"""Recompute the four historical five-pass scores from the unedited game exports."""
import hashlib
import json
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parent / "abba"
summary = json.loads((root / "summary.json").read_text())
arms = summary["arms"]
assert [r["label"] for r in arms] == ["wbufa1", "wbufb1", "wbufb2", "wbufa2"]
assert len({r["settings_sha256"] for r in arms}) == 1
for row in (root / "SHA256SUMS").read_text().splitlines():
    digest, name = row.split("  ")
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest

scores = []
counts = 0
for arm in arms:
    name = arm["label"]
    report, = (root / name).glob("Benchmark-*.txt")
    passes = report.read_text().splitlines()[1:6]
    values = []
    for i, line in enumerate(passes):
        assert line.startswith(f"Pass {i},")
        values.append(float(line.split(",")[-1]))
        times = report.with_name(report.name.replace("Benchmark-", f"FrameTimes-Pass{i}-"))
        frames = times.read_text().splitlines()[1:]
        assert len(frames) == arm["frame_counts"][i]
        assert all(int(s.split()[0]) == j and float(s.split()[1]) > 0 for j, s in enumerate(frames))
        counts += len(frames)
    assert arm["fps"] == values
    assert arm["game_exit"] == arm["wrapper_exit"] == arm["new_gpu_faults"] == arm["clamp_s"] == 0
    assert arm["scanout_hits"] >= 47 and arm["scanout_samples"] - arm["scanout_hits"] <= 2
    scores.append(mean(values))
    print(name, f"{scores[-1]:.6f}")

a = mean([scores[0], scores[3]])
b = mean(scores[1:3])
print(counts, "frames")
print(f"{a:.6f} to {b:.6f} FPS ({(b/a-1)*100:+.3f}%)")
