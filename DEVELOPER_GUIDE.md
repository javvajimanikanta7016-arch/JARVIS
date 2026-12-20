# Developer guide

## Environment

Follow the backend setup in README.md. Python 3.11 is the version currently
used by CI. Install development dependencies with:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest
```

The default suite uses temporary data and mocks Ollama, voice, and browser
operations; it should not require hardware or a running model. The legacy
scripts in `tests/` are manual diagnostics guarded against execution during
collection. Some are old and may require hardware, network access, or modify
local state. Do not run them against important data without checking first.

The Ollama smoke test is opt-in and requires a running local Ollama service
with `qwen3:4b` installed:

```sh
python -m pytest -o addopts='' -m integration tests/test_qwen.py
```

## Design and safety

- `Jarvis.process_turn` is shared by voice and HTTP and owns turn history;
  conversation skills should return or speak their output, not save it again.
- Runtime data is ignored by Git. Use temporary directories in tests, and
  never add real profiles, conversations, notes, or model files to commits.
- `LocalStore` serializes individual file operations across processes and uses
  atomic replacement. This is **not** multi-user or multi-instance support:
  the profile and conversation state are held in memory. Run one JARVIS process
  per data directory, and do not run CLI and API simultaneously on that data.
- The API has no authentication. Keep it on loopback; do not expose it through
  a reverse proxy, Tailscale, or a public server until authentication, encrypted
  transport, and action permissions are implemented.
- Do not log user text, full prompts, model responses, or stored profiles.
- Keep hardware and external-service tests opt-in, with deterministic offline
  unit and integration tests in the default suite.
