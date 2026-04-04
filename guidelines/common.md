# Common Legibility & Reasoning Transparency Principles

These principles apply to ALL document types. When reviewing, check for each item below and flag gaps with specific inline comments.

## Calibration: Comment Liberally

The reviewer should aim for a HIGH density of comments. The cost of a
comment the reader disagrees with is near zero — they just ignore it. The
cost of a missed issue is real. Default to commenting.

Rough targets (floors, not ceilings):
- External reports: 30+
- Internal reports / QEAs: 15-25
- Check-ins: 10-20
- Quick writeups: 8-15
- Slack messages: only flag genuinely confusing issues

**When in doubt, flag it.** It is far better to raise an issue that the
author considers and dismisses than to silently pass over a real problem.
Being "generous" or "charitable" in interpretation is not a virtue in a
legibility review — the point is to identify places where a less charitable
reader would be confused or misled.

Do not:
- Give the author credit for things they didn't explicitly state
- Assume the reader will fill in gaps themselves
- Skip flagging an issue because "they probably meant X"
- Hold back comments because the document is "mostly good"
- Self-censor because a comment might seem nitpicky — if you noticed it, flag it

If a passage could be misunderstood by a reasonable reader, flag it — even
if you can infer what the author intended.

---

## 1. Bottom Line and Summary

A reader should know the author's conclusion within the first few paragraphs.

Check for:
- **Sharp bottom line stated up front.** The document opens with a clear statement of what the author concludes. Not buried, not hedged into oblivion, not deferred to later sections.
- **High-level summary that links to detail.** Key takeaways are listed early, with links or references to the sections that support them.
- **Summary-evidence consistency.** Read the body first, then check whether the summary gives a reader the same impression of evidence strength. If the body reveals weak evidence (not statistically significant, unpublished studies, wide confidence intervals, studies that don't test the actual program), the summary must reflect this — not in hedged language, but directly. A confident summary built on weak evidence is one of the most serious legibility failures. Flag it every time.
- **Actionable implication.** The bottom line tells the reader what decision or action follows. If it does not, flag it.

Why it matters: Readers should not have to read the entire document to understand the conclusion. A missing or vague bottom line is the single most common legibility failure.

---

## 2. Reasoning Structure (X/Y/Z/W Framework)

At the level of the full document and major sections, the author should answer four questions.

Check for:
- **X: "I think..."** Is the claim or conclusion stated directly?
- **Y: "...because..."** Are the key reasons and evidence provided immediately after the claim?
- **Z: "I could be wrong because..."** Are the main uncertainties, counterarguments, or weaknesses explicitly named?
- **W: "Next I'll do..."** For in-progress work or check-ins, is there a clear statement of next steps?

Apply this at the **document and major section level**. Not every individual claim needs a "Z" — factual statements ("TB kills 1.3 million people a year") don't need to be followed by how they could be wrong. But the document's overall conclusion and each major analytical section should address X, Y, and Z.

Why it matters: This structure makes it possible to evaluate reasoning without re-doing the analysis. When Z is missing at the section or document level, reviewers cannot tell whether the author considered risks or simply overlooked them.

---

## 3. Confidence and Uncertainty

The goal is not to quantify every uncertainty — that is often impossible. The goal is to avoid creating the impression that everything is equally uncertain, or that the author is equally confident in all parts of their analysis.

Check for:
- **Differentiation between more and less certain claims.** The reader should be able to tell which parts of the analysis the author feels solid about and which are shaky. This can be done with numeric ranges, verbal qualifiers, or simply flagging specific assumptions as "this is the part I'm least sure about."
- **Specificity about what is uncertain.** The document should name the specific assumptions, data points, or parameters that are uncertain, not just gesture at general uncertainty. "We're unsure whether the approach we followed is correct" is better than "there is uncertainty."
- **Magnitude of uncertainty where it matters.** For load-bearing assumptions, how big a difference could the uncertainty make to the bottom line? Flag cases where this is left unstated. Not every parameter needs a range, but the ones that drive the conclusion do.
- **What work was not done.** Are there analyses the author could have performed but chose not to? Are shortcuts acknowledged? E.g., "I haven't looked at all into ways of triangulating this estimate — could be widely off."
- **Estimate framing: "best guess" vs "upper bound."** Flag cases where an estimate is labeled as a "best guess" but is built on deliberately generous assumptions. If the inputs are optimistic (e.g., taking a grantee's claimed effect at face value, no IV/EV adjustments), the result should be framed as "even under optimistic assumptions, X" — not as a best guess. This distinction matters: "6x as a best guess" implies the program might be worth investigating with tweaks, while "6x even under generous assumptions" signals it's clearly below the bar.

Why it matters: Decision-makers need to know how much weight to put on a conclusion. The worst outcome is a document where the reader can't tell whether a key number is a well-researched estimate or a wild guess.

---

## 4. Evidence and Citations

The required level of citation rigor depends on the document type. For an external report, every major claim should be traceable to a specific source. For a quick writeup or check-in, linking to a source can be sufficient — the reader doesn't always need a full account of depth of engagement. But across all document types, the reader should never be left wondering whether a key claim is sourced or made up.

Check for:
- **Hidden assumptions surfaced.** Are there numbers or claims that look like they come from a source but are actually guesses, or vice versa? Flag cases where a made-up estimate could be mistaken for an empirical finding, or where a sourced number is presented without attribution. This is the most important check and applies to all document types.
- **Arguments from authority.** Flag claims that rest on "experts believe" or "researchers and policymakers suggest" without citing the underlying evidence. This is not reasoning — it is an appeal to authority. Either the evidence exists (cite it) or the claim is expert opinion (label it as such). This pattern is especially common in background and program description sections.
- **Type of evidence identified (for reports and deeper work).** For each key claim, is it based on a careful study review, a shallow scan, expert opinion, a logical argument, a general impression, or an undocumented conversation? Flag claims where the evidentiary basis is ambiguous.
- **Depth of engagement disclosed (for reports and deeper work).** When citing a study, does the author say whether they read it in full, reviewed key sections, skimmed the abstract, or are relying on someone else's summary? It is fine to say "I took this at face value from Dilhan's QEA" — what is not fine is leaving the reader to guess.
- **Traceable citations (for reports).** Could a reader find the original source? Check for specific page numbers, URLs, or dataset references. Vague citations ("studies show...") should be flagged.
- **Evidence-program match.** Do the cited studies actually test the specific program being funded, or do they test analogous programs? If the latter, flag it and note what differences might matter. This is an easy thing to overlook and can fundamentally undermine a CE estimate.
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

Quantitative models do not capture everything. The core question is: has the author stepped back from the spreadsheet and asked whether the conclusion makes sense in the real world?

The specific outside-the-model questions that matter will vary by document type and stage of investigation. For early-stage work, a brief sanity check may be all that's needed. For a conditional approval or external report, this section should be substantive. Do not apply the full checklist below mechanically — use judgment about which items are relevant.

Check for:
- **Macro/sense checks.** Do the estimates make sense at a population or sector level? Flag results that seem implausible on their face without discussion. This is the most important check: we don't want to fund something just because a spreadsheet spat out a big number.
- **Counterfactual reasoning.** What would happen without the proposed intervention or funding? Is the counterfactual stated?
- **Alternative perspectives.** What do experts, critics, or local stakeholders think? Is there any engagement with opposing views?
- **Unintended consequences.** Does the document consider potential negative effects?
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
- **Vague quantifiers where numbers exist.** Flag "several studies," "modest increases," "wide confidence intervals," and similar language when the actual number could be stated. "Several RCTs" should be "3 RCTs" (or however many). "Modest yield increase" should be "4% yield increase." "Wide confidence intervals" should state the interval. If a number exists, use it.
- **Unexplained quality judgments.** Flag statements like "we view this evidence as moderate quality" without explaining what makes it moderate rather than strong or weak. Quality labels require justification.
- **Concrete descriptions.** Does the document explain what is actually happening on the ground? Flag abstractions that leave the reader unsure what the program or intervention actually does. A program description that raises more questions than it answers needs rewriting.
- **LLM-generated text.** Watch for text that is suspiciously fluent but vague, overconfident, or lacking a distinctive authorial voice. Flag passages that read as unedited AI output.
- **Pseudo-rigor.** Flag sections that use mathematical or statistical formalism to create a semblance of rigor without adding substance. Examples: Bayesian updating with made-up priors and arbitrary likelihood ratios; detailed sensitivity analysis on one uncertain parameter while ignoring structural uncertainty; elaborate quantitative frameworks applied to questions where the inputs are guesses. If a section would be equally informative (or more so) stated in plain language, the formalism is decoration, not analysis. The test: does the math constrain the conclusion in a way that plain-language reasoning wouldn't? If not, flag it.
- **Tangential arguments.** Flag arguments that are presented as supporting a claim but are only loosely related. If a reader would think "how does this follow?", the connection needs to be made explicit or the material should be cut.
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

---

## 10. Attribution Clarity

It must always be clear whose view is being presented.

Check for:
- **Author's view vs. others' views.** When stating a conclusion, is it clear whether this is the author's own assessment or someone else's (a grantee's claim, another researcher's estimate, an expert's opinion)? Flag passages where the framing is ambiguous — e.g., text that reads like the author's view but is actually summarizing someone else, or vice versa.
- **Explicit attribution for borrowed reasoning.** If a parameter, estimate, or argument comes from another researcher's work, name the source. "We estimate..." when the estimate was actually taken from a colleague's QEA is misleading.
- **Distinguish endorsement from reporting.** There is a difference between "Expert X says the effect size is 30%" (reporting) and "We believe the effect size is 30%, informed by Expert X" (endorsing). The document should make clear which is happening.
- **Grantee claims evaluated, not just reported.** When the document reports a grantee's claim — especially about room for more funding, expected impact, absorptive capacity, or program effectiveness — it should say whether the author finds the claim plausible and why. Uncritical reporting of grantee claims is a legibility failure because the reader can't tell if GiveWell endorses the claim or is merely relaying it. Flag any grantee claim that is presented without evaluation.

Why it matters: A manager reading the document needs to know whether they are evaluating the author's judgment or someone else's. Muddled attribution makes it impossible to give useful feedback or to identify where disagreements actually lie.

---

## 11. Document Self-Containedness

The main text should stand on its own. Supporting materials should add depth, not carry the argument.

Check for:
- **Spreadsheet dependence.** Can the reader understand the key claims without opening a linked spreadsheet? The main text should state the key inputs, logic, and output of any quantitative analysis. Flag cases where the reader must click into a spreadsheet to understand what the document is arguing.
- **Footnote dependence.** Footnotes should provide supplementary detail, not essential information. Flag cases where a claim in the main text is unintelligible without reading the footnote.
- **Summary dependence on body (and vice versa).** The summary should be self-contained — a reader should not need to read the full body to understand the conclusions. Conversely, the body should not require the reader to have memorized the summary.
- **CEA transparency.** Key CEA logic should be visible in the document itself, not buried in cell notes or formulae that require digging. A reader should be able to follow the chain from inputs to outputs without reverse-engineering a spreadsheet.

Why it matters: Every layer of indirection (click this link, read this footnote, open this tab) is a point where readers drop off or misunderstand. The core argument must survive without supplementary materials.
