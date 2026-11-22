# ps4_mapreduce — quick run notes

This small repo contains MRJob exercises used in a class assignment. These notes explain how to set up a reproducible environment and run the example scripts.

Setup (macOS / zsh) — recommended:

```bash
# create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# install pinned dependencies
pip install -r requirements.txt
```

Verify mrjob is available for the active interpreter:

```bash
python3 -c "import mrjob; print(mrjob.__version__, mrjob.__file__)"
```

Run an example (local mode):

```bash
# run the MRJob script against a sample input file
python problem_1.py data/users20.txt
```

Notes and tips
- If you get `ImportError: No module named mrjob`, you likely installed mrjob for a different Python. Use `python3 -m pip install -r requirements.txt` while the venv is active.
- `requirements.txt` pins `mrjob==0.7.4` (the version observed on the host system) and `PyYAML`.
- There are multiple MRJob scripts: `problem_1.py`, `problem_2.py`, `problem_3.py`, `problem_4.py`, and `word_count.py`.
- `problem_2.py` uses MRJob multi-step pattern (see `mrjob.step.MRStep`) and may need additional fixes; this README focuses on environment and running single-step jobs.

If you want, I can also:
- add a `Makefile` or a `run.sh` helper to activate the venv and run a job,
- scan and fix other small bugs found in some MRJob scripts.
