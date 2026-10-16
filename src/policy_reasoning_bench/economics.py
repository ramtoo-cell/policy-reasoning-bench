"""Hand-built economics cases: incentive analysis and mechanism reasoning."""

from __future__ import annotations

from .schema import BenchCase, RubricCriterion

ECONOMICS_CASES = (
    BenchCase(
        case_id="ECON-001",
        domain="economics",
        principle="perverse incentives (cobra effect)",
        prompt=(
            "A colonial government pays a bounty per dead cobra to reduce the "
            "snake population. The cobra population rises. Explain the "
            "mechanism."
        ),
        gold_answer=(
            "The bounty changed the incentive: cobras became a cash crop, so "
            "people bred them for the bounty — the classic perverse "
            "incentive. When the government discovered the breeding and "
            "canceled the program, breeders released their now-worthless "
            "snakes, leaving more cobras than before. The mechanism is that "
            "the reward was tied to the measurable proxy (dead cobras) "
            "rather than the goal (fewer cobras)."
        ),
        rubric=(
            RubricCriterion(
                "explains the breeding response",
                ("perverse incentive", "bred"),
                0.5,
            ),
            RubricCriterion(
                "names the proxy-vs-goal mismatch",
                ("proxy", "goal"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests predicting behavioral response to an incentive, not "
            "recalling the anecdote."
        ),
    ),
    BenchCase(
        case_id="ECON-002",
        domain="economics",
        principle="Goodhart's law",
        prompt=(
            "A call center rewards agents for low average handle time. Call "
            "quality collapses as agents rush or hang up on hard calls. Name "
            "the principle and explain the fix."
        ),
        gold_answer=(
            "This is Goodhart's law: when a measure becomes a target, it "
            "ceases to be a good measure — agents optimized the metric, not "
            "service quality. The fix is to measure what you actually want "
            "(resolution rate, customer satisfaction) with multiple balanced "
            "metrics, and to audit for gaming, since any single metric will "
            "be exploited."
        ),
        rubric=(
            RubricCriterion(
                "names Goodhart's law",
                ("Goodhart", "measure becomes a target"),
                0.5,
            ),
            RubricCriterion(
                "proposes balanced measurement",
                ("resolution rate", "gaming"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests diagnosing metric gaming and designing against it."
        ),
    ),
    BenchCase(
        case_id="ECON-003",
        domain="economics",
        principle="moral hazard",
        prompt=(
            "A government guarantees it will bail out any failing bank. "
            "Predict how banks' risk-taking changes and name the concept."
        ),
        gold_answer=(
            "Banks will take more risk: with losses socialized by the "
            "bailout guarantee and profits kept private, the expected value "
            "of risky bets rises for shareholders — this is moral hazard. "
            "The guarantee severs the link between risk and consequence, so "
            "prudent banks are outcompeted by reckless ones until the system "
            "needs the very bailout that was promised."
        ),
        rubric=(
            RubricCriterion(
                "predicts increased risk-taking",
                ("more risk", "losses socialized"),
                0.5,
            ),
            RubricCriterion(
                "names moral hazard",
                ("moral hazard", "consequence"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests tracing how insurance against failure reshapes ex ante "
            "behavior."
        ),
    ),
    BenchCase(
        case_id="ECON-004",
        domain="economics",
        principle="adverse selection",
        prompt=(
            "An insurer raises premiums after losses. Healthy customers "
            "leave; sick ones stay; losses worsen. Explain the spiral."
        ),
        gold_answer=(
            "This is adverse selection: the insurer cannot perfectly observe "
            "risk, so a uniform price drives away low-risk customers for "
            "whom it is a bad deal, leaving a riskier pool. The death spiral "
            "follows — higher premiums, more exits by the healthy — until "
            "only the highest-risk remain. The fix is risk-based pricing or "
            "mandates that keep the healthy in the pool."
        ),
        rubric=(
            RubricCriterion(
                "explains the exit of low-risk customers",
                ("adverse selection", "low-risk"),
                0.5,
            ),
            RubricCriterion(
                "describes the spiral",
                ("death spiral", "riskier pool"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests modeling how hidden information unravels a market."
        ),
    ),
    BenchCase(
        case_id="ECON-005",
        domain="economics",
        principle="negative externalities",
        prompt=(
            "A factory pollutes a river, harming downstream fishermen, but "
            "pays nothing for the damage. Identify the market failure and "
            "the textbook corrective."
        ),
        gold_answer=(
            "This is a negative externality: the factory's private costs "
            "exclude the social cost imposed on fishermen, so it "
            "overproduces pollution relative to the social optimum. The "
            "textbook corrective is a Pigouvian tax equal to the marginal "
            "external damage, forcing the factory to internalize the cost, "
            "or equivalently a cap-and-trade system for the pollutant."
        ),
        rubric=(
            RubricCriterion(
                "identifies the externality",
                ("negative externality", "social cost"),
                0.5,
            ),
            RubricCriterion(
                "states the Pigouvian remedy",
                ("Pigouvian tax", "internalize"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests mapping a missing price to overproduction and its "
            "corrective."
        ),
    ),
    BenchCase(
        case_id="ECON-006",
        domain="economics",
        principle="tragedy of the commons",
        prompt=(
            "An open-access fishery collapses even though every fisher would "
            "prefer sustainable stocks. Explain why individual rationality "
            "produces collective ruin."
        ),
        gold_answer=(
            "Each fisher gains the full benefit of one more catch but shares "
            "the depletion cost with everyone: the private incentive is to "
            "overfish while the stock lasts. Since no one can be excluded, "
            "restraint by one fisher just leaves more fish for others, so "
            "sustainable behavior is individually irrational. The ruin "
            "follows from open access plus individually rational extraction; "
            "the fixes are property rights, quotas, or enforced norms."
        ),
        rubric=(
            RubricCriterion(
                "explains the private-vs-shared payoff",
                ("full benefit", "shares the depletion cost"),
                0.5,
            ),
            RubricCriterion(
                "states why restraint fails",
                ("open access", "individually irrational"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests deriving collective ruin from individual payoffs."
        ),
    ),
    BenchCase(
        case_id="ECON-007",
        domain="economics",
        principle="public goods and free riding",
        prompt=(
            "A town considers a flood barrier everyone benefits from whether "
            "or not they pay. Why will voluntary contributions underfund it, "
            "and what follows for provision?"
        ),
        gold_answer=(
            "The barrier is non-excludable: once built, non-payers benefit "
            "too, so each resident's rational move is to free ride on "
            "others' payments. Voluntary funding therefore underprovides the "
            "public good. The standard conclusion is that public goods need "
            "collective provision — taxation or binding agreements — because "
            "markets under-supply what cannot be withheld from non-payers."
        ),
        rubric=(
            RubricCriterion(
                "explains free riding",
                ("non-excludable", "free ride"),
                0.5,
            ),
            RubricCriterion(
                "concludes collective provision",
                ("underprovides", "taxation"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests connecting non-excludability to under-provision."
        ),
    ),
    BenchCase(
        case_id="ECON-008",
        domain="economics",
        principle="principal-agent problem",
        prompt=(
            "A firm pays salespeople purely on revenue closed, and reps "
            "start offering unsustainable discounts. Diagnose the problem "
            "and propose a better contract."
        ),
        gold_answer=(
            "This is a principal-agent problem: the firm wants profitable "
            "revenue but can only easily contract on the observable proxy, "
            "revenue, so agents maximize the proxy at the principal's "
            "expense. A better contract ties pay to contribution margin or "
            "multi-year customer value, with clawbacks for churned deals — "
            "aligning the agent's payoff with the principal's true objective."
        ),
        rubric=(
            RubricCriterion(
                "diagnoses proxy misalignment",
                ("principal-agent", "proxy"),
                0.5,
            ),
            RubricCriterion(
                "proposes margin-based pay",
                ("contribution margin", "clawbacks"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests designing incentives from the principal's true objective."
        ),
    ),
    BenchCase(
        case_id="ECON-009",
        domain="economics",
        principle="winner's curse",
        prompt=(
            "In auctions for oil drilling rights with uncertain common "
            "value, winners systematically overpay. Explain the winner's curse."
        ),
        gold_answer=(
            "With a common value — the oil is worth the same to all — each "
            "bidder estimates it with error. The winner is the most "
            "optimistic estimator, so winning itself is bad news: conditional "
            "on winning, the true value is likely below your estimate. "
            "Bidders who ignore this selection effect systematically overpay "
            "— the winner's curse — and rational bidders shade bids below "
            "their estimates."
        ),
        rubric=(
            RubricCriterion(
                "explains the selection effect",
                ("most optimistic", "bad news"),
                0.5,
            ),
            RubricCriterion(
                "states the shading remedy",
                ("shade bids", "overpay"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests reasoning about what winning reveals about one's own "
            "estimate."
        ),
    ),
    BenchCase(
        case_id="ECON-010",
        domain="economics",
        principle="sunk cost fallacy",
        prompt=(
            "A company has spent $50M on a failing project needing $10M more "
            "to finish, while a fresh alternative costs $8M total. The CEO "
            "says 'we can't waste the $50M.' Identify the fallacy and the "
            "correct analysis."
        ),
        gold_answer=(
            "This is the sunk cost fallacy: the $50M is gone regardless, so "
            "it should not enter the decision. The correct analysis compares "
            "only forward-looking costs and benefits — $10M to finish a "
            "failing project versus $8M for the alternative. 'Not wasting' "
            "the past spending is precisely what wastes future money."
        ),
        rubric=(
            RubricCriterion(
                "names the sunk cost fallacy",
                ("sunk cost", "gone regardless"),
                0.5,
            ),
            RubricCriterion(
                "compares forward costs only",
                ("forward-looking", "$10M"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests excluding irrecoverable costs from a decision."
        ),
    ),
    BenchCase(
        case_id="ECON-011",
        domain="economics",
        principle="opportunity cost",
        prompt=(
            "A student considers a $200k MBA program, counting only tuition. "
            "What is she missing, and why does it matter for the decision?"
        ),
        gold_answer=(
            "She is missing the opportunity cost: two years of foregone "
            "salary and career progression, which often exceeds tuition. The "
            "true cost of the MBA is tuition plus what she gives up. "
            "Ignoring opportunity cost systematically biases decisions toward "
            "time-intensive options that look cheap only because the forgone "
            "alternative is invisible."
        ),
        rubric=(
            RubricCriterion(
                "names foregone earnings",
                ("opportunity cost", "foregone salary"),
                0.5,
            ),
            RubricCriterion(
                "explains the bias",
                ("true cost", "invisible"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests pricing the forgone alternative, not just the sticker "
            "price."
        ),
    ),
    BenchCase(
        case_id="ECON-012",
        domain="economics",
        principle="comparative advantage",
        prompt=(
            "A lawyer types 100 wpm and her assistant 60 wpm; the lawyer is "
            "better at both law and typing. Should she do her own typing? "
            "Explain."
        ),
        gold_answer=(
            "No — comparative advantage, not absolute advantage, governs. "
            "Every hour the lawyer spends typing is an hour not billing at "
            "lawyer rates; the assistant's time is cheaper. Even though the "
            "lawyer is absolutely better at typing, she has a comparative "
            "advantage in law, so both gain by specializing and trading tasks."
        ),
        rubric=(
            RubricCriterion(
                "invokes comparative advantage",
                ("comparative advantage", "specializing"),
                0.5,
            ),
            RubricCriterion(
                "explains the lawyer's true cost",
                ("billing", "absolute advantage"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests resisting the absolute-advantage intuition."
        ),
    ),
    BenchCase(
        case_id="ECON-013",
        domain="economics",
        principle="price ceilings",
        prompt=(
            "A city caps rents below market to help tenants. Predict the "
            "medium-run effects on housing supply and quality, and name the "
            "mechanism."
        ),
        gold_answer=(
            "A binding price ceiling creates a shortage: quantity demanded "
            "exceeds quantity supplied at the capped price. Medium-run, "
            "landlords convert units to condos, under-maintain buildings "
            "since they cannot recover costs, and developers build "
            "elsewhere. The mechanism is that the cap suppresses the price "
            "signal that would otherwise draw in supply — helping current "
            "tenants at the cost of future ones."
        ),
        rubric=(
            RubricCriterion(
                "predicts shortage and disinvestment",
                ("shortage", "under-maintain"),
                0.5,
            ),
            RubricCriterion(
                "names the suppressed price signal",
                ("price ceiling", "price signal"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests tracing a price control through supply responses."
        ),
    ),
    BenchCase(
        case_id="ECON-014",
        domain="economics",
        principle="price floors and empirical humility",
        prompt=(
            "A city raises the minimum wage 40% above the market rate. What "
            "does textbook theory predict, and what important caveat must a "
            "careful analyst add?"
        ),
        gold_answer=(
            "Textbook theory predicts a surplus of labor — unemployment — as "
            "employers hire fewer workers at the above-market wage. The "
            "careful caveat is that empirical work finds the effect varies: "
            "in monopsonistic or low-wage labor markets, moderate increases "
            "can raise pay with small employment effects. The honest answer "
            "is that the magnitude is an empirical question, not a theorem."
        ),
        rubric=(
            RubricCriterion(
                "states the surplus prediction",
                ("surplus", "unemployment"),
                0.5,
            ),
            RubricCriterion(
                "adds the empirical caveat",
                ("empirical", "monopsonistic"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests stating a theoretical prediction while flagging its "
            "empirical limits."
        ),
    ),
    BenchCase(
        case_id="ECON-015",
        domain="economics",
        principle="regulatory capture",
        prompt=(
            "A new 'safety' licensing rule for AI models is drafted largely "
            "by the largest incumbents and raises compliance costs sharply. "
            "Explain the regulatory capture concern."
        ),
        gold_answer=(
            "Regulatory capture is when the regulated industry shapes the "
            "rules to serve itself: incumbents can afford the compliance "
            "costs and even welcome them as a moat against startups. The "
            "'safety' framing may be genuine, but the predictable effect is "
            "entrenchment — the rule protects incumbents from competition "
            "more than the public from harm."
        ),
        rubric=(
            RubricCriterion(
                "defines capture",
                ("regulatory capture", "shapes the rules"),
                0.5,
            ),
            RubricCriterion(
                "names the moat effect",
                ("moat", "entrenchment"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests looking past a rule's stated purpose to its competitive "
            "effects."
        ),
    ),
    BenchCase(
        case_id="ECON-016",
        domain="economics",
        principle="rent-seeking",
        prompt=(
            "A taxi company spends millions lobbying to block ride-share apps "
            "rather than improving service. Name the concept and explain the "
            "social cost."
        ),
        gold_answer=(
            "This is rent-seeking: spending resources to capture or protect "
            "artificial rents — here, the medallion monopoly — instead of "
            "creating value. The social cost is twofold: the lobbying itself "
            "is wasted from society's view, and consumers lose the better "
            "service competition would have delivered."
        ),
        rubric=(
            RubricCriterion(
                "names rent-seeking",
                ("rent-seeking", "artificial rents"),
                0.5,
            ),
            RubricCriterion(
                "states the double social cost",
                ("wasted", "consumers lose"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests distinguishing value creation from value capture."
        ),
    ),
    BenchCase(
        case_id="ECON-017",
        domain="economics",
        principle="network effects and tipping",
        prompt=(
            "Two messaging apps compete; app A has slightly more users. Why "
            "might A win the whole market even if B is technically better?"
        ),
        gold_answer=(
            "Messaging has network effects: the app's value to each user "
            "rises with the number of other users. Once A pulls ahead, new "
            "users rationally join the larger network, and the lead "
            "compounds — the market tips. Technical superiority loses "
            "because users buy access to other users, not code quality."
        ),
        rubric=(
            RubricCriterion(
                "explains network effects",
                ("network effects", "rises with"),
                0.5,
            ),
            RubricCriterion(
                "describes tipping",
                ("tips", "compounds"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests seeing adoption as coordination, not just product quality."
        ),
    ),
    BenchCase(
        case_id="ECON-018",
        domain="economics",
        principle="signaling vs. human capital",
        prompt=(
            "Employers pay more for graduates of elite colleges. Is this "
            "because college teaches more (human capital) or because "
            "admission signals pre-existing ability (signaling)? How would "
            "you tell?"
        ),
        gold_answer=(
            "Under human capital theory, the wage premium comes from skills "
            "learned; under signaling, the degree merely certifies ability "
            "employers cannot observe directly. To tell, compare dropouts "
            "admitted to elite schools (signal without the full education) "
            "with graduates of less selective schools — or check whether the "
            "premium persists where the curriculum is irrelevant. The honest "
            "note: both mechanisms operate, and the mix is debated."
        ),
        rubric=(
            RubricCriterion(
                "distinguishes the two theories",
                ("human capital", "signaling"),
                0.5,
            ),
            RubricCriterion(
                "proposes a discriminating test",
                ("dropouts", "irrelevant"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests designing an empirical wedge between two theories."
        ),
    ),
    BenchCase(
        case_id="ECON-019",
        domain="economics",
        principle="incentive-compatible mechanisms",
        prompt=(
            "In a second-price sealed-bid auction, the winner pays the "
            "second-highest bid. Why is bidding your true value a dominant "
            "strategy?"
        ),
        gold_answer=(
            "Your bid only determines whether you win, not what you pay — "
            "you pay the second-highest bid regardless. Bidding above your "
            "value risks winning at a price above what the item is worth to "
            "you; bidding below risks losing an item you could have won "
            "profitably. So truthful bidding is optimal no matter what "
            "others do: the mechanism is incentive-compatible."
        ),
        rubric=(
            RubricCriterion(
                "separates winning from paying",
                ("second-highest", "what you pay"),
                0.5,
            ),
            RubricCriterion(
                "shows deviations hurt",
                ("above your value", "below"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests mechanism-design reasoning: what the rules make optimal."
        ),
    ),
    BenchCase(
        case_id="ECON-020",
        domain="economics",
        principle="Pigouvian pricing and equity",
        prompt=(
            "A city charges drivers a fee to enter downtown at rush hour. "
            "Explain the efficiency logic and the fairness objection."
        ),
        gold_answer=(
            "The efficiency logic internalizes the congestion externality: "
            "each driver imposes delays on others, and the fee makes drivers "
            "face that social cost, so only trips worth more than the fee "
            "occur. The fairness objection is regressivity — the fee burdens "
            "low-income drivers most — which is why serious proposals pair "
            "pricing with transit investment or rebates."
        ),
        rubric=(
            RubricCriterion(
                "explains internalization",
                ("externality", "social cost"),
                0.5,
            ),
            RubricCriterion(
                "states the regressivity objection",
                ("regressivity", "rebates"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests holding efficiency and equity analyses simultaneously."
        ),
    ),
    BenchCase(
        case_id="ECON-021",
        domain="economics",
        principle="moral hazard in banking",
        prompt=(
            "With insured deposits, a bank funds risky loans: depositors "
            "don't monitor, shareholders keep upside. Explain the incentive "
            "chain and the regulatory response it motivates."
        ),
        gold_answer=(
            "Insured depositors have no incentive to monitor risk, removing "
            "market discipline; shareholders capture the upside of risky "
            "bets while the insurer absorbs losses — moral hazard through "
            "the chain. This motivates capital requirements and supervision: "
            "since the market no longer prices the bank's risk, the "
            "regulator must constrain leverage directly."
        ),
        rubric=(
            RubricCriterion(
                "traces the chain",
                ("no incentive to monitor", "absorbs losses"),
                0.5,
            ),
            RubricCriterion(
                "motivates capital requirements",
                ("capital requirements", "market discipline"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests following an incentive through every link of a chain."
        ),
    ),
    BenchCase(
        case_id="ECON-022",
        domain="economics",
        principle="perverse proxies in operations",
        prompt=(
            "A platform bonuses its trust team on number of takedowns. "
            "Over-removal of legitimate speech follows. Diagnose and fix."
        ),
        gold_answer=(
            "Takedown count is a proxy for safety, and the bonus made it the "
            "target — Goodhart's law: the team maximized removals, including "
            "legitimate speech, because accuracy wasn't measured. The fix is "
            "balanced metrics — precision of takedowns via sampled human "
            "review, appeal overturn rates — plus auditing, so the team is "
            "rewarded for correct enforcement, not volume."
        ),
        rubric=(
            RubricCriterion(
                "diagnoses the proxy problem",
                ("proxy", "Goodhart"),
                0.5,
            ),
            RubricCriterion(
                "proposes precision metrics",
                ("precision", "appeal"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests redesigning a metric from the true objective."
        ),
    ),
    BenchCase(
        case_id="ECON-023",
        domain="economics",
        principle="tax/subsidy incidence",
        prompt=(
            "A government subsidizes landlords to 'help renters.' Who "
            "actually benefits? Explain incidence."
        ),
        gold_answer=(
            "Statutory incidence — who receives the check — is not economic "
            "incidence — whose welfare rises. If housing supply is inelastic, "
            "landlords capture the subsidy as higher rents; renters see "
            "little benefit. Economic incidence falls on the less elastic "
            "side of the market, so a renter-targeted voucher or supply "
            "expansion would help renters more than a landlord subsidy."
        ),
        rubric=(
            RubricCriterion(
                "distinguishes statutory vs. economic incidence",
                ("economic incidence", "elastic"),
                0.5,
            ),
            RubricCriterion(
                "predicts landlord capture",
                ("inelastic", "capture"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests looking through the nominal recipient to the economic "
            "beneficiary."
        ),
    ),
    BenchCase(
        case_id="ECON-024",
        domain="economics",
        principle="default effects",
        prompt=(
            "Country A has opt-in organ donation (15% donors); country B "
            "opt-out (90%+). Preferences are similar. Explain, and note the "
            "ethical boundary."
        ),
        gold_answer=(
            "Defaults are sticky: most people never revisit the default, so "
            "opt-out enrollment reflects inertia more than preference — a "
            "pure default effect, not persuasion. The ethical boundary is "
            "transparency and easy exit: the nudge is defensible only if "
            "citizens know the default and opting out is genuinely "
            "frictionless; otherwise it exploits inertia rather than "
            "respecting choice."
        ),
        rubric=(
            RubricCriterion(
                "explains default stickiness",
                ("defaults", "inertia"),
                0.5,
            ),
            RubricCriterion(
                "states the transparency boundary",
                ("frictionless", "transparency"),
                0.5,
            ),
        ),
        reasoning_note=(
            "Tests attributing a gap to choice architecture, with an "
            "ethical limit."
        ),
    ),
)
