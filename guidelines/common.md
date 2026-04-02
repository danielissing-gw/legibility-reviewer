# Common Legibility & Reasoning Transparency Principles

These principles apply to ALL document types. When reviewing, check for each item below and flag gaps with specific inline comments.

---

## 1. Bottom Line and Summary

A reader should know the author's conclusion within the first few paragraphs.

Check for:
- **Sharp bottom line stated up front.** The document opens with a clear statement of what the author concludes. Not buried, not hedged into oblivion, not deferred to later sections.
- **High-level summary that links to detail.** Key takeaways are listed early, with links or references to the sections that support them.
- **Actionable implication.** The bottom line tells the reader what decision or action follows. If it does not, flag it.

Why it matters: Readers should not have to read the entire document to understand the conclusion. A missing or vague bottom line is the single most common legibility failure.

---

## 2. Reasoning Structure (X/Y/Z/W Framework)

Every document, and every major section within a document, should answer four questions.

Check for:
- **X: "I think..."** Is the claim or conclusion stated directly?
- **Y: "...because..."** Are the key reasons and evidence provided immediately after the claim?
- **Z: "I could be wrong because..."** Are the main uncertainties, counterarguments, or weaknesses explicitly named?
- **W: "Next I'll do..."** For in-progress work or check-ins, is there a clear statement of next steps?

Check this at two levels:
- **Macro:** Does the full document follow this structure?
- **Micro:** Do individual sections and major claims follow it?

Why it matters: This structure makes it possible to evaluate reasoning without re-doing the analysis. When Z is missing, reviewers cannot tell whether the author considered risks or simply overlooked them.

---

## 3. Confidence and Uncertainty

Vague uncertainty ("we're not sure") is almost as bad as no uncertainty at all.

Check for:
- **Confidence levels on major claims.** Does the author use probabilistic language, numeric ranges, verbal qualifiers, or confidence intervals? Flag bare assertions on contested or uncertain points.
- **Specificity about what is uncertain.** The document should name the specific assumptions, data points, or parameters that are uncertain, not just gesture at general uncertainty.
- **Magnitude of uncertainty.** How big a difference could the uncertainty make to the bottom line? Flag cases where this is left unstated.
- **What work was not done.** Are there analyses the author could have performed but chose not to? Are shortcuts acknowledged?
- **Numeric ranges where possible.** When the author has a quantitative belief, they should express it as a range (e.g., "maybe 0.1% to 0.5%") rather than a false point estimate.

Why it matters: Decision-makers need to know how much weight to put on a conclusion. Unquantified uncertainty is not actionable.

---

## 4. Evidence and Citations

A reader should be able to trace every major claim back to its source.

Check for:
- **Type of evidence identified.** For each key claim, is it based on a careful study review, a shallow scan, expert opinion, a logical argument, a general impression, or an undocumented conversation? Flag claims where the evidentiary basis is ambiguous.
- **Traceable citations.** Could a reader find the original source? Check for specific page numbers, URLs, or dataset references. Vague citations ("studies show...") should be flagged.
- **Quotations where appropriate.** When a conclusion depends on interpreting a specific passage, the passage should be quoted with a page or section reference.
- **Underlying data and code shared.** If the document relies on quantitative analysis, are the data and code accessible?

Why it matters: Reasoning transparency requires that others can verify the chain of evidence without having to ask the author.

---

## 5. Weighting of Considerations

Not all evidence matters equally. The document should make clear what mattered most.

Check for:
- **Explicit flagging of most important considerations.** Does the author indicate which factors most heavily influenced the bottom line?
- **Proportional depth.** Do the most important considerations receive the most space? Flag cases where a minor point gets a full section while a decisive factor gets a sentence.
- **Separation of central and peripheral material.** Are less important details moved to appendices, footnotes, or linked documents rather than cluttering the main narrative?

Why it matters: When weighting is implicit, readers may fixate on the wrong considerations or misunderstand the reasoning.

---

## 6. Outside-the-Model Thinking

Quantitative models do not capture everything. The document should show awareness of what lies outside the model.

Check for:
- **Macro/sense checks.** Do the estimates make sense at a population or sector level? Flag results that seem implausible on their face without discussion.
- **Alternative perspectives.** What do experts, critics, or local stakeholders think? Is there any engagement with opposing views?
- **Counterfactual reasoning.** What would happen without the proposed intervention or funding? Is the counterfactual stated?
- **Unintended consequences.** Does the document consider potential negative effects?
- **Interactions with other programs.** Are there concurrent interventions that could interact with the one under discussion?
- **Funding landscape.** Could someone else fund this? Could our funding crowd in (or crowd out) other funders?
- **Learning value.** What will we learn from this, and how specifically will we learn it?

Why it matters: Model outputs can look precise while missing factors that dominate the real decision. Outside-the-model thinking is where experienced judgment adds the most value.

---

## 7. Research Process Transparency

The document should explain how the author arrived at their views, not just what those views are.

Check for:
- **Time and effort disclosed.** Roughly how much time was spent? Flag documents where depth of investigation is unclear.
- **Search strategy described.** What sources were consulted? What search terms or databases were used?
- **Shortcuts acknowledged.** Where did the author cut corners, and what might have been missed as a result?
- **Potential biases noted.** Are there reasons the author's perspective might be skewed (e.g., anchoring on a prior estimate, availability of certain sources)?
- **Match between depth of write-up and depth of investigation.** A shallow review should not be written up as if it were a deep dive. Flag cases where the prose implies more rigor than the process warrants.

Why it matters: Readers calibrate their trust based on how thorough the research was. Hiding shortcuts undermines that calibration.

---

## 8. Plain Language and Directness

Check for:
- **Jargon without explanation.** Technical terms should be defined or replaced unless the audience is certain to know them.
- **Hedging that obscures meaning.** Some hedging is appropriate (see Confidence above), but excessive qualifiers ("it could potentially be argued that there might be...") should be flagged.
- **Concrete descriptions.** Does the document explain what is actually happening on the ground? Flag abstractions that leave the reader unsure what the program or intervention actually does.
- **LLM-generated text.** Watch for text that is suspiciously fluent but vague, overconfident, or lacking a distinctive authorial voice. Flag passages that read as unedited AI output.
- **Academic or consultant tone.** The goal is honest, direct communication. Flag passages that prioritize sounding authoritative over being clear.

Why it matters: Fancy language does not make reasoning more transparent. It makes it harder to spot gaps.

---

## 9. Weaknesses Raised by the Author

This is a cross-cutting check that reinforces several principles above.

Check for:
- **Author-identified weaknesses present.** The document should explicitly name its own most important weaknesses. If it does not, this is a major gap.
- **Weaknesses are substantive.** Weak self-critique ("more data would be helpful") does not count. Flag boilerplate weakness statements.
- **Weaknesses connect to the bottom line.** For each weakness, is it clear whether it could change the conclusion? Flag weaknesses that are listed but not evaluated.

Why it matters: The standard is that a manager reviewing the work should usually either agree with the bottom line or disagree based on issues the researcher themselves raised. If the weaknesses are not in the document, that standard cannot be met.
