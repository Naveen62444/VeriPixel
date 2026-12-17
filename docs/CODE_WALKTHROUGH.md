# Code walkthrough: how VeriPixel v0.2 works

## 1. `veripixel/watermark.py`
- `MAGIC = b"VPX1"`: four bytes that identify our demo format. This is a marker, not a security feature.
- `_packet(message, secret)`: converts the identifier to UTF-8 bytes; rejects empty or oversized messages; prefixes its length using `struct.pack('>H', ...)` (two bytes, big-endian).
- `hmac.new(..., hashlib.sha256)`: computes a keyed checksum. We store its first 16 bytes to recognise incorrect secrets or damaged payloads. This is not a digital signature or provenance certificate.
- `_bits(data)`: iterates over each byte from most-significant to least-significant bit.
- `embed_image(...)`: opens an image with Pillow, converts to RGB, checks capacity, and replaces each selected colour channel's lowest bit with a payload bit. It saves lossless PNG so the bits remain intact.
- `extract_image(...)`: reads the lowest bit from successive colour channels, reconstructs the magic and length, recovers the payload and validates the HMAC. Returns `None` when the watermark is absent, corrupted or the secret is wrong.

## 2. `veripixel/video.py`
- `_tools()` ensures `ffmpeg` and `ffprobe` are installed.
- `embed_video(...)` uses `ffprobe` to get the frame rate and `ffmpeg` to extract PNG frames into a temporary folder. It calls `embed_image` for every frame, then re-encodes them with lossless FFV1 into MKV. Audio is intentionally not preserved in this prototype.
- `extract_video(...)` extracts the first frame and calls `extract_image`. It does not yet combine evidence across frames.
- **Limit:** FFV1 is lossless but large; this is not a watermark that reliably survives normal social-media video transcoding.

## 3. `veripixel/cli.py`
- `argparse.ArgumentParser` defines commands and required options.
- `mark-image` and `mark-video` embed an identifier; `check-image` and `check-video` recover it.
- `--secret` is a demonstration key, not secure production key management. CLI arguments can appear in process lists and shell history.
- `json.dumps` prints a machine-readable result.

## 4. `app/main.py`
- `FastAPI` creates the development web service.
- `/health` returns an operational status.
- `/inspect` accepts a file upload, checks declared MIME type and a few signature bytes, enforces a 20 MiB maximum, computes SHA-256 and deliberately returns `inconclusive`.
- It does **not** inspect the new watermark, verify media authenticity, or run a deepfake classifier.

## 5. Tests
- `tests/test_watermark.py` generates a synthetic sample image and checks successful recovery, wrong-secret rejection and no watermark on an untouched image.
- `tests/test_api.py` checks the API's health, inspection response and unsupported-format rejection.
- Run `pytest -q` from the repository root after installing requirements.

## What to build next
1. Add a FastAPI endpoint that invokes the image watermark detector safely.
2. Replace fragile LSB with DCT/DWT watermarking and measure robustness.
3. Add Ed25519-signed origin records, proper key management and optional C2PA provenance.
4. Train and independently validate an image classifier on held-out generators.
5. Build video watermark recovery across multiple frames, preserve audio and benchmark H.264 transformations.

## Why this is not yet AI detection
A watermark only works on media intentionally marked by a compatible encoder. Unmarked AI-generated media remains unknown. A separate, evaluated ML detection system is required for that part of the vision, and even then results can be inconclusive.
