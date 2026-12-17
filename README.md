# VeriPixel

**Research-stage media authenticity and invisible watermarking toolkit.**

VeriPixel is a planned platform with two tracks:
- **Detect:** evaluate images and videos for signs of synthetic generation or manipulation using provenance checks, forensic analysis and carefully validated ML models.
- **Mark:** develop invisible image/video watermark embedding and verification tools that other developers can integrate.

> **Status: Early prototype.** The included API provides basic file inspection and SHA-256 hashing. It does **not** detect AI-generated content or embed watermarks yet. Never interpret its output as proof that media is real or fake.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs and try `/inspect` with an image or video. Upload limit: 20 MiB. This is a local development starter, not a production deployment.

## Roadmap
- [x] FastAPI upload inspection endpoint
- [x] File hashing and basic format validation
- [ ] C2PA provenance validation
- [ ] Baseline image classifier with held-out generator evaluation
- [ ] Video frame sampling and temporal analysis
- [ ] DCT/DWT image watermark prototype
- [ ] Robust video watermark embedding and recovery
- [ ] Cryptographic signing and provenance registry
- [ ] Python SDK and developer API
- [ ] React frontend, privacy controls and deployment

## Responsible interpretation
No detector can conclusively identify all AI-generated media. Missing watermarks or metadata do not prove a file is authentic. Future results should include inconclusive outcomes and calibrated uncertainty. Avoid storing personal media unnecessarily.

## Repository layout
- `app/`: prototype API
- `tests/`: basic tests
- `docs/ARCHITECTURE.md`: planned components

## License
MIT. Dataset and pretrained-model licenses must be checked separately.
