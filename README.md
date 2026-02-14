
# ESCE Stage 10 – Production Completion Build

This version introduces:

- Deterministic plugin ordering
- Config-driven pipeline
- Chunked file streaming support
- Hash and HMAC plugins (stdlib only)
- Byte-safe C XOR primitive
- Extended CLI (text + file mode)
- Expanded tests
- CI workflow

NOTE:
XOR is for demonstration only.
Hash/HMAC use hashlib (SHA256).
This is NOT a full cryptographic security framework.

Install:
    pip install .

CLI examples:
    python -m esce.cli encode-text "hello"
    python -m esce.cli hash-text "hello"
    python -m esce.cli encode-file input.bin output.bin
