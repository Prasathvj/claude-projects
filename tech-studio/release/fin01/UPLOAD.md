# fin01 Short (English): upload package for TechDecoded with Max
**Status:** rendered 10 Dec 2026, **waiting for owner review**. Not uploaded.
After approval: upload, then pick the cover frame in the YouTube app (use the "APPROVED?" frame, `release/fin01/fin01_cover.jpg`) and pin the comment below.

- **Video:** `release/fin01/fin01_short.mp4` (35.2 s, 1080x1920, 30 fps)
- **Cover:** `release/fin01/fin01_cover.jpg` ("APPROVED?" in yellow over the APPROVED terminal; no orange text, no Max)
- **Build:** `python3 tools/audio.py episode episodes/fin01/short.json` → `python3 tools/align.py fin01-short` → `python3 tools/check_vo.py fin01-short` (PASS) → `THEME=charcoal GRID=plain python3 tools/hf_fin01_short.py fin01`
- **Voice:** Gemini "Orus", gemini-3.1-flash-tts-preview, line by line, tempo 1.0. No Max. Spoken like + subscribe line + like/subscribe outro (FINANCE SHORTS rule, 10 Dec).
- **Look:** clean studio dark (option B). Bank screens and nodes are generic illustrations; Visa and Mastercard appear as plain text only.

SEO (vidIQ keyword research, 10 Dec): "how credit cards work" ~85k/month, rising +55% (US 21%, IN 14%), competition 46; "how card payments work" ~6.6k/month, low competition 24; "emv chip" ~7.9k; "credit card processing" ~11k. Niche terms ("card authorization", "acquiring bank", "card networks", "clearing and settlement") are each <750/month and go in the tags.

## Title
What happens in the 2 seconds after you tap your card

**Alt title (for an A/B test later):** How card payments work: "Approved" isn't paid yet

## Description
```
You tap your card and a whole chain talks about you: the terminal, the shop's bank, the card network (like Visa or Mastercard) and your bank, all in about two seconds. Your card's chip adds a one-time code, so a copied tap is useless. The twist: "Approved" is a promise. The money usually settles later, often the next business day.

Illustrations, not real bank screens. Not financial advice.

Narration is AI-generated (Google Gemini text-to-speech); the script is researched and fact-checked. Card, terminal and bank visuals are illustrations.

Sources:
- EMV payment flow (terminal, acquirer, card network, issuer; one-time chip cryptogram; settlement after authorisation), e.g. US patent 10217109: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10217109

#shorts #howcreditcardswork #payments #fintech #howthingswork
```

## Tags
how card payments work, how credit cards work, what happens when you tap your card, contactless payment, card authorization, card networks, acquiring bank, emv chip, credit card processing, clearing and settlement, visa, mastercard, how things work, shorts

## Pinned comment
Did you know "Approved" doesn't mean the money has moved yet? Which do you use more, card or phone? 👇

## Settings
Not made for kids · Altered content: No · Category: Science & Technology (28) · Language: English · Visibility: owner's choice after review
