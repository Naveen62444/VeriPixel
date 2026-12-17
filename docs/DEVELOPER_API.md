# Developer integration concept (NOT IMPLEMENTED)

Proposed Python SDK API:

```python
# Future design example only; no veripixel_sdk package exists in this starter.
from veripixel_sdk import Watermarker, Verifier

mark = Watermarker().embed_video("generated.mp4", "marked.mp4", origin="ai_generated")
result = Verifier().verify("marked.mp4")
print(result)
```

Proposed REST operations:
- `POST /v1/watermarks/images` to embed a watermark in an image
- `POST /v1/watermarks/videos` to embed a watermark in a video
- `POST /v1/verify` to inspect watermarks and signed records
- `POST /v1/analyse` to request a media authenticity assessment

These endpoints are plans only. The only working endpoints in the starter are `/health` and `/inspect`.

Future integrations should define a watermark payload format, versioning, signing trust roots, error codes, maximum upload sizes, asynchronous jobs, retention policies and compatibility test vectors. The embedding API should not require disclosure of a user's identity to the public detector.
