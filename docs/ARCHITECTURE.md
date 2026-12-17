# Proposed system architecture

## Existing prototype
FastAPI app (`app/main.py`) supports `/health` and `/inspect` with basic file signature validation and SHA-256 hashing. It does not classify media or verify watermarks.

## Future components
1. **Upload gateway:** type, size, duration and resolution validation; isolated processing and temporary storage.
2. **Provenance service:** C2PA manifest and signature validation; recognised watermark detection.
3. **Detect service:** image classifier, video frame/temporal models and forensic feature extraction.
4. **Mark service:** DCT/DWT and later neural watermark encoders/decoders, frame redundancy and error correction.
5. **Registry:** optional signed media identifier records using Ed25519, with protected private keys.
6. **Developer API/SDK:** versioned REST operations and Python client, with examples.
7. **Web application:** upload interface, understandable evidence report and privacy controls.

## Suggested stack
Python, FastAPI, PyTorch, OpenCV, FFmpeg, PostgreSQL, Redis/Celery, object storage, React/TypeScript, Docker and GitHub Actions. These are proposals, not installed features.

## Trust model
Watermark recovery, cryptographic signature validation, C2PA provenance and ML classification are distinct evidence streams. Do not combine their raw scores as though they were equivalent probabilities. Missing metadata or watermark never establishes authenticity.
