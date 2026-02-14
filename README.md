# ESCE – Stage 10 Production Release

**Extensible Stream Cipher Engine (ESCE)**  
A modular, deterministic, plugin-driven transformation pipeline with streaming support and C-backed primitives.

---

## Overview

ESCE is a structured encoding and transformation framework designed around:

- Deterministic plugin ordering  
- Config-driven pipeline composition  
- Stream-safe file processing  
- Pure stdlib cryptographic primitives  
- Minimal external dependencies  
- Clean CLI interface  
- CI-backed validation  

This Stage 10 build represents the first production-ready architecture milestone.

> ⚠️ This project is an architectural framework and demonstration platform.  
> It is **not** a hardened cryptographic system.

---

## Architecture

```
core/
    esce_core.c        # Low-level C primitive (XOR)

python/esce/
    encoder.py         # Pipeline execution engine
    pipeline.py        # Ordered plugin orchestration
    plugin_loader.py   # Dynamic plugin discovery
    config.py          # Config parsing
    cli.py             # Command-line interface

python/esce/plugins/
    base.py            # Plugin interface contract
    xor_plugin.py      # C-backed XOR transform
    hash_plugin.py     # SHA256 hashing
    hmac_plugin.py     # HMAC-SHA256 support

tests/
    Unit tests for pipeline and hashing

.github/workflows/
    CI validation
```

---

## Core Design Principles

### 1. Deterministic Execution
Plugins execute in explicit, ordered sequence — no implicit behavior.

### 2. Config-Driven Pipelines
Processing chains are built from configuration, not hardcoded logic.

### 3. Stream Safety
File operations use chunked processing to prevent memory exhaustion.

### 4. Extensibility
Plugins follow a simple interface and can be added without modifying the core engine.

---

## Installation

### From Source

```bash
pip install .
```

Or for development:

```bash
pip install -e .
```

---

## CLI Usage

### Encode Text

```bash
python -m esce.cli encode-text "hello"
```

### Hash Text

```bash
python -m esce.cli hash-text "hello"
```

### Encode File

```bash
python -m esce.cli encode-file input.bin output.bin
```

---

## Plugin System

All plugins inherit from the base plugin interface:

```
python/esce/plugins/base.py
```

Each plugin must:

- Define a name
- Implement a `process()` method
- Accept byte input
- Return byte output

### Built-In Plugins

| Plugin       | Description |
|--------------|-------------|
| XOR          | C-backed XOR transformation (demo only) |
| Hash         | SHA256 via hashlib |
| HMAC         | HMAC-SHA256 via hashlib |

---

## C Core Component

The XOR primitive is implemented in:

```
core/esce_core.c
```

It provides:

- Byte-safe operation
- Minimal surface area
- Demonstration of Python ↔ C boundary integration

> XOR is included strictly as a structural example, not secure encryption.

---

## Testing

Run tests with:

```bash
pytest
```

Covered areas:

- Deterministic pipeline ordering
- Hash correctness
- Streaming integrity
- Plugin loading

---

## CI

GitHub Actions workflow validates:

- Installation
- Unit tests
- Cross-version compatibility

Located at:

```
.github/workflows/ci.yml
```

---

## Security Notice

This project:

- Does not implement authenticated encryption
- Does not provide key derivation
- Does not protect against side-channel attacks
- Is not audited

It is suitable for:

- Pipeline architecture experimentation
- Plugin system research
- Educational transformation frameworks
- Structural cryptography prototyping

---

## Extending ESCE

To create a new plugin:

1. Create a file in `python/esce/plugins/`
2. Subclass the base plugin
3. Implement `process(self, data: bytes) -> bytes`
4. Register or load via configuration

Example skeleton:

```python
from .base import BasePlugin

class MyPlugin(BasePlugin):
    name = "my_plugin"

    def process(self, data: bytes) -> bytes:
        return data
```

---

## Roadmap Ideas

- Authenticated encryption modes
- Key derivation integration
- Streaming HMAC verification
- Structured pipeline schemas
- Binary plugin ABI support
- Performance benchmarking suite

---

## License

(Add license details here.)

---

## Status

Stage 10 – Production Completion Build  
Stable architecture. Extensible. Deterministic. CI-backed.
