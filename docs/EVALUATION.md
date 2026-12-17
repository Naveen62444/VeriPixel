# Evaluation, risks and limitations

## Detection tests
Record dataset source/licence, generator/model family, preprocessing, train/validation/test split, and confidence calibration. Report confusion matrices, precision, recall, F1, ROC-AUC and false-positive rate. Evaluate against generators and video manipulation methods not seen in training, plus JPEG/H.264 compression, resizing and screenshots. Use a separate inconclusive category where warranted.

## Watermark tests
Test clean and transformed media. Measure watermark detection true-positive and false-positive rates, payload bit-error rate, recovery after trimming, cropping, resizing, recompression and screen capture. Record PSNR/SSIM and video quality metrics plus CPU/GPU runtime. Include unwatermarked negatives and forged-identifier attempts.

## Security and privacy
Never trust filename or MIME alone; isolate media decoders and enforce size, duration and resolution limits. Protect signing keys; use authentication and rate limiting for hosted APIs. Do not permanently retain uploads by default. Do not embed personal identity in publicly extractable payloads without informed consent. Maintain a clear deletion and incident-response process.

## Interpretation
A positive watermark proves at most that a supported marking process was used and its signed record validated. Missing credentials are not proof of AI generation. A classifier score is not a calibrated probability unless independently validated. Results must not be presented as courtroom-grade proof.
