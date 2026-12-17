# VeriPixel: complete project vision

## The problem
Today, realistic synthetic images and videos circulate without any reliable visible clue. Traditional forensic signals can disappear through editing or compression. New AI models may evade detectors trained on old models. Existing media often has no provenance information. At the same time, future AI generation apps need a practical way to mark their own output so it can be recognised later.

## Goal A: Investigate existing media
A person should be able to upload an image or video, even if it has never been marked by VeriPixel. The platform should check: supported invisible watermarks; C2PA provenance and signatures; file metadata; image forensic signals; ML synthetic-media indicators; video frame consistency; and, when possible, contextual source evidence. The final report should separate observed evidence, model estimates and unsupported claims. It must be allowed to say "inconclusive".

## Goal B: Mark future AI-generated media
An AI image/video generation app should be able to integrate a reusable SDK or API to embed an imperceptible, machine-readable identifier during generation or export. A separate detector should recover the signal, look up an optional signed registration record and report what can actually be verified. Support both images and videos, with video signals spread over multiple frames. Develop and test resilience to re-encoding, compression, resizing, cropping, filters, frame loss, frame-rate changes and screen capture, without claiming an unremovable watermark.

## Goal C: Enable other developers
Publish clear SDK documentation, sample code, versioned watermark formats, test vectors, an API specification and example integration into a media-generation workflow. Consider an open-source core with an optional hosted registry later; this business-model decision is not yet made.

## Distinguish the evidence
- **Detected signed provenance:** an intact claim from a recognised signer, not proof the depicted event happened.
- **Detected VeriPixel watermark:** positive evidence that a compatible embedding process marked the content, subject to signature/registry validation.
- **AI classifier prediction:** statistical evidence, not a definitive verdict.
- **No signal found:** unknown, not proof of natural origin.

## Intended audiences
Everyday media viewers, journalists and researchers, content creators, AI-generation app developers and digital-forensics learners.

## Non-goals for the first release
Universal identification of every AI generator, guaranteed detection after arbitrary edits, identifying the person who uploaded a leaked copy, legal-grade proof of authenticity, and automatic accusations of misinformation or fraud.

## Long-term ideas
Video segment localisation; optional audio analysis; source/context discovery; browser-based verification; a public demo and hosted developer API. All are proposed, not implemented.
