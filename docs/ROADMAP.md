# Development roadmap (proposed)

## Phase 0: Foundations (implemented starter)
- [x] Repository structure, README, MIT licence, basic API, tests
- [x] SHA-256 hash and basic file signature checks
- [ ] CI, linting, security scanning, dependency pinning

## Phase 1: Image authenticity research
- [ ] Curate appropriately licensed real and synthetic datasets
- [ ] Train an EfficientNet baseline; compare with ViT
- [ ] Hold out entire generator families during evaluation
- [ ] Add metadata and forensic checks
- [ ] Produce transparent, inconclusive-aware reports

## Phase 2: Video authenticity research
- [ ] FFmpeg frame extraction and frame sampling
- [ ] Face manipulation and temporal consistency models
- [ ] Evaluate compressed and unseen video generators
- [ ] Investigate audio-video synchronisation

## Phase 3: Image watermark prototype
- [x] Fragile LSB watermark teaching prototype (PNG and lossless video)
- [ ] DCT/DWT encoder and extractor with test vectors
- [ ] Identifier encoding, keying and error correction
- [ ] Benchmark robustness and visual quality
- [ ] Explore neural watermarking after baseline

## Phase 4: Video watermark prototype
- [ ] Frame-wise/distributed embedding and extraction
- [ ] Test trimming, compression, resizing, cropping and screen recording
- [ ] Measure bit errors, false positives, quality and speed

## Phase 5: Provenance and developer tools
- [ ] Ed25519 signatures and secure key handling
- [ ] Optional registration service and C2PA integration
- [ ] Python SDK, versioned REST endpoints and example apps
- [ ] Documentation, compatibility tests and semantic versioning

## Phase 6: User platform and release
- [ ] React upload UI and evidence report
- [ ] Authentication/rate limiting where needed
- [ ] Private temporary storage, deletion and consent controls
- [ ] Containerised deployment, monitoring and threat modelling

## Suggested first milestone
Demonstrate an image watermark encode/decode round trip on a local sample, alongside a baseline classifier evaluated on an unseen generator. Neither result alone should be called proof of authenticity.
