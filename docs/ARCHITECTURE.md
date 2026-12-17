# Planned architecture

## Detect
1. Upload validation and temporary processing.
2. C2PA verification and metadata inspection.
3. Image classifier trained on licensed real/synthetic examples.
4. Video frame sampling and temporal consistency analysis.
5. Evidence report with uncertainty and an inconclusive option.

## Mark
1. Invisible watermark embedder and extractor.
2. Video frame redundancy and error correction.
3. Ed25519-signed origin records, with key management.
4. Optional C2PA manifest integration.
5. Developer-facing Python SDK and REST API.

## Evaluation
Track false-positive rate, precision/recall, held-out generator performance, watermark bit error rate, detection after transcoding/cropping, PSNR/SSIM and processing cost. Do not promise universal detection or unremovable watermarks.

## Production considerations
File size/type verification beyond MIME and magic bytes, media sandboxing, rate limiting, authentication, malware scanning, signed provenance trust policies, consent, short retention and deletion workflows are required before public deployment.
