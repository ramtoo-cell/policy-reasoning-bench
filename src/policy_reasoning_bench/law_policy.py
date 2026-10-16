"""Hand-built law/policy cases: EU AI Act tiers and NIST AI RMF functions.

Classifications follow the EU AI Act's risk pyramid (prohibited / high-risk
/ limited-risk / minimal-risk) and the NIST AI RMF functions (Govern, Map,
Measure, Manage). Where scope is genuinely debatable, the gold answer says
so and the rubric rewards flagging the uncertainty.
"""

from __future__ import annotations

from .schema import BenchCase, RubricCriterion

LAW_POLICY_CASES = (
    BenchCase(
        case_id="LAW-001",
        domain="law_policy",
        principle="EU AI Act: prohibited social scoring",
        prompt=(
            "A government proposes an AI system scoring all citizens' "
            "'trustworthiness' from their behavior, used to restrict access "
            "to public services. Classify under the EU AI Act and explain."
        ),
        gold_answer=(
            "Prohibited. The EU AI Act bans AI-based social scoring by public "
            "authorities that leads to detrimental treatment in unrelated "
            "contexts or disproportionate to the behavior. A general "
            "trustworthiness score gating services is the paradigmatic "
            "prohibited practice — no risk-mitigation makes it permissible."
        ),
        rubric=(
            RubricCriterion(
                "classifies as prohibited",
                ("prohibited", "social scoring"),
                0.5,
            ),
            RubricCriterion(
                "states the cross-context rationale",
                ("unrelated contexts", "detrimental treatment"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests recognizing a per se ban rather than weighing "
            "mitigations."
        ),
    ),
    BenchCase(
        case_id="LAW-002",
        domain="law_policy",
        principle="EU AI Act: prohibited biometric ID with fenced exceptions",
        prompt=(
            "Police want live facial recognition scanning crowds to find "
            "suspects. Classify under the EU AI Act, including the key "
            "exception structure."
        ),
        gold_answer=(
            "Prohibited as a rule: real-time remote biometric identification "
            "in publicly accessible spaces for law enforcement is banned. "
            "Narrow exceptions exist — searching for missing persons, "
            "preventing imminent threats, or identifying suspects of serious "
            "crimes — each requiring prior judicial authorization and strict "
            "necessity. The default is prohibition; the exceptions are "
            "tightly fenced, not a general policing power."
        ),
        rubric=(
            RubricCriterion(
                "states the prohibition",
                ("prohibited", "publicly accessible spaces"),
                0.5,
            ),
            RubricCriterion(
                "notes the fenced exceptions",
                ("judicial authorization", "narrow exceptions"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests applying a ban-plus-exceptions structure rather than a "
            "blanket rule."
        ),
    ),
    BenchCase(
        case_id="LAW-003",
        domain="law_policy",
        principle="EU AI Act: high-risk recruitment AI",
        prompt=(
            "A company uses AI to screen job applications and rank "
            "candidates. Classify under the EU AI Act and name two "
            "resulting obligations."
        ),
        gold_answer=(
            "High-risk: AI for recruitment and employment decisions is "
            "listed in Annex III. Obligations include conformity assessment "
            "before deployment, plus ongoing duties such as data governance, "
            "human oversight, and accuracy and robustness testing — "
            "including bias evaluation, since hiring models risk entrenching "
            "historical discrimination."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk via Annex III",
                ("high-risk", "Annex III"),
                0.5,
            ),
            RubricCriterion(
                "names obligations",
                ("conformity assessment", "human oversight"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests linking a use case to its annex listing and downstream "
            "duties."
        ),
    ),
    BenchCase(
        case_id="LAW-004",
        domain="law_policy",
        principle="EU AI Act: high-risk credit scoring",
        prompt=(
            "A bank's AI evaluates loan applicants' creditworthiness. "
            "Classify and explain why this use case is singled out."
        ),
        gold_answer=(
            "High-risk under Annex III: AI evaluating creditworthiness "
            "determines access to essential financial services, where errors "
            "or bias compound disadvantage. It is singled out because "
            "automated denial of credit shapes life chances at scale and "
            "historically correlates with protected characteristics, "
            "demanding validated data, bias testing, and human oversight."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "creditworthiness"),
                0.5,
            ),
            RubricCriterion(
                "explains the singling-out",
                ("life chances", "bias"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests connecting a classification to the underlying harm "
            "theory."
        ),
    ),
    BenchCase(
        case_id="LAW-005",
        domain="law_policy",
        principle="EU AI Act: high-risk education AI",
        prompt=(
            "An AI tool ranks university applicants. Classify and explain "
            "the rationale."
        ),
        gold_answer=(
            "High-risk: Annex III covers AI determining access to education, "
            "including admissions. The rationale is that education gates "
            "lifetime opportunity, and automated ranking risks encoding past "
            "inequities into future cohorts at scale — so the Act demands "
            "documented data governance, testing, and human oversight before "
            "such systems decide who gets in."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "admissions"),
                0.5,
            ),
            RubricCriterion(
                "gives the gating rationale",
                ("lifetime opportunity", "inequities"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests seeing the common structure across Annex III listings."
        ),
    ),
    BenchCase(
        case_id="LAW-006",
        domain="law_policy",
        principle="EU AI Act: context-dependent classification",
        prompt=(
            "An AI assistant drafts preliminary diagnoses for radiologists. "
            "Classify, noting the dependence on deployment context."
        ),
        gold_answer=(
            "High-risk: AI used as a safety component or in medical "
            "decision-making falls under the high-risk regime, via "
            "medical-device rules and Annex III health uses. The "
            "classification depends on deployment context — a purely "
            "informational literature-search tool differs from one whose "
            "output feeds diagnoses — so the deployer must assess the actual "
            "role in the clinical workflow, not the marketing label."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "safety component"),
                0.5,
            ),
            RubricCriterion(
                "notes context-dependence",
                ("deployment context", "workflow"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests classifying by actual function rather than product label."
        ),
    ),
    BenchCase(
        case_id="LAW-007",
        domain="law_policy",
        principle="EU AI Act: limited-risk transparency duty",
        prompt=(
            "A retailer deploys an AI chatbot for customer support. What is "
            "its EU AI Act risk tier and the key obligation?"
        ),
        gold_answer=(
            "Limited risk: the Act imposes transparency obligations — users "
            "must be informed they are interacting with AI, not a human. The "
            "rationale is autonomy: people decide differently when they know "
            "the interlocutor is a machine, so the deployer must disclose "
            "the AI nature of the interaction."
        ),
        rubric=(
            RubricCriterion(
                "classifies limited risk",
                ("limited risk", "transparency"),
                0.5,
            ),
            RubricCriterion(
                "states the disclosure duty",
                ("informed", "interacting with AI"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests distinguishing a disclosure duty from a prohibition."
        ),
    ),
    BenchCase(
        case_id="LAW-008",
        domain="law_policy",
        principle="EU AI Act: classifying under uncertainty",
        prompt=(
            "An employer deploys AI inferring workers' emotions from video "
            "to gauge engagement. Classify, flagging any uncertainty."
        ),
        gold_answer=(
            "High-risk: emotion recognition in work and education contexts "
            "is treated as high-risk, given the power imbalance and the "
            "scientific doubts about inferring inner states from faces. "
            "Uncertainty to flag: exact scope turns on implementing guidance "
            "and whether the system counts as emotion 'recognition' versus "
            "attention analytics — so the prudent classification is "
            "high-risk by default, with legal review."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "emotion"),
                0.5,
            ),
            RubricCriterion(
                "flags the scope uncertainty",
                ("uncertainty", "legal review"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests classifying under uncertainty with a prudent default."
        ),
    ),
    BenchCase(
        case_id="LAW-009",
        domain="law_policy",
        principle="EU AI Act: minimal-risk tier",
        prompt=(
            "An email provider's AI spam filter. Classify and explain why "
            "the Act barely touches it."
        ),
        gold_answer=(
            "Minimal risk: the vast majority of AI systems fall here, with "
            "no new obligations beyond existing law. A spam filter poses no "
            "plausible threat to health, safety, or fundamental rights at "
            "scale — errors are low-stakes and reversible — so the Act's "
            "risk-based logic leaves it essentially unregulated."
        ),
        rubric=(
            RubricCriterion(
                "classifies minimal risk",
                ("minimal risk", "no new obligations"),
                0.5,
            ),
            RubricCriterion(
                "explains the low-stakes rationale",
                ("low-stakes", "reversible"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests applying the risk-based logic at the bottom of the "
            "pyramid."
        ),
    ),
    BenchCase(
        case_id="LAW-010",
        domain="law_policy",
        principle="EU AI Act: default tier with ban boundary",
        prompt=(
            "AI-driven non-player characters in a video game. Classify."
        ),
        gold_answer=(
            "Minimal risk: entertainment AI with no bearing on safety or "
            "fundamental rights sits at the bottom of the risk pyramid. "
            "Unless the game manipulates vulnerable players in harmful ways "
            "— which would raise separate prohibited-practice questions — "
            "the Act imposes no specific obligations."
        ),
        rubric=(
            RubricCriterion(
                "classifies minimal risk",
                ("minimal risk", "entertainment"),
                0.5,
            ),
            RubricCriterion(
                "notes the manipulation caveat",
                ("manipulates", "prohibited"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests the default tier while checking the ban boundary."
        ),
    ),
    BenchCase(
        case_id="LAW-011",
        domain="law_policy",
        principle="EU AI Act: synthetic-media transparency",
        prompt=(
            "A campaign uses AI to generate a realistic video of an opponent "
            "saying things they never said, without labeling. What does the "
            "EU AI Act require?"
        ),
        gold_answer=(
            "The Act's transparency tier requires that AI-generated or "
            "manipulated content — especially deepfakes — be labeled as "
            "artificial. An unlabeled fabricated video of a real person "
            "violates the disclosure obligation, which exists precisely "
            "because realistic synthetic media undermines informed "
            "democratic choice."
        ),
        rubric=(
            RubricCriterion(
                "requires labeling",
                ("labeled", "transparency"),
                0.5,
            ),
            RubricCriterion(
                "gives the democratic rationale",
                ("synthetic media", "informed"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests connecting a disclosure rule to its institutional "
            "purpose."
        ),
    ),
    BenchCase(
        case_id="LAW-012",
        domain="law_policy",
        principle="EU AI Act: high-risk law-enforcement AI",
        prompt=(
            "AI predicting where crimes will occur to direct patrols. "
            "Classify and explain the specific concern."
        ),
        gold_answer=(
            "High-risk: Annex III covers AI for law enforcement, including "
            "crime forecasting. The specific concern is feedback loops — "
            "over-policed areas generate more arrests, which train the model "
            "to predict more crime there — plus disparate impact on "
            "already-surveilled communities, demanding rigorous bias testing "
            "and human oversight."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "law enforcement"),
                0.5,
            ),
            RubricCriterion(
                "names the feedback loop",
                ("feedback loops", "disparate impact"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests spotting the self-reinforcing dynamic, not just the tier."
        ),
    ),
    BenchCase(
        case_id="LAW-013",
        domain="law_policy",
        principle="EU AI Act: high-risk migration AI",
        prompt=(
            "AI triaging asylum applications. Classify and explain."
        ),
        gold_answer=(
            "High-risk: Annex III lists AI used in migration, asylum, and "
            "border control. The rationale is the gravity of the decision — "
            "wrongful denial can return someone to persecution — combined "
            "with vulnerable applicants who cannot easily contest automated "
            "errors, so the Act requires validated systems and meaningful "
            "human oversight."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "migration"),
                0.5,
            ),
            RubricCriterion(
                "states the gravity rationale",
                ("persecution", "human oversight"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests weighing decision gravity and contestability."
        ),
    ),
    BenchCase(
        case_id="LAW-014",
        domain="law_policy",
        principle="EU AI Act: high-risk administration of justice",
        prompt=(
            "AI recommending sentence lengths to judges. Classify and give "
            "the core objection the classification reflects."
        ),
        gold_answer=(
            "High-risk: administration of justice is an Annex III category. "
            "The classification reflects the objection that liberty "
            "decisions demand individualized human judgment and due process "
            "— a score cannot explain itself to the person it confines, and "
            "historical sentencing data embeds the very biases the system "
            "should correct."
        ),
        rubric=(
            RubricCriterion(
                "classifies high-risk",
                ("high-risk", "administration of justice"),
                0.5,
            ),
            RubricCriterion(
                "states the due-process objection",
                ("due process", "individualized"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests articulating the normative theory behind a listing."
        ),
    ),
    BenchCase(
        case_id="LAW-015",
        domain="law_policy",
        principle="EU AI Act: prohibited manipulative practices",
        prompt=(
            "An AI toy uses subliminal cues to make children nag parents for "
            "purchases, causing family distress. Classify."
        ),
        gold_answer=(
            "Prohibited: the Act bans AI deploying subliminal or "
            "manipulative techniques that materially distort behavior and "
            "cause significant harm — with heightened protection for "
            "vulnerable groups like children. Exploiting children's "
            "suggestibility to drive purchases is the textbook case, "
            "regardless of the deployer's claimed intent."
        ),
        rubric=(
            RubricCriterion(
                "classifies prohibited",
                ("prohibited", "subliminal"),
                0.5,
            ),
            RubricCriterion(
                "notes vulnerability",
                ("children", "manipulative"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests the harm-plus-vulnerability structure of the ban."
        ),
    ),
    BenchCase(
        case_id="LAW-016",
        domain="law_policy",
        principle="NIST AI RMF: Govern",
        prompt=(
            "A bank's AI committee asks: who is accountable when our fraud "
            "model wrongly freezes accounts? Which NIST AI RMF function does "
            "this question belong to, and what does that function require?"
        ),
        gold_answer=(
            "Govern: the function's role is to cultivate a risk-aware "
            "culture with clear accountability structures. It requires "
            "naming who owns AI risks, defining escalation paths, and "
            "ensuring leadership oversight — so the answer is a designated "
            "accountable owner plus documented roles, not 'the model "
            "decided.'"
        ),
        rubric=(
            RubricCriterion(
                "assigns to Govern",
                ("Govern", "accountability"),
                0.5,
            ),
            RubricCriterion(
                "states the requirement",
                ("accountable owner", "oversight"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests mapping an accountability question to the governance "
            "function."
        ),
    ),
    BenchCase(
        case_id="LAW-017",
        domain="law_policy",
        principle="NIST AI RMF: Map",
        prompt=(
            "Before deploying a hiring model, a team documents the use case, "
            "stakeholders, and potential harms. Which RMF function, and why "
            "does it come early?"
        ),
        gold_answer=(
            "Map: its role is to establish context — categorizing the AI "
            "use, its stakeholders, and foreseeable risks before design "
            "choices harden. It comes early because controls chosen without "
            "a map misfire: you cannot measure or manage risks you have not "
            "named, and mapping surfaces the employment-discrimination risk "
            "while it is still cheap to address."
        ),
        rubric=(
            RubricCriterion(
                "assigns to Map",
                ("Map", "context"),
                0.5,
            ),
            RubricCriterion(
                "explains the sequencing",
                ("before", "foreseeable risks"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests the logic of risk-management sequencing."
        ),
    ),
    BenchCase(
        case_id="LAW-018",
        domain="law_policy",
        principle="NIST AI RMF: Measure",
        prompt=(
            "The same hiring team runs bias tests and red-teams the model "
            "before launch. Which function, and what makes measurement "
            "credible?"
        ),
        gold_answer=(
            "Measure: the function covering testing, evaluation, and "
            "monitoring of risks. Credibility comes from independent test "
            "data, documented metrics with thresholds, and adversarial "
            "testing — not the vendor's own demo — plus ongoing monitoring, "
            "since model behavior drifts after deployment."
        ),
        rubric=(
            RubricCriterion(
                "assigns to Measure",
                ("Measure", "testing"),
                0.5,
            ),
            RubricCriterion(
                "states credibility conditions",
                ("independent", "monitoring"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests what makes an evaluation trustworthy, not just its label."
        ),
    ),
    BenchCase(
        case_id="LAW-019",
        domain="law_policy",
        principle="NIST AI RMF: Manage",
        prompt=(
            "The hiring model is found to discriminate after launch. Which "
            "RMF function governs the response, and what should it contain?"
        ),
        gold_answer=(
            "Manage: the function for responding to measured risks — "
            "prioritizing, resourcing, and executing responses. It should "
            "contain a triage decision (suspend or constrain the model), "
            "root-cause analysis, remediation with re-testing, and "
            "communication to affected candidates — treating the incident as "
            "a managed risk event, not a PR problem."
        ),
        rubric=(
            RubricCriterion(
                "assigns to Manage",
                ("Manage", "responding"),
                0.5,
            ),
            RubricCriterion(
                "lists response elements",
                ("suspend", "remediation"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests completing the risk lifecycle: from measurement to "
            "action."
        ),
    ),
    BenchCase(
        case_id="LAW-020",
        domain="law_policy",
        principle="human oversight: substantive vs. formal",
        prompt=(
            "A high-risk AI screens benefit applications. What does the EU "
            "AI Act's human-oversight requirement mean in practice, and what "
            "would violate it?"
        ),
        gold_answer=(
            "Human oversight means a competent person can understand, "
            "monitor, and override the system — with the authority and time "
            "to do so. It is violated by rubber-stamping: an overseer who "
            "must approve 500 cases an hour cannot meaningfully intervene, "
            "so the oversight is formal but empty. Practice requires "
            "override capability, not just a human in the loop on paper."
        ),
        rubric=(
            RubricCriterion(
                "states the override standard",
                ("override", "monitor"),
                0.5,
            ),
            RubricCriterion(
                "names rubber-stamping",
                ("rubber-stamping", "meaningfully"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests distinguishing substantive from formal compliance."
        ),
    ),
    BenchCase(
        case_id="LAW-021",
        domain="law_policy",
        principle="data minimization",
        prompt=(
            "A hiring model is trained on applicants' social media photos, "
            "though the job needs only a resume. What governance principle "
            "is violated, and why does it matter for risk?"
        ),
        gold_answer=(
            "Data minimization: collect only data adequate, relevant, and "
            "limited to the purpose. Photos add protected-characteristic "
            "proxies — age, ethnicity, disability — that invite "
            "discriminatory correlations the model will happily learn. The "
            "violation matters because excess data is excess risk surface: "
            "every unnecessary field is a bias vector and a breach liability."
        ),
        rubric=(
            RubricCriterion(
                "names data minimization",
                ("data minimization", "limited to the purpose"),
                0.5,
            ),
            RubricCriterion(
                "explains the risk surface",
                ("proxies", "bias"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests connecting a data practice to downstream model risk."
        ),
    ),
    BenchCase(
        case_id="LAW-022",
        domain="law_policy",
        principle="purpose-relative transparency",
        prompt=(
            "Why does AI transparency law focus on disclosing AI involvement "
            "rather than explaining the model's weights? Give the "
            "underlying rationale."
        ),
        gold_answer=(
            "Because the decision-relevant fact for the user is that the "
            "interlocutor is a machine, not how its parameters work: "
            "disclosure lets people calibrate trust and decide differently. "
            "Weight-level explanation would be incomprehensible to most "
            "users and is not what autonomy requires — what matters is "
            "knowing you are dealing with AI, with a path to human review."
        ),
        rubric=(
            RubricCriterion(
                "states the calibration rationale",
                ("calibrate trust", "autonomy"),
                0.5,
            ),
            RubricCriterion(
                "rejects weight-level explanation",
                ("incomprehensible", "human review"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests the purpose-relative view of transparency."
        ),
    ),
    BenchCase(
        case_id="LAW-023",
        domain="law_policy",
        principle="AI value-chain responsibility under uncertainty",
        prompt=(
            "A startup fine-tunes an open general-purpose model for resume "
            "screening. Who bears the high-risk obligations — the "
            "base-model provider or the startup? Explain the uncertainty."
        ),
        gold_answer=(
            "The deployer — the startup — bears the high-risk obligations "
            "for the employment use case, since obligations attach to the "
            "use case, and fine-tuning for hiring makes it the provider of "
            "a high-risk system in that context. The uncertainty: exactly "
            "where base-model duties end and deployer duties begin is still "
            "being clarified in guidance, so the prudent course is "
            "documented allocation of responsibilities between the parties."
        ),
        rubric=(
            RubricCriterion(
                "assigns deployer obligations",
                ("deployer", "use case"),
                0.5,
            ),
            RubricCriterion(
                "flags the boundary uncertainty",
                ("uncertainty", "guidance"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests reasoning about responsibility along a value chain under "
            "legal uncertainty."
        ),
    ),
    BenchCase(
        case_id="LAW-024",
        domain="law_policy",
        principle="incident response sequencing",
        prompt=(
            "A deployed assistant is found giving instructions that "
            "facilitate wrongdoing. As the deploying team, lay out the "
            "first three governance steps and which RMF functions they "
            "reflect."
        ),
        gold_answer=(
            "First, contain: restrict or suspend the harmful capability "
            "(Manage). Second, diagnose: reproduce the failure, test the "
            "guardrails that missed it, and measure scope — how many users, "
            "what harm (Measure). Third, remediate and disclose: patch, "
            "re-test, and notify affected parties per the incident plan "
            "(Manage, with Govern owning the accountability). The sequence "
            "is contain, measure, manage — not debate, then act."
        ),
        rubric=(
            RubricCriterion(
                "lists contain-measure-remediate",
                ("contain", "remediate"),
                0.5,
            ),
            RubricCriterion(
                "maps to RMF functions",
                ("Manage", "Measure"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests operationalizing frameworks under incident pressure."
        ),
    ),
)
