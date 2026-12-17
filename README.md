# VeriPixel

**Beyond Pixels. Discover the Truth.**

VeriPixel is my long-term open-source software and AI research project for understanding where images and videos come from, assessing signs of AI generation or manipulation, and helping creators and developers make new synthetic media verifiable.

## Why I want to build this

As AI image and video generation improves, it is increasingly difficult to judge authenticity by appearance alone. I want VeriPixel to address both sides of the problem: investigate media that already exists without a watermark, and provide invisible watermarking technology that AI-generation apps can adopt for future content. My goal is a practical tool that explains its evidence rather than simply declaring everything "real" or "fake".

## Two products, one platform

### VeriPixel Detect (planned)
- Upload and inspect existing JPEG/PNG images and MP4 videos, including media without any watermark.
- Analyse images using trained AI-generation classifiers, with evaluations on unseen generators.
- Analyse video frames and temporal consistency; explore facial manipulation, lip-sync and audio-video mismatch detection.
- Inspect file metadata, camera clues, compression characteristics and forensic anomalies.
- Verify available C2PA Content Credentials and recognised, supported watermarks.
- Where possible, help users investigate claimed source, date and context.
- Return an evidence report with limitations, uncertainty and **inconclusive** outcomes.
- Differentiate synthetic, AI-edited, conventionally edited and unverified media when evidence supports it.

### VeriPixel Mark (planned)
- Create visually imperceptible watermarks for AI-generated images and videos.
- Encode an identifier that can be recovered by a matching VeriPixel detector.
- Repeat or distribute video watermark signals across frames for resilience to trimming.
- Explore DCT/DWT image watermarking, then train neural encoder/decoder approaches.
- Test compression, resizing, cropping, filters, frame removal, frame-rate changes and screen recording.
- Add error correction, signed origin records, timestamps and an optional provenance registry.
- Support C2PA-compatible provenance where feasible.
- Publish a reusable Python SDK and REST API for other AI-generation applications; consider JavaScript later.
- Provide example integrations for image and video creation/export pipelines.

## Current implementation (v0.1 starter)

**Working:** Educational invisible LSB image watermark encode/decode and lossless FFV1 video watermark encode/decode (requires FFmpeg); FastAPI `/health` and `/inspect` endpoints; JPEG/PNG/MP4 signature checks, 20 MiB limit, SHA-256 file hash, and starter tests.

**Not yet implemented:** AI/deepfake detection, robust production-grade watermarking, C2PA validation, cryptographic provenance registry, SDK, frontend, and deployment. This is not yet an authenticity checker. `/inspect` intentionally returns `inconclusive`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
pytest
```

Open `http://127.0.0.1:8000/docs` and try the `/inspect` endpoint.

## Planned technology
Python, FastAPI, PyTorch, OpenCV, FFmpeg, EfficientNet/ViT, DCT/DWT, `cryptography` (Ed25519), PostgreSQL, Redis/Celery, React/TypeScript, Docker and GitHub Actions. These are proposed choices, not all installed or integrated.

## How we will evaluate it
Detection: false positives, precision, recall, F1, ROC-AUC, calibration, performance on generators excluded from training and on compressed/social-media copies. Watermarking: recovery rate, bit-error rate, false detections, PSNR/SSIM, video quality and performance under transformations. Dataset permissions and licences will be checked before use.

## Key principles
- No universal detector can reliably classify every image or video.
- No watermark is guaranteed to survive every edit or deliberate removal.
- A valid watermark or signed record supports a claim about origin, not the truth of the scene depicted.
- Missing watermarks or metadata do not prove a file is authentic.
- The system must not label people or creators as fraudulent based only on an algorithmic score.
- Privacy, consent, upload deletion and security matter from the beginning.

## Documentation
- [Complete project vision and requirements](docs/PROJECT_VISION.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Development roadmap](docs/ROADMAP.md)
- [Evaluation and limitations](docs/EVALUATION.md)
- [Developer integration concept](docs/DEVELOPER_API.md)

## Licence
MIT for the starter source code. Third-party datasets, models and codecs have separate terms.

## Try the working watermark prototype

This is a **fragile teaching demonstration**, not a production-ready watermark. It changes least-significant RGB pixel bits. JPEG, H.264, cropping or editing can destroy the signal. The keyed HMAC detects incorrect keys or damage but **does not establish trusted provenance**.

Create a test image (Python + Pillow):

```bash
python -c "from PIL import Image; Image.new('RGB',(200,200),(80,120,170)).save('sample.png')"
python -m veripixel.cli mark-image sample.png --output marked.png --id DEMO-001 --secret demo123
python -m veripixel.cli check-image marked.png --secret demo123
```

Video demo (FFmpeg required, lossless MKV, **audio is dropped**):

```bash
ffmpeg -f lavfi -i testsrc=size=320x240:rate=2 -t 2 -pix_fmt yuv420p -y demo.mp4
python -m veripixel.cli mark-video demo.mp4 --output marked.mkv --id DEMO-VIDEO --secret demo123
python -m veripixel.cli check-video marked.mkv --secret demo123
```

The video demo extracts PNG frames, embeds the identifier in each, then encodes with lossless FFV1. It can be slow and use substantial disk space. Never use this demo to make authenticity claims.

For detailed explanations, see [CODE_WALKTHROUGH.md](docs/CODE_WALKTHROUGH.md).
