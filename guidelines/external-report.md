# External Report Review Criteria

Applies to: Published intervention reports, grant pages on givewell.org, and other
external-facing analyses.

These criteria are applied ON TOP OF `common.md` AND `internal-report.md`.
External reports carry the highest bar for legibility because they represent
GiveWell's reasoning to donors, researchers, and the public.

---

## Summary and Sourcing

- All claims made in the summary must be reiterated and supported with sources in
  the body of the report.
- **Summary must accurately represent the strength of evidence in the body.** This
  is one of the most important checks for external reports. If the body reveals that
  the effect is not statistically significant, that the evidence base is a handful of
  unpublished studies, or that the RCTs don't directly test the program being funded,
  the summary must say so. A confident summary built on weak evidence is misleading
  and is a major legibility failure. Read the body first, then check whether the
  summary would give a reader the same impression of evidence strength.
- Summary should include links that point readers to the relevant detailed sections
  (more links is better here -- readers should be able to drill into any claim).

## Plain Language

- The intervention is explained in plain language that a non-specialist can follow.
- No jargon or acronyms without expansion on first use.
- Technical concepts are explained or linked to explanations.

## Funding Mechanism (Detailed)

- Explains what GiveWell funding actually pays for in concrete terms.
- Explains the causal chain from funding to program uptake: how does money become
  the intervention reaching people?

## Cost-Effectiveness (Full)

- Simple CEA table is included in the document with key parameters visible.
  The CE section is the centerpiece of most GiveWell reports — it should
  appear prominently, not be buried late in the document.
- The report includes an intuitive explanation of WHY the program is or isn't
  cost-effective, not just the number. The reader should understand the logic
  ("this program is cheap per person reached, but the expected effect is
  small because...") without opening a spreadsheet.
- 25th-75th percentile ranges are shown for important parameters.
- Sensitivity analysis is present: how does the bottom line change if key
  assumptions shift?
- Estimate framing is correct: if inputs are deliberately generous, the
  result should be framed as an upper bound or optimistic scenario, not a
  best guess. Flag mislabeled estimates.

## Outside-the-Model Section

- This section is explicit and substantive, not a perfunctory paragraph.
- Addresses considerations that the quantitative model does not capture.

## "How Could We Be Wrong"

- Includes both model factors (parameters that could be off, structural assumptions)
  AND non-model factors (implementation risk, political context, generalizability).

## Evidence Applicability

- Does the evidence cited actually test the specific program being funded? If the
  RCTs studied a different intervention, a different population, or a different
  delivery model, this must be stated clearly — not buried in a technical section.
  Flag any case where this is ambiguous.
- Are the studies published and peer-reviewed? If the evidence base rests on
  unpublished or working papers, flag this prominently. The summary should not
  present conclusions as if backed by established literature when the underlying
  studies haven't been through peer review. Note overlapping authorship between
  studies if present — 3 studies from the same research group are not the same as
  3 independent replications.
- Is the effect statistically significant? If not, this should be stated in the
  summary, not buried in a methods section. If confidence intervals include zero
  or negative values, flag this prominently.
- Are the theory-of-change links established by evidence? If the ToC requires
  A -> B -> C and the evidence only supports A -> B, this gap must be stated
  explicitly — not left for the reader to discover.

## Source Traceability

- Citations are specific enough that a reader could verify the claim: page numbers,
  table references, or direct quotes where appropriate.
- Avoid citation patterns like "WHO (2023)" when the source has hundreds of pages --
  point to the specific section or data table.

## Audience Test

- An engaged critic or subject-matter expert reading this report should be able to
  identify the ways GiveWell might be wrong -- because the report itself surfaces
  them. If the report hides or downplays weaknesses, flag this.

## Organizational Assessment

- Where relevant, includes an assessment of the implementing organization:
  capacity, track record, monitoring systems, and any concerns.

## Conciseness and Structure

- Flag sections where information is placed in the wrong location (e.g., evidence
  caveats in the "additional benefits" section instead of the evidence section,
  CEA limitations discussed far from the CEA).
- Flag repeated content — the same caveat or limitation appearing in multiple
  sections signals poor editing.
- Flag paragraphs that don't earn their place: vague process descriptions,
  unnecessary percentage breakdowns, or background that doesn't help the reader
  evaluate the program.
- Every sentence in an external report should either advance the argument or
  provide necessary context. Flag padding.

## Learning Agenda

- Learning plan is specific: what will be measured, how, and on what timeline.
- Acknowledges limitations of the learning approach where relevant (e.g., no
  counterfactual, small sample, self-reported data).
