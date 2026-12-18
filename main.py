"""The Funniest Three-Word Production Outage Alert: writes one line to /output/entry.txt."""
import pathlib

TEXT = "Redis Is Down (I'm the cache now)"

def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")

write_entry()