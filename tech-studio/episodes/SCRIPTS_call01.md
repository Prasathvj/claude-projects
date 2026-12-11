# Scripts: call01 (English) + call01ta (Tamil): what happens in the seconds before a call rings

**Status (11 Dec):** v4 APPROVED by the owner as ONE video (11 Dec) (owner: v3 too basic; explain the real tech: IMSI lookup, location update + paging, SIM secret key, 20 ms voice frames, fibre, handover). Tamil v2 rewritten natively (owner rule, see CLAUDE.md NATIVE TAMIL SCRIPTS). Nothing recorded yet.
Proven topic T1 in ANALYSIS_2026-12.md: "How Mobile network works" (KnOw WiTH AniMatioN, Hindi, 3.5k subs) got 1.1M views (149x the channel's usual) in Nov 2026. Topic only; our own script, visuals and twist (the "not reachable" announcement).
Format: same as fuel01 (clean studio dark, cut-away / map animation, action in frame 1, no Max, Gemini "Orus", line by line, story style). Ends with the like + subscribe line and the LIKE + SUBSCRIBE outro (owner, 11 Dec).
Pipeline files: `episodes/call01/short.json`, `episodes/call01ta/short.json`.
Estimated length: English about 56 s (162 words), Tamil about 65 s.

Story shape v4: the journey of one 'ஹலோ' from Chennai to a friend in Madurai, with one real piece of network tech per step, each a surprise most viewers don't know.

---

## call01ta (Tamil) — v4, native Tamil, the journey of one "ஹலோ"
**Title:** உங்க ஒரு "ஹலோ", friend காதுக்கு போய் சேர்றதுக்குள்ள என்ன எல்லாம் நடக்குது? #shorts
**Cover text:** "ஒரு ஹலோ = 50 துண்டு!" (white + yellow)
Estimated length: about 100 s as one video (EN about 77 s). Option: split into Part 1 (finding the friend: IMSI, location, SIM key) + Part 2 (the voice: 50 slices, fibre, handover), about 50 s each.

| # | Tamil (spoken) | English meaning (helper only) |
|---|---|---|
| 1 | Chennai-ல இருந்து, மதுரையில இருக்கிற friend-க்கு 'ஹலோ மச்சான்'னு சொல்றீங்க. அந்த ஒரு 'ஹலோ', கண் இமைக்கிற நேரத்துல அங்க போய் சேருது. இடையில நடக்குறது ஒரு பெரிய adventure. | From Chennai you say 'Hello machan' to a friend in Madurai. That one 'hello' gets there in the blink of an eye. What happens in between is a big adventure. |
| 2 | முதல் twist: network உங்க friend-ஐ அவன் phone number வெச்சு தேடுறதே இல்ல. நீங்க அடிச்ச number-ஐ ஒரு பெரிய database-ல பார்த்து, அவன் SIM-க்குள்ள ஒளிஞ்சிருக்கிற வேற ஒரு ID-ஆ மாத்திக்குது. அதுக்கு பேரு IMSI. | First twist: the network doesn't look for your friend by his phone number. It looks up the number you dialled in a huge database and turns it into a different ID hidden inside his SIM, called the IMSI. |
| 3 | அதே database-ல, அவன் phone கடைசியா எந்த ஏரியால இருந்துச்சுன்னும் இருக்கும். ஏரியா மாறும்போதெல்லாம், phone தானாவே network-கிட்ட 'நான் இங்க வந்துட்டேன்'னு report பண்ணிடும். அந்த ஏரியா tower-ல எல்லாம் network அவனை கூப்பிட, phone 'இதோ இருக்கேன்'னு பதில் சொல்லுது. | The same database holds the area where his phone was last seen. Every time it changes area, the phone reports 'I've arrived here' to the network by itself. The network calls him from all the towers in that area, and the phone answers 'Here I am'. |
| 4 | இதுல ஒரு security ரகசியமும் இருக்கு. ஒவ்வொரு SIM-க்குள்ளயும் ஒரு ரகசிய சாவி இருக்கு. அது SIM-ஐ விட்டு வெளிய வரவே வராது. Network ஒரு புதிர் போடும். அந்த சாவி வெச்சு SIM சரியான விடை சொன்னா தான், 'இது உண்மையான SIM'னு நம்பும். | There's a security secret too. Every SIM has a secret key that never leaves the SIM. The network sets a puzzle; only if the SIM answers correctly using that key does the network trust it is the real SIM. |
| 5 | இப்போ உங்க குரல். நீங்க பேசுறதை phone, இருபது millisecond-க்கு ஒரு துண்டா வெட்டுது. ஒரு second-க்கு அம்பது துண்டு! ஒவ்வொண்ணையும் numbers-ஆ சுருக்கி அனுப்புது. | Now your voice. The phone cuts what you say into a piece every twenty milliseconds: fifty pieces a second! It compresses each into numbers and sends it. |
| 6 | அந்த துண்டுகள் காத்துல பறக்குறது பக்கத்து tower வரைக்கும் தான். அப்புறம் பெரும்பாலும், முடி அளவு மெல்லிசான fibre cable-க்குள்ள, ஒளியா பாயுது. | Those pieces fly through the air only to the nearest tower. After that they mostly travel as light inside fibre cable as thin as a hair. |
| 7 | Bus-ல பேசிட்டே போனா? ஒரு tower-ல இருந்து அடுத்த tower-க்கு உங்க call கை மாறிட்டே இருக்கும். இதுக்கு பேரு handover. பெரும்பாலும் நீங்க கவனிக்கவே மாட்டீங்க. | Talking on a bus? Your call keeps being handed from one tower to the next. This is called handover. Most of the time you won't even notice. |
| 8 | மதுரையில, அவன் phone அந்த துண்டுகளை எல்லாம் திரும்ப ஒட்டி, உங்க குரலா மாத்துது. 'ஹலோ மச்சான்!' | In Madurai, his phone joins all those pieces back together into your voice: 'Hello machan!' |
| 9 | இதுல எது உங்களுக்கு புதுசு? Comment-ல சொல்லுங்க. பிடிச்சிருந்தா like பண்ணுங்க. இது மாதிரி டெக் கதைகளுக்கு, TechDecoded தமிழ் சப்ஸ்க்ரைப் பண்ணுங்க. | Which of these was new to you? Tell me in the comments. If you liked it, hit like. For more tech stories like this, subscribe to TechDecoded Tamil. |

Animation: Chennai → Madurai map with a glowing "ஹலோ" bubble; a phone number turning into a database row and flipping into a hidden ID inside a SIM chip (labelled IMSI); a phone moving across area boundaries and pinging "நான் இங்க வந்துட்டேன்"; towers in one area calling out, the phone answering; the SIM chip with a locked key icon solving a puzzle (padlock opens); a sound wave sliced into 20 ms pieces with a counter running to 50 per second; pieces jumping to a rooftop tower then becoming light pulses inside a hair-thin glowing fibre; a bus driving past three towers with the call line hopping tower to tower; pieces snapping back into a sound wave in Madurai, "ஹலோ மச்சான்!". Generic towers, no operator logos.

---

## call01 (English, global) — v4, written separately
**Title:** What happens to your voice in the second after you say hello
**Cover text:** "50 SLICES A SECOND"

| # | Narration |
|---|---|
| 1 | You say hey to a friend on the other side of the country, and they hear you almost instantly. In between, your voice goes on a wild trip. |
| 2 | Twist one: the network never uses your friend's phone number. It looks it up in a giant database and swaps it for a hidden ID stored in their SIM, called the IMSI. |
| 3 | That database also knows roughly where their phone is, because phones report in whenever they move to a new area. The network calls out for it there, and the phone answers. |
| 4 | Twist two: every SIM holds a secret key that never leaves the card. The network sends it a random puzzle, and only the real SIM can solve it. |
| 5 | Then your voice gets chopped into slices, one every twenty milliseconds. That's fifty slices a second, each squeezed into numbers. |
| 6 | The slices only fly through the air to the nearest tower. After that, they mostly race as flashes of light inside fibre cables as thin as a hair. |
| 7 | Walking while you talk? Your call jumps from tower to tower. It's called a handover, and most of the time you never notice. |
| 8 | On the other end, your friend's phone stitches the slices back together, and they hear: hey. |
| 9 | Which part surprised you? Tell me below. Like and subscribe to TechDecoded with Max for more tech, decoded. |

## Facts and sources
- The network identifies a subscriber by the IMSI stored in the SIM (the primary key of the HLR/HSS record); the dialled number (MSISDN) is looked up and translated to the IMSI. [Wikipedia: Network switching subsystem (HLR, MSISDN → IMSI)](https://Www.Wikipedia.org/wiki/GMSC) · [BME lecture: mobile scenarios](https://www.tmit.bme.hu/sites/default/files/CommNetw2_03_2019_MobileScenarios.pdf)
- Each SIM stores a secret key (Ki) that cannot be read out and is never transmitted; the network sends a random challenge and only a SIM holding the key computes the right response. [TU Ilmenau: GSM/UMTS security](https://www.tu-ilmenau.de/fileadmin/Bereiche/IA/telematik/Lehre/Network_Security/WS_2025/16_GsmUmts-2Up.pdf)
- VoLTE speech codecs (AMR-WB, EVS) encode speech in 20 ms frames, i.e. 50 frames per second. [RFC 3267 (AMR / AMR-WB over RTP)](https://www.ietf.org/rfc/rfc3267.txt) · [Ericsson: overview of the EVS codec architecture](https://fr.slideshare.net/Ericsson/overview-of-the-evs-codec-architecture)
- Optical fibre carries data as light; a typical fibre is about the thickness of a human hair (125 µm cladding). Phones moving between cells keep the call by handover. Kept qualitative: "most of the time you won't notice", no millisecond figure for handover, no claim that SIMs can never be copied.
- A mobile call goes by radio only from the phone to a nearby cell tower (and from the far tower to the other phone); in between, towers connect to the operator's core network over backhaul links, mostly fibre today (some towers still use microwave radio links, hence "usually" / "பெரும்பாலும்"). [Wikipedia: Last mile](https://wikipedia.com/wiki/Last_mile_(telecommunications)) · [Fiber Optic Association: fiber for wireless](https://thefoa.org/tech/ref/appln/wireless.html) · [AT&T: network foundation](https://about.att.com/innovationblog/2019/03/att_network_foundation.html)
- Idle phones register / update their location area with the network; for an incoming call the network looks up where the subscriber was last registered and pages the phone in all cells of that location area, using a temporary identity code rather than the phone number; the phone answers the page and the call is set up, then it rings. [US patent 6792278: establishing a signalling connection with a mobile station](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6792278) · [US patent 9686667: distributed paging](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9686667) · [US patent 6771983: signalling with pooled MSCs (HLR lookup)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6771983)
- If the phone does not answer the page (switched off or out of coverage), it is never alerted, so the caller hears no ringing; the network plays an announcement such as "switched off" / "not reachable". The ringing tone the caller hears is played while the called phone is alerting, which only happens after it answered the page. Hence "usually" / "பொதுவா": a ring normally means the phone was on (edge cases such as operator-specific announcements or forwarding are not claimed).
- India has about 129 crore wireless (mobile) subscribers (TRAI data, Aug 2026; script says "more than 120 crore"). [TRAI press releases 2026](https://trai.gov.in/sites/default/files/2026-10/PR_No127of2026.pdf) · [FoneArena: wireless subscribers cross 1.3 billion](https://www.fonearena.com/blog/488465/indias-telecom-subscriber-base-june-2026.html)
- Deliberately general: "seconds", not an exact call-setup time; no operator names; no tower ranges.

**Description line (required):** "Narration is AI-generated (Google Gemini text-to-speech); the script is researched and fact-checked. Maps, towers and signals are simplified illustrations."

## Decisions for the owner
1. Approve the English script.
2. Approve the Tamil script.
3. Episode id `call01` / `call01ta` (OK to rename).
