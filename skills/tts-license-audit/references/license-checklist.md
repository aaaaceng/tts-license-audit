# TTS License Audit Checklist

Copy this file per candidate tool. Fill every line from official pages only,
and write the check date on the day you check. "Unclear" is a valid verdict;
blank is not.

## Candidate

- Tool / model name and version:
- Vendor or project, official site / repository URL:
- Plan or tier audited (free / trial / paid / self-hosted):
- Intended use: ads / sponsorship / affiliate / client work / own-product ads
- Language and voice intended for production:
- Audit date:
- Auditor:

## Layer 1 — Code license

- [ ] License name and official source URL:
- [ ] Commercial use of the software permitted? Quote the clause:
- [ ] Conditions (attribution, copyleft, notice files):
- Verdict: permitted / permitted with conditions / prohibited / unclear

## Layer 2 — Model-weights license

- [ ] Weights license name, separate from code? Official source URL:
- [ ] Gated download or agreement accepted? Date accepted:
- [ ] Commercial use of the weights permitted? Quote the clause:
- [ ] Research-only or non-commercial restriction present?
- Verdict: permitted / permitted with conditions / prohibited / unclear

## Layer 3 — Voice license

- [ ] Voice type: preset / community-shared / cloned
- [ ] If cloned: voice owner, written consent on file, scope and duration:
- [ ] If shared: who trained it, on whose recordings, under what permission:
- [ ] Impersonation or identity restrictions in the terms:
- Verdict: permitted / permitted with conditions / prohibited / unclear

## Layer 4 — Output license

- [ ] Generated audio may be published in monetized video? Quote the clause:
- [ ] Sponsored segments and advertising use permitted?
- [ ] Client work / sublicensing permitted?
- [ ] Rights survive cancellation or plan lapse? Quote the clause:
- [ ] Attribution, watermark, or AI-voice disclosure required?
- [ ] Free-tier output rights stated explicitly, or assumed? (Assumed = fail)
- [ ] Retroactive upgrade clause: does upgrading legalize earlier audio?
      (If not stated in writing, answer is no.)
- Verdict: permitted / permitted with conditions / prohibited / unclear

## Evidence saved

- [ ] Dated copy of license / terms page, URL visible
- [ ] Dated copy of pricing page showing quota and counting method
- [ ] Receipt or plan record covering generation dates
- [ ] Repository license files at the version used (code and weights)
- [ ] Voice consent record, if applicable
- [ ] Evidence backed up outside the editing machine

## Quality gates

- [ ] Indonesian test script generated (numbers, dates, currency,
      abbreviations, loanwords, niche technical terms)
- [ ] Stress and intonation natural enough for daily publishing
- [ ] Code-switching behavior acceptable; glossary fixes recorded
- [ ] Word-level timestamps exported, or alignment step planned and priced
- [ ] Timestamp accuracy spot-checked on numbers and technical terms

## Fallback

- [ ] Fallback stack named and fully audited (all four layers)
- [ ] Scripts and pronunciation glossary kept tool-agnostic
- [ ] Quota alarm level set: ______ (covers planned videos + retakes)

## Final verdict

- Overall: approved for monetized use / approved with conditions /
  not approved / unclear pending written vendor answer
- Conditions or open questions, with the exact clause in doubt:
- Re-check trigger and date (terms change, monetization milestone):
