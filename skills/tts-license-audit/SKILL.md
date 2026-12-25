---
name: tts-license-audit
description: Audit whether a text-to-speech or voiceover stack may legally and affordably be used in monetized faceless videos. Use when choosing between free tiers, paid plans, editor built-in voices, cloud TTS APIs, or open-source voice models; when checking voice-cloning permission; when calculating quota and cost per video; or when a channel is about to enable ads, sponsorships, affiliate links, or product sales. Separates code, model-weight, voice, and output licenses, catches the free-tier non-commercial trap, and builds a dated evidence file. Tuned for Indonesian-language narration and technical terms, with licensing principles that apply in any language.
---

# Monetization-Safe TTS & Voiceover License Audit

A voice that sounds perfect is worthless if the video earning money from it has to come
down. This skill audits a voice stack the way an auditor would: four separate licenses,
one dated paper trail, and a cost model that survives a full month of publishing — not
one demo clip.

The rule underneath everything: **"free to generate" and "free to monetize" are two
different permissions, and only the license text grants the second one.** Marketing
pages, forum posts, and videos about a tool grant nothing.

## 1. Split the stack into four licenses

Never ask "is this TTS allowed for monetization?" as one question. Ask it four times,
because each layer can block you independently:

1. **Code license** — the software that runs synthesis. Open-source code (for example a
   permissive or copyleft license) covers the program, not necessarily anything it
   produces or loads.
2. **Model-weights license** — the trained weights the code loads. Weights are
   frequently released under different, stricter terms than the code: research-only,
   non-commercial, or gated behind an agreement you accept when downloading. A
   permissive code license never upgrades restricted weights.
3. **Voice license** — the specific voice, speaker embedding, or voice clone. A preset
   voice, a community-shared voice, and a cloned voice are three different rights
   situations. The person whose voice it is holds rights no software license can give
   you.
4. **Output license** — the generated audio file and what you may do with it: publish
   it, monetize it, sublicense it to a client or sponsor, keep using it after
   cancelling, use it in ads. This is the layer creators assume and the layer that
   decides takedowns.

A stack passes only when all four layers permit your exact use. Record a verdict per
layer — permitted, permitted with conditions, prohibited, or unclear — never one blended
"probably fine."

## 2. Verify on official pages, and date every check

Vendor pricing, quotas, and license terms change without notice, so this skill
deliberately teaches verification instead of memorized facts. Any price, quota, or
license claim you cannot point to on an official page today is a rumor, however
confident the source sounds.

For each candidate tool, in this order:

- Find the official license or terms page, the official pricing page, and for open-
  source projects the license files in the official repository — check for separate
  files covering code, weights, and any sample voices, because they often differ.
- Read for the exact use you need: commercial use, monetized video, broadcast or
  advertising use, client work, and redistribution. "Commercial use allowed" on a
  summary page still needs the terms behind it; summaries simplify, terms govern.
- Note what the free tier actually grants, in writing, separately from what paid tiers
  grant. If the free tier's commercial rights are not stated, treat them as not granted
  until the vendor says otherwise in its own text.
- Save the evidence the same day (section 6) with the check date. An undated screenshot
  proves nothing about which terms applied when you generated the audio.
- Re-verify before each monetization milestone — enabling ads, signing a sponsor,
  launching a product — and whenever a vendor announces new terms. A check from six
  months ago describes a product that may no longer exist.

When terms are ambiguous, the honest verdict is "unclear," with the exact clause quoted.
Unclear is a usable answer: it means ask the vendor in writing or choose a clearer
stack. Guessing "allowed" is not an audit.

## 3. The free-tier non-commercial trap

The most expensive mistake in faceless production is generating a back catalog on a free
tier, then discovering the audio was never licensed for monetization.

- Assume a free tier is non-commercial until its official terms explicitly grant
  commercial or monetized use. Free tiers commonly restrict output to personal,
  educational, or evaluation use, require attribution, add a watermark, or cap usage —
  each condition is a separate gate.
- **Upgrading later does not retroactively legalize earlier audio.** Audio generated
  under non-commercial terms stays under those terms unless the vendor's text explicitly
  says otherwise. Budget for re-generating every affected video under a commercial
  license, or do not publish it monetized.
- The same trap applies to trial credits, student plans, promotional bundles, and editor
  built-in voices whose rights are tied to a subscription. Ask what happens to already-
  published audio when the plan lapses: some terms let published work stand, others do
  not.
- Test voices freely, but generate publishable audio only under terms that already
  permit the video's intended monetization. A test clip is cheap; a catalog re-voice is
  not.
- Watch for attribution and disclosure conditions that survive into paid tiers, such as
  crediting the tool, labeling AI-generated voice, or platform rules for synthetic
  media. Meeting the vendor's terms does not waive the platform's.

## 4. Voice cloning: only your voice, or written permission

- Clone only a voice you own — your own recorded voice — or a voice whose owner gave you
  explicit, written, revocable-or-not permission covering monetized use, the topics you
  publish, and how long the permission lasts. A casual "sure, use my voice" in chat is
  not a license; get scope, duration, compensation, and withdrawal terms in writing.
- Never clone a celebrity, public figure, coworker, or another creator to borrow their
  identity or audience, even if the tool makes it one click. Impersonation and
  publicity-rights problems attach to the channel, not the tool, and platforms treat
  deceptive synthetic voice as a policy issue separate from copyright.
- Community-shared voice models and embeddings carry the same question as weights: who
  trained this, on whose recordings, under what permission? If the provenance is
  unstated, treat the voice layer as unclear no matter how clean the code license looks.
- Keep the consent record and the original reference recordings with the license
  evidence. If permission is ever withdrawn, you need to know exactly which videos used
  that voice — which the per-video log in section 6 gives you.
- Check whether the tool itself requires proof of consent or ownership before cloning,
  and whether its terms shift liability for misuse onto you. They usually do; plan as if
  they do.

## 5. Cost per video and quota that survives the month

A plan is affordable only at your publishing cadence, with retakes counted. Use the
worksheet in `references/cost-worksheet.md` and these rules:

- Measure your real script length in characters and words for a typical video, then
  multiply by a retake factor. First generations fail: mispronounced terms, wrong
  emphasis, changed facts. A factor of 1.5–2x on raw script length is a realistic
  planning range until your own logs say otherwise.
- Convert quota units carefully. Vendors bill by characters, words, minutes of audio,
  credits, or requests, and some count spaces, punctuation, or markup tags. Confirm the
  counting method on the official pricing page before comparing plans.
- Compute cost per finished video and cost per month at your cadence, including the
  months a video earns nothing. Compare that against realistic revenue per video, not
  best-case revenue.
- Check quota mechanics: monthly reset or rollover, expiry of purchased credits,
  concurrency and rate limits, maximum characters per request (long scripts may need
  chunking, which affects prosody), and whether commercial rights differ between
  subscription quota and top-up credits.
- Price the exit. If you cancel, can you keep publishing with audio already generated,
  and can you re-generate a corrected line next year? A cheap plan that strands your
  catalog is expensive.
- For open-source stacks, cost is hardware, time, and maintenance instead of quota:
  generation speed on your machine, storage for weights, and the hours spent fixing
  pronunciation. Count those honestly against a paid plan's monthly fee.

## 6. Keep a license evidence file

If a platform, sponsor, or rights holder ever asks, "the tool said it was fine" is not
evidence. Keep, per tool and per plan change:

- Dated copies or screenshots of the official license, terms, and pricing pages you
  relied on, with the URL visible, saved as files — pages change, and your copy shows
  the terms on your check date.
- Receipts and plan records showing which tier was active on the dates you generated
  publishable audio.
- For open-source stacks, the exact license files from the repository at the version or
  commit you used, for code and weights separately.
- Voice consent records for any cloned or shared voice.
- A per-video log: video title or ID, generation date, tool, plan, voice, script
  version, and where the raw audio file lives. This log is what makes a re-voice, a
  takedown response, or a consent withdrawal a one-afternoon job instead of a catalog-
  wide panic.

Store the evidence with the channel's business records, backed up outside the editing
machine. Review it whenever terms change; new terms usually govern new audio, and your
dated copies are how you show which audio is which.

## 7. Indonesian pronunciation and technical terms

License-clean audio that mispronounces the language still fails. Test before committing
quota or a catalog:

- Build a fixed test script in Indonesian that stresses what breaks: numbers, dates,
  currency amounts, percentages, abbreviations, English loanwords and product names, and
  the technical vocabulary of your niche (for example spreadsheet, database, and
  programming terms read aloud). Run the identical script through every candidate voice
  and keep the recordings for comparison.
- Listen for natural stress and intonation, not only correct sounds. Indonesian
  narration that is intelligible but flat, or that stresses syllables like English,
  tires viewers within seconds — the exact failure that makes faceless channels feel
  machine-made.
- Check how the voice handles code-switching: Indonesian sentences carrying English
  terms are normal in tech and education content. A voice that switches accent violently
  mid-sentence, or reads English terms with Indonesian phonetics when your audience
  expects the English reading, will need per-term fixes.
- Use the tool's pronunciation dictionary, phoneme input, or respelling tricks where
  available, and keep a channel pronunciation glossary: term, intended reading,
  respelling that worked. Apply it to every script before generation so fixes compound
  instead of being rediscovered.
- Prefer voices trained for Indonesian over multilingual voices that merely support it,
  and verify claimed language support by listening, not by the language list on a
  marketing page. A listed language can still mean a robotic voice your audience will
  not tolerate daily.
- Freeze the script before generation (facts, numbers, names) so quota is spent once.
  Every post-generation script change costs a re-generation and, if the voice or plan
  changed meanwhile, a consistency problem.

## 8. Word timestamps for subtitles and scene cues

- Prefer tools that export word- or sentence-level timestamps, alignment data, or
  subtitle files alongside the audio. Timestamps from the actual generated audio are
  what let subtitles and visuals land on the spoken word.
- If the tool exports none, plan a forced-alignment or transcription step on the
  finished audio, and budget its time and cost like any other part of the stack. Never
  time subtitles by estimating from script length; synthetic speech pace varies enough
  to drift visibly.
- Verify timestamp accuracy on a sample with numbers and technical terms, where
  alignment most often slips, before building a pipeline on it.
- Keep the timestamp file beside the raw audio in the per-video log, so a re-edit months
  later does not require re-aligning from scratch.

## 9. Fallback when quota runs out

Decide the fallback before the deadline that needs it:

- Rank fallbacks by license safety first, voice similarity second: a second paid tool
  with clear commercial terms, a higher tier of the same tool, an open-source stack
  whose four layers you have already audited, or your own recorded voice. An unaudited
  free tier is not a fallback; it is the trap from section 3 wearing a deadline.
- Pre-audit the fallback stack fully — all four layers, evidence file, pronunciation
  test — while there is no deadline. Auditing under time pressure is how unclear terms
  get waved through.
- Keep scripts, glossary, and generation settings tool-agnostic enough to re-voice a
  video elsewhere: plain-text scripts, the pronunciation glossary, and notes on speed
  and pitch settings per voice.
- Set a quota alarm at a level that covers your remaining planned videos plus retakes,
  checked on a fixed day each cycle, so exhaustion is a scheduled decision instead of a
  publishing-day surprise.
- If no licensed fallback is ready, delaying a video is cheaper than publishing
  monetized audio you may have to pull. Protect the catalog over the cadence.

## 10. The audit verdict

Close every audit with a short written verdict, using `references/license-checklist.md`:

- Per-layer verdicts (code, weights, voice, output) with the official source and check
  date behind each.
- The exact monetization uses permitted: ads, sponsorship, affiliate, client work, ads
  for your own products — listed separately, because terms often permit some and not
  others.
- Cost per finished video and per month at cadence, with the retake factor stated.
- Pronunciation and timestamp findings from the test script.
- The fallback stack and its audit status.
- Open "unclear" items and who must answer them — vendor in writing, or a qualified
  professional for high-stakes use. This skill is an audit discipline, not legal advice;
  when revenue or a sponsor contract rides on a clause, get the clause read
  professionally.

A stack you cannot write this verdict for is not ready to carry a monetized channel,
however good the demo sounded.
