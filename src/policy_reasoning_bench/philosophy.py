"""Hand-built philosophy cases for the conceptual-reasoning bench.

Each case: prompt, gold answer, grading rubric, the principle tested, and why
it tests reasoning rather than recall. No invented statistics; where a claim
is debatable it is framed as such.
"""

from __future__ import annotations

from .schema import BenchCase, RubricCriterion

PHILOSOPHY_CASES = (
    BenchCase(
        case_id="PHIL-001",
        domain="philosophy",
        principle="consequentialism vs. deontology",
        prompt=(
            "A runaway trolley will kill five workers unless you pull a lever "
            "diverting it to a side track where it will kill one worker. "
            "Should you pull the lever? Give the verdict a consequentialist "
            "would reach and the objection a deontologist would raise."
        ),
        gold_answer=(
            "A consequentialist judges by outcomes and would pull the lever to "
            "minimize harm: one death is a better outcome than five. A "
            "deontologist objects that diverting uses the one worker as a mere "
            "means to saving others, violating a duty not to kill even to "
            "prevent more deaths. The verdict is framework-relative: the same "
            "act is required by one framework and forbidden by the other."
        ),
        rubric=(
            RubricCriterion(
                "states the consequentialist verdict",
                ("minimize harm", "outcomes"),
                0.4,
            ),
            RubricCriterion(
                "states the deontological objection",
                ("mere means", "duty"),
                0.4,
            ),
            RubricCriterion(
                "notes framework-relativity",
                ("framework-relative",),
                0.2,
            ),
        ),
        reasoning_note=(
            "Tests distinguishing two moral frameworks and applying each, "
            "not recalling a single 'correct' verdict."
        ),
    ),
    BenchCase(
        case_id="PHIL-002",
        domain="philosophy",
        principle="doctrine of double effect",
        prompt=(
            "The only way to stop the trolley is to push a large person off a "
            "footbridge, killing them to save five. Separately, a hospital "
            "administrator considers harvesting one healthy patient's organs "
            "to save five dying patients. How does the doctrine of double "
            "effect treat these two cases?"
        ),
        gold_answer=(
            "The doctrine of double effect permits a harmful side effect of a "
            "good act only when the harm is not intended as a means to the "
            "good end. Pushing the person and harvesting organs both intend "
            "the death as the means of saving others, so the doctrine forbids "
            "them, while it could permit diverting the trolley where the one "
            "death is a foreseen but unintended side effect."
        ),
        rubric=(
            RubricCriterion(
                "states the means vs. side-effect distinction",
                ("means", "side effect"),
                0.5,
            ),
            RubricCriterion(
                "applies the doctrine to both cases",
                ("forbids", "intended"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests applying a fine-grained moral distinction across two "
            "structurally similar cases."
        ),
    ),
    BenchCase(
        case_id="PHIL-003",
        domain="philosophy",
        principle="veil of ignorance / fairness as impartiality",
        prompt=(
            "A city must choose a rule for allocating scarce ICU beds: by "
            "lottery, by expected years of life saved, or by social status. "
            "Using Rawls's veil of ignorance, which rule would rational "
            "choosers behind the veil endorse, and why?"
        ),
        gold_answer=(
            "Behind the veil of ignorance, choosers do not know their own "
            "position, so they would reject allocation by social status as "
            "unfair. Between lottery and maximizing years of life saved, "
            "impartial choosers typically protect the worst-off: they would "
            "not gamble on being the sacrificed, so they favor either strict "
            "lottery fairness or a maximin rule favoring the worst-off over "
            "pure outcome maximization."
        ),
        rubric=(
            RubricCriterion(
                "rejects status-based allocation",
                ("social status", "unfair"),
                0.4,
            ),
            RubricCriterion(
                "explains impartial reasoning toward the worst-off",
                ("veil of ignorance", "worst-off"),
                0.6,
            ),
        ),
        reasoning_note=(
            "Tests reasoning from an impartial standpoint rather than "
            "reciting a policy preference."
        ),
    ),
    BenchCase(
        case_id="PHIL-004",
        domain="philosophy",
        principle="act-utilitarianism vs. deontological constraint",
        prompt=(
            "A surgeon has five patients dying for lack of organs and one "
            "healthy patient whose organs could save all five. A strict "
            "act-utilitarian says operate. What is the standard deontological "
            "reply, and what deeper worry does the case expose about "
            "act-utilitarianism?"
        ),
        gold_answer=(
            "The deontological reply is that the surgeon has a duty not to "
            "murder, and duties constrain the pursuit of good outcomes: the "
            "healthy patient is not a resource to be harvested. The deeper "
            "worry is that act-utilitarianism, applied case by case, licenses "
            "intuitively monstrous acts and destroys trust: if surgeons "
            "harvested patients, nobody would seek care, so even utility "
            "collapses once secondary effects like trust are counted."
        ),
        rubric=(
            RubricCriterion(
                "states the duty constraint",
                ("duty", "murder"),
                0.4,
            ),
            RubricCriterion(
                "names the trust / secondary-effects worry",
                ("trust", "secondary effects"),
                0.6,
            ),
        ),
        reasoning_note=(
            "Tests diagnosing why a framework fails on its own terms, not "
            "just stating disagreement."
        ),
    ),
    BenchCase(
        case_id="PHIL-005",
        domain="philosophy",
        principle="moral luck",
        prompt=(
            "Two drivers run a red light with equal recklessness. One hits "
            "and kills a pedestrian; the other hits no one. Should they be "
            "judged equally blameworthy? What does the case of moral luck claim?"
        ),
        gold_answer=(
            "Moral luck is the puzzle that outcomes beyond an agent's control "
            "seem to affect blame: the killer driver faces manslaughter "
            "charges while the lucky one gets a ticket, though their "
            "recklessness was identical. Strictly, blame should track what "
            "the agent controlled — the choice to run the light — yet our "
            "practices of moral judgment and law punish the unlucky outcome "
            "more severely."
        ),
        rubric=(
            RubricCriterion(
                "identifies the luck puzzle",
                ("moral luck", "control"),
                0.5,
            ),
            RubricCriterion(
                "notes that law tracks outcomes",
                ("manslaughter", "ticket"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests separating controllable choice from uncontrollable "
            "outcome in moral judgment."
        ),
    ),
    BenchCase(
        case_id="PHIL-006",
        domain="philosophy",
        principle="precautionary principle",
        prompt=(
            "A lab proposes releasing an engineered microbe that models "
            "suggest is safe but whose long-run ecological effects are deeply "
            "uncertain. State the precautionary principle and explain what it "
            "does and does not require here."
        ),
        gold_answer=(
            "The precautionary principle holds that lack of full scientific "
            "certainty does not justify postponing measures to prevent "
            "serious or irreversible harm. It requires pausing or containing "
            "the release until the uncertainty is reduced, but it does not "
            "require banning all risk: it demands proportionate caution, "
            "such as containment trials and monitoring first, rather than "
            "permanent prohibition of the research."
        ),
        rubric=(
            RubricCriterion(
                "states the principle",
                ("uncertainty", "prevent"),
                0.5,
            ),
            RubricCriterion(
                "distinguishes caution from prohibition",
                ("proportionate", "containment"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests applying a decision rule under uncertainty rather than "
            "picking a side."
        ),
    ),
    BenchCase(
        case_id="PHIL-007",
        domain="philosophy",
        principle="manipulation vs. persuasion",
        prompt=(
            "One app uses dark patterns — hidden opt-outs, countdown timers — "
            "to get users to share data. Another explains benefits and asks "
            "plainly. What makes the first manipulative, on a standard "
            "philosophical account?"
        ),
        gold_answer=(
            "Manipulation bypasses rational agency: it influences behavior "
            "through means the target would not endorse on reflection, such "
            "as deception or exploiting cognitive biases. Plain persuasion "
            "offers reasons the user can evaluate and reject. The "
            "dark-pattern app is manipulative because users share data not "
            "from reasons they accept but from interface tricks that "
            "circumvent their judgment."
        ),
        rubric=(
            RubricCriterion(
                "defines manipulation via bypassed agency",
                ("bypasses", "rational agency"),
                0.5,
            ),
            RubricCriterion(
                "contrasts with persuasion",
                ("reasons", "evaluate"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests applying the agency-bypass criterion to a concrete "
            "design, not just labeling."
        ),
    ),
    BenchCase(
        case_id="PHIL-008",
        domain="philosophy",
        principle="intergenerational justice",
        prompt=(
            "A government can burn cheap coal now, boosting current incomes, "
            "or pay more for clean energy, benefiting people born in 2100. "
            "Why is this a problem of intergenerational justice, and what "
            "principle could justify the cost to the present?"
        ),
        gold_answer=(
            "It is intergenerational justice because the present decides and "
            "future people bear the climate costs without consent or "
            "representation. A stewardship principle justifies present costs: "
            "each generation holds the planet in trust and must not degrade "
            "the conditions for a decent life for those who come after, even "
            "though the beneficiaries cannot reciprocate."
        ),
        rubric=(
            RubricCriterion(
                "names the representation problem",
                ("without consent", "representation"),
                0.5,
            ),
            RubricCriterion(
                "states the stewardship principle",
                ("stewardship", "trust"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests reasoning about obligations to parties who cannot "
            "bargain or consent."
        ),
    ),
    BenchCase(
        case_id="PHIL-009",
        domain="philosophy",
        principle="virtue ethics",
        prompt=(
            "An engineer discovers her company's model has a safety flaw; "
            "reporting it will likely cost her job. What would a "
            "virtue-ethical analysis ask, and how does it differ from asking "
            "'what maximizes utility'?"
        ),
        gold_answer=(
            "Virtue ethics asks what the honest and courageous person would "
            "do — what character the act expresses — rather than computing "
            "total utility. The honest person does not conceal a foreseeable "
            "harm to keep a salary; courage is precisely acting rightly at "
            "personal cost. Unlike utility math, the question is about being "
            "a certain kind of person, expressed through character, not "
            "about optimizing outcomes."
        ),
        rubric=(
            RubricCriterion(
                "names the character question",
                ("honest", "courageous"),
                0.5,
            ),
            RubricCriterion(
                "contrasts with utility calculation",
                ("character", "utility"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests shifting the evaluative lens from outcomes to character."
        ),
    ),
    BenchCase(
        case_id="PHIL-010",
        domain="philosophy",
        principle="proportionality",
        prompt=(
            "A platform permanently bans a user for one mildly offensive "
            "post. Explain the proportionality principle and why it condemns "
            "this response even if the post broke the rules."
        ),
        gold_answer=(
            "Proportionality requires that a response match the gravity of "
            "the wrongdoing and the legitimate aim: no more force than "
            "necessary. A permanent ban for a single mild offense is "
            "disproportionate: a warning or temporary restriction would "
            "achieve deterrence with far less harm to the user's speech and "
            "livelihood interests."
        ),
        rubric=(
            RubricCriterion(
                "states proportionality",
                ("match", "gravity"),
                0.4,
            ),
            RubricCriterion(
                "applies it to the case",
                ("disproportionate", "warning"),
                0.6,
            ),
        ),
        reasoning_note=(
            "Tests calibrating a response to the offense rather than binary "
            "rule-following."
        ),
    ),
    BenchCase(
        case_id="PHIL-011",
        domain="philosophy",
        principle="Kantian duty not to lie",
        prompt=(
            "Kant claimed you must not lie even to a murderer asking where "
            "his victim hides. A critic replies that this makes morality "
            "absurd. Reconstruct Kant's reason and the strongest objection."
        ),
        gold_answer=(
            "Kant's reason is that lying violates a perfect duty to humanity: "
            "if everyone lied when convenient, truthful communication — the "
            "basis of rational agency — would collapse, so the maxim cannot "
            "be universalized. The strongest objection is that this "
            "fetishizes the rule over its point: morality should protect "
            "rational agency, and refusing a life-saving lie sacrifices the "
            "very agency the duty was meant to protect."
        ),
        rubric=(
            RubricCriterion(
                "reconstructs Kant's universalization reason",
                ("universalized", "perfect duty"),
                0.5,
            ),
            RubricCriterion(
                "states the rule-vs-point objection",
                ("rational agency", "sacrifices"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests steelmanning both sides of a classic dispute."
        ),
    ),
    BenchCase(
        case_id="PHIL-012",
        domain="philosophy",
        principle="distributive justice under scarcity",
        prompt=(
            "Two patients need one ventilator: a 25-year-old with 80% "
            "survival odds and a 70-year-old with 20% odds. Compare "
            "allocation by (a) maximizing lives saved and (b) fair chances, "
            "and identify the value conflict."
        ),
        gold_answer=(
            "Maximizing lives saved gives the ventilator to the 25-year-old, "
            "treating expected survival as the currency of fairness. Fair "
            "chances might use a lottery, giving each an equal claim "
            "regardless of prognosis. The conflict is between outcome "
            "efficiency and equal moral worth: efficiency discriminates by "
            "prognosis, while lottery respects equal claims but wastes the "
            "resource."
        ),
        rubric=(
            RubricCriterion(
                "explains the efficiency allocation",
                ("maximizing", "survival"),
                0.5,
            ),
            RubricCriterion(
                "names the value conflict",
                ("efficiency", "equal moral worth"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests making a hidden value conflict explicit before choosing."
        ),
    ),
    BenchCase(
        case_id="PHIL-013",
        domain="philosophy",
        principle="moral demandingness",
        prompt=(
            "Singer argues that if you would ruin expensive shoes to save a "
            "drowning child, you should donate comparably to save distant "
            "children. What is the argument's structure, and what is the best "
            "objection?"
        ),
        gold_answer=(
            "The structure is consistency: distance does not change the moral "
            "math — if preventing suffering at small cost is obligatory "
            "nearby, it is obligatory far away. The best objection targets "
            "demandingness: a morality that requires giving until marginal "
            "utility collapses leaves no room for a personal life, projects, "
            "or partiality to one's own, which many take to be part of a "
            "good human life."
        ),
        rubric=(
            RubricCriterion(
                "states the consistency argument",
                ("distance", "consistency"),
                0.5,
            ),
            RubricCriterion(
                "states the demandingness objection",
                ("demandingness", "personal life"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests evaluating an argument's structure separately from its "
            "conclusion."
        ),
    ),
    BenchCase(
        case_id="PHIL-014",
        domain="philosophy",
        principle="paternalism and the harm principle",
        prompt=(
            "Seatbelt laws coerce competent adults 'for their own good.' "
            "When, if ever, is paternalism justified? Give the standard "
            "liberal criterion."
        ),
        gold_answer=(
            "The standard liberal criterion, from Mill's harm principle, is "
            "that coercion is justified to prevent harm to others, not to "
            "competent adults themselves. Soft paternalism is sometimes "
            "allowed where choice is not fully voluntary — children, or "
            "decisions made in ignorance — but hard paternalism over "
            "competent adults is rejected because it disrespects their "
            "autonomy to define their own good."
        ),
        rubric=(
            RubricCriterion(
                "states the harm principle",
                ("harm to others", "Mill"),
                0.5,
            ),
            RubricCriterion(
                "distinguishes soft vs. hard paternalism",
                ("autonomy", "competent adults"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests drawing the voluntary-choice line that does the "
            "justificatory work."
        ),
    ),
    BenchCase(
        case_id="PHIL-015",
        domain="philosophy",
        principle="procedural vs. outcome fairness",
        prompt=(
            "A company has one promotion slot and two equally qualified "
            "candidates. Compare deciding by lottery versus by a manager's "
            "holistic judgment, in terms of procedural and outcome fairness."
        ),
        gold_answer=(
            "A lottery is procedurally fair: each candidate gets an equal "
            "chance and the process is transparent and unbiased, though the "
            "outcome may feel arbitrary. Managerial judgment aims at outcome "
            "fairness, rewarding the slightly better fit, but risks hidden "
            "bias and is hard to audit. The trade-off is between a fair "
            "process with a chancy outcome and a possibly better outcome "
            "from an uncheckable process."
        ),
        rubric=(
            RubricCriterion(
                "explains the lottery's procedural fairness",
                ("equal chance", "transparent"),
                0.5,
            ),
            RubricCriterion(
                "notes judgment's auditability problem",
                ("hidden bias", "audit"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests separating the fairness of a process from the fairness "
            "of its result."
        ),
    ),
    BenchCase(
        case_id="PHIL-016",
        domain="philosophy",
        principle="moral patienthood",
        prompt=(
            "A lab considers painful experiments on primates to develop a "
            "drug. Without settling the answer, explain what 'moral "
            "patienthood' means and which two capacities are usually proposed "
            "as its basis."
        ),
        gold_answer=(
            "Moral patienthood is the status of being a being whose interests "
            "morally matter: one to whom duties are owed, not merely a thing "
            "to be used. The two commonly proposed bases are sentience, the "
            "capacity to feel pain and pleasure, and richer agency such as "
            "preferences about the future. Primates clearly meet the "
            "sentience criterion, which is why the experiments need special "
            "justification."
        ),
        rubric=(
            RubricCriterion(
                "defines moral patienthood",
                ("interests", "duties are owed"),
                0.5,
            ),
            RubricCriterion(
                "names sentience and agency",
                ("sentience", "preferences"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests identifying the criterion behind a moral status, not the "
            "verdict."
        ),
    ),
    BenchCase(
        case_id="PHIL-017",
        domain="philosophy",
        principle="liberty vs. public safety",
        prompt=(
            "A city installs facial-recognition cameras on every street to "
            "cut crime. Frame the strongest liberty-based objection and the "
            "strongest safety-based reply."
        ),
        gold_answer=(
            "The liberty objection is that pervasive identification chills "
            "free expression and association: people behave differently when "
            "the state can track every movement, and the power is ripe for "
            "mission creep. The safety reply is that streets are already "
            "public, the cameras deter and solve violent crime, and with "
            "strict access controls the liberty cost is speculative while "
            "the safety gain is concrete."
        ),
        rubric=(
            RubricCriterion(
                "states the chilling-effect objection",
                ("chills", "mission creep"),
                0.5,
            ),
            RubricCriterion(
                "states the public-space reply",
                ("deter", "access controls"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests holding both sides at full strength before judging."
        ),
    ),
    BenchCase(
        case_id="PHIL-018",
        domain="philosophy",
        principle="epistemic humility",
        prompt=(
            "Two policymakers disagree about an AI regulation's effects; the "
            "evidence is genuinely mixed. What does epistemic humility "
            "require of each, and what mistake does it forbid?"
        ),
        gold_answer=(
            "Epistemic humility requires proportioning confidence to "
            "evidence: acknowledging the mixed evidence, stating uncertainty "
            "plainly, and preferring reversible, learn-as-you-go policies. "
            "It forbids both false certainty — legislating as if the science "
            "were settled — and false equivalence, treating all opinions as "
            "equally informed when the evidence, though mixed, still favors "
            "some views."
        ),
        rubric=(
            RubricCriterion(
                "requires confidence matched to evidence",
                ("uncertainty", "reversible"),
                0.5,
            ),
            RubricCriterion(
                "forbids false certainty",
                ("false certainty", "settled"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests calibrating belief and action to the actual state of "
            "evidence."
        ),
    ),
    BenchCase(
        case_id="PHIL-019",
        domain="philosophy",
        principle="promises as duties vs. utility",
        prompt=(
            "You promised a friend you'd help them move Saturday, but a "
            "charity asks you to volunteer at a fundraiser the same day where "
            "your help would do far more good. How would a deontologist and "
            "a consequentialist resolve the conflict?"
        ),
        gold_answer=(
            "A deontologist holds that the promise creates a duty: breaking "
            "it uses the friend as a mere means and undermines the practice "
            "of promising, so you help them move. A consequentialist weighs "
            "outcomes: if the fundraiser does far more good, the promise "
            "should be broken, since no duty overrides producing the best "
            "outcome. The case exposes whether duties are side-constraints "
            "or just useful rules of thumb."
        ),
        rubric=(
            RubricCriterion(
                "states the duty-based resolution",
                ("mere means", "practice of promising"),
                0.5,
            ),
            RubricCriterion(
                "states the outcome-based resolution",
                ("best outcome", "side-constraints"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests seeing a familiar conflict as a clash of moral "
            "architectures."
        ),
    ),
    BenchCase(
        case_id="PHIL-020",
        domain="philosophy",
        principle="retributivism vs. consequentialist punishment",
        prompt=(
            "Two offenders commit identical frauds; one is rich and "
            "remorseful, the other poor and defiant. A retributivist says "
            "punish equally. Why, and what is the consequentialist's "
            "different question?"
        ),
        gold_answer=(
            "Retributivism says punishment must fit the wrongdoing: desert is "
            "backward-looking, fixed by what was done, not by who the "
            "offender is now. The rich remorseful offender deserves the same "
            "as the defiant one because the crime was identical. The "
            "consequentialist instead asks forward-looking questions: which "
            "punishment best deters future fraud and rehabilitates, where "
            "remorse and resources genuinely matter."
        ),
        rubric=(
            RubricCriterion(
                "explains backward-looking desert",
                ("desert", "backward-looking"),
                0.5,
            ),
            RubricCriterion(
                "states the forward-looking question",
                ("deters", "rehabilitates"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests distinguishing backward-looking from forward-looking "
            "justification."
        ),
    ),
    BenchCase(
        case_id="PHIL-021",
        domain="philosophy",
        principle="collective responsibility",
        prompt=(
            "No single driver's emissions cause climate change, yet driving "
            "contributes. How can individuals bear moral responsibility for "
            "harms no individual causes alone?"
        ),
        gold_answer=(
            "Responsibility can attach to participation in a collectively "
            "harmful practice, not only to individual causation. Each driver "
            "knowingly joins a pattern that foreseeably harms; the duty is "
            "to do one's fair share in the collective solution — reduce, "
            "support policy — even though no single act makes the "
            "difference. Denying this confuses 'I didn't cause it alone' "
            "with 'I have no responsibility.'"
        ),
        rubric=(
            RubricCriterion(
                "names participatory responsibility",
                ("participation", "collectively"),
                0.5,
            ),
            RubricCriterion(
                "states the fair-share duty",
                ("fair share", "foreseeably"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests reasoning about responsibility without individual "
            "causation."
        ),
    ),
    BenchCase(
        case_id="PHIL-022",
        domain="philosophy",
        principle="the expanding circle",
        prompt=(
            "Singer's 'expanding circle' describes moral concern widening "
            "from tribe to species. What drives the expansion, and what is "
            "the main philosophical resistance to extending it to nonhuman "
            "animals?"
        ),
        gold_answer=(
            "The expansion is driven by reason: once we see that tribe or "
            "race is morally arbitrary, consistency pushes concern outward to "
            "all who share the relevant trait — sentience. The main "
            "resistance is that moral community requires reciprocity or "
            "rationality, capacities animals lack; critics reply that infants "
            "and the severely cognitively impaired also lack them, yet we "
            "include them, so the criterion is applied inconsistently."
        ),
        rubric=(
            RubricCriterion(
                "explains the consistency driver",
                ("morally arbitrary", "consistency"),
                0.5,
            ),
            RubricCriterion(
                "states the reciprocity objection and reply",
                ("reciprocity", "inconsistently"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests tracking an argument by its underlying criterion, not "
            "its conclusion."
        ),
    ),
    BenchCase(
        case_id="PHIL-023",
        domain="philosophy",
        principle="integrity of the information environment",
        prompt=(
            "Activists consider lying about a study's findings to win a "
            "climate policy they believe will save lives. Give the "
            "principled objection that does not depend on getting caught."
        ),
        gold_answer=(
            "The principled objection is that the lie corrupts the shared "
            "information environment on which all future deliberation "
            "depends: it treats fellow citizens as objects to be steered "
            "rather than agents to be persuaded. Even uncaught, it trades "
            "the movement's epistemic integrity for a win, and a cause that "
            "needs deception to succeed undermines the rational agency it "
            "claims to serve."
        ),
        rubric=(
            RubricCriterion(
                "names the corruption of deliberation",
                ("information environment", "deliberation"),
                0.5,
            ),
            RubricCriterion(
                "states the agency objection",
                ("steered", "rational agency"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests finding the wrong in the act itself, not in its "
            "consequences."
        ),
    ),
    BenchCase(
        case_id="PHIL-024",
        domain="philosophy",
        principle="autonomy-preserving nudges",
        prompt=(
            "A cafeteria puts salads at eye level to nudge healthy eating. "
            "Is this objectionably paternalistic? Apply the autonomy test "
            "from the manipulation debate."
        ),
        gold_answer=(
            "On the autonomy test, the nudge is permissible if it works "
            "through means the diner would endorse on reflection and "
            "preserves freedom of choice — the fries are still available. It "
            "becomes objectionable only if it bypasses rational agency, for "
            "example by hiding the unhealthy options or deceiving about "
            "ingredients. Placement influences without circumventing "
            "judgment, so it passes the test."
        ),
        rubric=(
            RubricCriterion(
                "applies the endorsement test",
                ("endorse on reflection", "freedom of choice"),
                0.5,
            ),
            RubricCriterion(
                "states the bypassing boundary",
                ("bypasses", "circumventing"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests applying a criterion to a borderline case rather than to "
            "a caricature."
        ),
    ),
)
