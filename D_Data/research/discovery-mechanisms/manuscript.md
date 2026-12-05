# If You Want to Compete with Discovery Loop
## A Basic Mechanistic Blueprint for Automated Scientific Discovery

**Kevin T.N**
Epistemologist
5 December 2026 | Working paper v0.1 | Conceptual architecture with executable illustrations

### Abstract

Automated scientific discovery can be approached as a sequence of explicit operations: represent a problem, generate candidate relations, screen them, choose a test, obtain an observation, and update both the candidate model and the procedure used to search. This paper decomposes that sequence into a basic architecture that independent builders can inspect and extend. Its starting point is simple: many candidate hypotheses can be constructed by asking what happens when known entities, properties, operations, and conditions are combined. However, generating combinations does not establish their meaning, feasibility, novelty, or truth. Those require separate mechanisms. We specify typed representations, scoped grounding rules, testable hypothesis records, resource-aware experiment selection, and a memory that distinguishes scientific outcomes from execution failures. Two small, deterministic examples illustrate the interfaces: a typed filter reduces 64 expression proposals to seven distinct eligible candidates, and an information-based selector identifies each member of a supplied four-model family in two tests. These are mechanism checks, not evidence of autonomous scientific discovery or competitive performance. The contribution is an accessible starting specification, with explicit places for readers to supply domain knowledge, stronger algorithms, and independent evaluation.

**This is the basic layer.** Advanced search, richer representations, specialized experimental systems, and improved learning mechanisms remain for readers to design, test, and add.

<!-- figure: loop -->

**Keywords:** automated discovery; hypothesis generation; grounding; experimental design; typed search; negative results; epistemology.

<!-- page -->

## 1. Compete with a mechanism, not a slogan

Discovery Loop publicly describes a plan to automate experimental cycles: propose an experiment, implement and run it, examine the result, and iterate. It states that its initial focus is machine learning research and engineering, including improvements to its own technology stack [1]. This paper uses that public objective as a concrete question for independent builders: what would have to exist for such a loop to work?

The answer does not begin with a mysterious faculty called scientific creativity. It begins with inspectable transitions between representations, proposed relations, executable tests, observations, and revised decisions. A system must produce useful candidates, connect them to measurements, distinguish kinds of failure, and decide where to spend its next unit of effort. Naming those transitions is easy; implementing them reliably is substantive engineering.

Automated experimentation has a substantial history. King and colleagues demonstrated cycles of hypothesis generation and experimentation for gene-function investigation in 2004 [2]. The AI Scientist describes an LLM-based pipeline spanning research ideas, code, experiments, and manuscripts [3]. FunSearch combines proposed programs with evaluation and an evolutionary search process [4]. These precedents rule out treating the mere existence of an iterative loop as this paper's invention.

The purpose here is narrower: explain a basic architecture in terms that make its assumptions and replaceable parts visible. There is no claim to reveal Discovery Loop's private implementation, reproduce its performance, or establish that a small prototype can match a well-resourced laboratory. The comparison is with a publicly stated function, not an undisclosed product.

### The problem contract

Given a target question or objective, an initial evidence collection, available tools, and a finite resource budget, choose a sequence of actions that produces a useful, checkable claim or a well-supported account of why the question remains unresolved. A valid output may also be a failed replication, a measurement limitation, or a finding that the proposed hypotheses cannot be distinguished with the available tools.

Before execution, specify the domain, permitted interventions, observable outcomes, comparison criteria, tolerance for uncertainty, budget, and stopping conditions. Distinguish knowledge that is new to this particular system from knowledge that is new relative to a documented literature search. Neither fluent prose nor a previously unseen sentence establishes scientific novelty.

<!-- page -->

## 2. A token is a label; a variable needs a role

The initial intuition is that a data collection supplies a vocabulary from which the system can build combinations. At the interface, that vocabulary may appear as words, tokens, identifiers, equations, or structured records. But labels alone do not specify scientific variables. A token can represent part of a word, and the same word can refer to different quantities or entities. The system therefore needs an explicit mapping from surface expressions to objects and relations in the problem model.

A minimal variable record contains an identifier, referent, type, domain of possible values, units where applicable, observational or interventional role, and provenance. Record uncertainty and scope as well. A temperature measured by one sensor under one protocol is not automatically interchangeable with another measurement that happens to share its name.

| Record field | Basic question answered |
| --- | --- |
| Identity and referent | What does this symbol stand for in this problem? |
| Type and domain | Is it a quantity, category, entity, event, relation, or procedure? |
| Units and scale | What operations are dimensionally meaningful? |
| Role and access | Can it be changed, observed, inferred, or only assumed? |
| Scope and provenance | Under what conditions, and on what evidence, is it defined? |

The same discipline applies to relations. A relation has argument types, preconditions, a proposed operation or mechanism, and predicted observables. The linguistic distinction between nouns, verbs, and modifiers can help translate a request, but grammar alone cannot determine whether an experiment makes sense. A grammatical sentence can still specify an undefined intervention or combine incompatible measurements.

### The apple and the dog

An apple and a dog are two entities, not yet a research hypothesis. Adding a relation produces a question: what happens if the dog eats the apple? Making that scientifically testable requires specifying the relevant material, amount, conditions, outcome, time window, and comparison. This is an illustration of missing specification, not a proposal to conduct an animal experiment.

The important move is from names to roles and relations. A generator can create candidate statements before every field is known, but those candidates should remain marked as incomplete. An unspecified measurement should become a task to resolve, not an invented detail silently supplied by the language model.

<!-- page -->

## 3. From questions to executable hypotheses

The question "what if this goes with that?" is a useful proposal operator. It can be implemented through substitution, composition, parameter variation, reversal of a relation, addition of a condition, or analogy with another model. Each operation creates candidates. None, by itself, supplies evidence for the candidate it creates.

For a finite vocabulary of n elements, an ordered binary operator produces up to n squared assignments before constraints. With r such operators, the initial pool contains up to r times n squared assignments. Deeper expressions, continuous parameters, and longer causal chains expand the space further. Enumeration is a starting mechanism, not a guarantee that all useful hypotheses are reachable or affordable.

### A hypothesis record

Use a record of the form `h = (objects, relation, conditions, intervention, observable, prediction, comparator, scope)`. The prediction may be a deterministic value, a probability distribution, an inequality, an effect direction, or a relationship to be fitted. Unknown parameters must be identified, with their fitting procedure separated from the evaluation used to support the claim.

For example, a computational hypothesis might state that modification A lowers validation error relative to baseline B under a fixed training budget, dataset split, and seed protocol. That is more informative than asking whether A is "better." It exposes what must be run, which alternatives are compared, and what would count as support or a failure to replicate.

### Three separate decisions

**Well-formedness:** can the candidate be interpreted under the declared representation? **Testability:** is there an executable procedure that could bear on its prediction? **Distinguishability:** would that procedure produce meaningfully different expected observations under relevant alternatives? These are separate gates. A perfectly meaningful experiment may be unable to distinguish two competing explanations.

A practical generator can combine explicit templates with an LLM, symbolic search, retrieval, or evolutionary operators. The architecture does not depend on any one of them. The required interface is that a generated proposal can be converted into a record with traceable assumptions and a test plan.

Finally, the grammar defines what the system cannot discover. If the useful mechanism requires a variable, operator, or condition absent from the representation, exhaustive search of the current grammar will still miss it. Repeated failure should therefore be able to trigger a request to expand the representation, rather than an endless search through the same inadequate combinations.

<!-- page -->

## 4. Grounding is a scoped connection to evidence

Grounding, in this blueprint, means connecting symbols and proposed operations to observations, documented knowledge, executable tools, or explicit model assumptions. It is not a single universal database of immutable laws. Physical constraints, biological regularities, measurement conventions, and operational restrictions differ in their scope and evidential status.

Every screening rule should carry its source, assumptions, applicability conditions, confidence or validation status, and a rule version. This makes it possible to ask whether a rejection follows from a formal inconsistency, a missing resource, or merely a belief that might need revision.

| Gate | Example | Consequence |
| --- | --- | --- |
| Representation | Arithmetic applied to an unencoded category | Repair or reject this expression |
| Units and scope | Adding length directly to elapsed time | Reject under this quantity model |
| Execution | Required instrument is unavailable | Defer; no inference of scientific falsity |
| Prior knowledge | Candidate disagrees with a published model | Lower priority or commission a diagnostic test |
| Evidence | Result fails an independent comparison | Update the scoped claim, subject to test validity |

Hard rejection is justified only relative to the declared representation and its trusted constraints. A dimensional mismatch in a specified equation is a useful hard gate. An unexpected physical result should prompt an examination of assumptions, units, instruments, and model scope before it is dismissed. A finite rule base is not entitled to declare every unfamiliar proposal impossible.

Keep three separate categories: a mathematical or definitional constraint; an empirical regularity supported within a domain; and an operational restriction that defines what this system is allowed or able to test. Combining them into one "impossible" label destroys information needed for later revision.

### Filtering without making discovery impossible

The first purpose of inexpensive checks is to avoid spending experimental resources on proposals that are incomplete, malformed, already resolved in the same context, or currently unexecutable. The second is to identify which uncertainty must be resolved next. A rule conflict can therefore create a diagnostic task rather than merely delete a candidate.

An uncertain relevance score should rank rather than permanently erase candidates. Retain rejected records and reasons, and reserve some evaluation budget for auditing uncertain exclusions. If the rule base changes, old decisions can be reconsidered. Otherwise the system may repeatedly confirm its own assumptions while reporting that nothing unexpected exists.

<!-- page -->

## 5. Choose the next test, not merely the next sentence

After screening, a candidate pool still needs a resource-allocation policy. The cheapest test, the most fluent explanation, and the most informative test are not generally the same. What should be selected depends on whether the goal is discrimination between hypotheses, optimization of a measured outcome, replication, or reduction of a particular uncertainty.

For a finite model family with a stated observation model, expected information gain is one possible criterion [5]. It measures the reduction in uncertainty about that model family expected after observing the result of an experiment. It is not a measure of universal scientific importance.

:::equation EIG(e) = H[p(h | D)] - E over y of H[p(h | D, e, y)]

Here D is the existing evidence, e an experiment, y its possible observation, and H the entropy of the model distribution. Both predictions and probabilities are conditional on the supplied model family and likelihood. If those are wrong or incomplete, a numerically precise information score can prioritize the wrong experiment.

For a simple demonstrator, choose the feasible experiment with the highest expected information gain per positive cost unit. Production systems may instead use expected improvement, a decision-specific value of information, or a constrained combination of objectives. Resource costs should include candidate generation, screening, tool use, experiment execution, validation, and human intervention. A filter that saves laboratory runs but consumes more total resources should not automatically be called more efficient.

### Feasibility before ranking

Use a resource vector when money, compute, elapsed time, instrument capacity, and intervention limits matter separately. First remove actions that violate the current contract. Then rank feasible actions using a declared objective and explicitly chosen trade-offs. Do not add unrelated raw quantities to an arbitrary score and treat its ordering as a scientific result.

The action space should include measurement calibration, replication, literature retrieval, clarification of a variable, and representation revision. Sometimes the best next action is to improve the instrument or resolve an ambiguity rather than test another substantive hypothesis.

Stopping is also a decision. Stop when the declared criterion is met, the remaining candidates are observationally indistinguishable with available tools, the expected value of further work is too small under the chosen model, or the budget is exhausted. Record which condition caused the stop. Exhaustion of a search procedure is not proof that the underlying question has no answer.

<!-- page -->

## 6. A failed attempt is data, but what kind?

Trial and error should become part of the system's reusable data. To make that useful, preserve more than a binary success label. Each attempt should record what was proposed, what was actually executed, under which conditions, what was expected, what was observed, and why any part of the record is missing.

| Attempt status | Legitimate update |
| --- | --- |
| Incomplete specification | The proposal needs further definition |
| Rejected before execution | A named gate rejected it under a stated rule version |
| Execution or instrument failure | The execution model or tool reliability may need revision |
| Valid observation with weak precision | Evidence is inconclusive at the requested resolution |
| Valid observation opposing prediction | Revise support for the claim under the tested conditions |
| Replicated supporting observation | Increase support within the tested scope |

An unavailable instrument does not refute a physical hypothesis. A failed instrument may nevertheless be informative if failure depends on the phenomenon being investigated. In that case the observation model must represent the failure mechanism; it should not silently drop failures as if they were unrelated missing data.

For a declared likelihood and valid observation, a Bayesian implementation can use:

:::equation p(h | D, e, y) proportional to p(y | h, e, D) p(h | D)

This is a possible update rule, not a requirement that every module be Bayesian. The general requirement is to state which evidence supports which update. If every retained model assigns zero probability to the observation, the system must flag a mismatch. It should consider a missing model, a protocol error, or a faulty observation rather than manufacture a normalized posterior from zero likelihoods.

### Memory needs context

Store attempts under a key containing candidate identity, protocol version, calibration, environment, and relevant data versions. Equivalent syntax can be deduplicated within that context, but a changed intervention or calibration can make a repeated-looking experiment necessary. Replication must remain possible even when an earlier result exists.

Preserve three layers: raw observations, interpretations of those observations, and decisions made using those interpretations. A later reanalysis should not overwrite the original evidence. Provenance also helps distinguish repeated access to one dataset from independent corroboration. Ten agents reading the same result do not constitute ten replications.

<!-- page -->

## 7. Worked example: typed combination

Consider five named variables. The target y is a length. Inputs x and z are lengths, t is time, and label is an unencoded category. A deliberately small generator constructs `y = a op b`, with a and b chosen from the four inputs and op from addition, subtraction, multiplication, and division. It does not use y as its own predictor.

There are exactly 4 times 4 times 4, or 64, ordered proposals. The first gate accepts only numeric operands. The second requires valid addition or subtraction dimensions and an output dimension of length. The last stage canonicalizes the argument order for commutative operators, without claiming complete algebraic equivalence detection.

| Stage | Removed at this stage | Remaining |
| --- | --- | --- |
| Raw ordered proposals | 0 | 64 |
| Numeric-operand gate | 28 | 36 |
| Dimensional gate | 28 | 8 |
| Commutative duplicate removal | 1 | 7 |

The seven survivors are `x+x`, `x+z`, `z+z`, `x-x`, `x-z`, `z-x`, and `z-z`. The duplicate `z+x` is merged with `x+z`. The two self-subtractions remain separate because this basic implementation canonicalizes commutativity only. This limitation is intentional and visible in the candidate ledger.

The checks are useful but weak. Suppose one observation is x=2, z=3, y=5 in consistent length units. Then `x+x` is well-typed and dimensionally valid but predicts 4. Screening has established eligibility, not correctness. Conversely, a formula involving a useful hidden variable cannot be discovered by this grammar at all.

The categories rejected here are invalid for this specific numerical expression, not meaningless in every possible model. A categorical label could become relevant through a separately specified encoding or conditional rule. That would expand the representation and require new checks.

The executable illustration stores all 64 proposals and their rejection or eligibility status. It makes no inference about how many candidates a real discovery system would reject, how much money such screening would save, or whether an LLM could construct the representation without assistance. All variables and rules were supplied by the designer. The result is an auditable example of the interface between generation and filtering.

<!-- page -->

## 8. Worked example: test selection and feedback

A second constructed example isolates experiment selection from language generation. Four deterministic models are supplied, each predicting a binary outcome for three available experiments. Their initial probabilities are equal. Experiment e0 costs one unit; e1 and e2 each cost two. The total test budget is four units.

| Supplied model | e0 | e1 | e2 |
| --- | --- | --- | --- |
| h0 | 0 | 0 | 0 |
| h1 | 0 | 0 | 1 |
| h2 | 0 | 1 | 1 |
| h3 | 0 | 1 | 0 |

Initially, uncertainty is two bits. Experiment e0 provides no discrimination: every model predicts zero. Experiments e1 and e2 each divide the models into equally likely pairs, giving one bit of expected information. The basic selector maximizes expected information per cost, breaking ties by experiment index. It selects e1, observes its outcome, updates the surviving models, and then selects e2. In each of the four possible truth cases, two tests identify the supplied true model exactly, exhausting the four-unit budget.

<!-- figure: selection -->

Two failure checks clarify the update contract. If the first test is marked as an instrument failure, the demonstrator preserves the prior rather than treating the missing reading as a substantive result. If e0 returns one, every supplied model is contradicted; the demonstrator reports a model mismatch and preserves the old distribution pending diagnosis. It does not pretend that the surviving probability calculation is valid.

This is exact arithmetic on a deliberately simple finite family, with noiseless outcomes and the true model assumed to be included. It is not a comparison against random search, human researchers, LLM agents, or Discovery Loop. A simple procedure that tests both informative experiments would reach the same result. The point is to expose how a test, its cost, its expected discrimination, and the resulting update connect.

The associated code also verifies that changing calibration or context changes the experiment-memory key. Together, these checks demonstrate a few basic consistency properties. They do not test representation learning, scientific novelty, physical experiment execution, realistic noise, or the reliability of autonomous interpretation.

<!-- page -->

## 9. A minimum system that can be built

A basic implementation needs a problem record, variable and relation registry, candidate generator, screening service, experiment planner, executor, observation validator, evidence store, and scheduler. These can be ordinary software modules around an existing model. An LLM may propose records or translate instructions, but a generated sentence should not bypass the same interfaces required of other proposal sources.

```text
receive objective, scope, tools, evidence, budget
define variables, relations, measurements, and acceptance criteria
while the stopping contract permits another action:
    propose a bounded batch of structured candidates
    screen each candidate; log rule version and reason
    retain uncertain conflicts as diagnostic tasks
    create tests for eligible candidates and unresolved questions
    select a feasible action under the declared objective
    execute it; retain the actual protocol and raw output
    validate the observation and classify the attempt status
    update supported claims or flag a model/protocol mismatch
    update search priorities using the contextual attempt record
    request representation revision when the current one is inadequate
return claims, evidence, limitations, and a reproducible record
```

This is a control-flow specification. It does not prescribe the best search algorithm, prove convergence, or supply the domain-specific likelihoods and instruments. Those are dependencies that an implementation must make explicit.

### Separate proposal from verification

The generator can be imaginative. The validator must refer to a declared test contract and observable evidence. Separate interfaces help prevent a fluent proposal from certifying itself, but software separation alone does not create epistemic independence. A validator using the same flawed source or model can reproduce the original error.

Generated code should run within bounded execution resources and the permitted action space. An executor should report the actual command, code revision, data version, seed where relevant, completion status, and output artifacts. A timeout is not a negative scientific result. If a candidate can edit its own evaluator, the system can optimize the scoring machinery rather than the research objective; evaluator changes should be versioned and reviewed separately.

Human roles must be recorded rather than hidden. Supplying the grammar, repairing a protocol, choosing a promising run, or interpreting an ambiguous observation all count as interventions. Automation is a property of a specified workflow, not a label that applies equally to every step because one step used AI.

<!-- page -->

## 10. How to evaluate an implementation

A stronger implementation should be judged against a fixed task contract and transparent baselines. A first useful benchmark is a bounded domain with known outcomes hidden from the candidate generator, executable tests, deliberate instrumentation failures, and an explicit resource budget. Artificial cases are useful for debugging mechanisms; claims about scientific work require evaluation on relevant scientific tasks.

Useful baselines include random feasible selection, a fixed experiment schedule, a typed generator without learned ranking, a generator without contextual memory, and an otherwise matched agent with the full proposed loop. Keep tools, information access, compute, and human assistance comparable, or report the differences. Count the cost of building and maintaining the domain model as well as the cost of running it.

| Quantity to report | What it reveals |
| --- | --- |
| Candidate validity and coverage | Whether the grammar produces usable proposals and misses useful ones |
| Screening false exclusions | Whether the filter discards candidates that independent evaluation supports |
| Valid evidence per total resource cost | Whether apparent savings survive full accounting |
| Replication and holdout performance | Whether results survive checks outside the selection data |
| Calibration and abstention | Whether reported confidence matches observed reliability |
| Human interventions and failure recovery | Which parts remain dependent on unreported assistance |

An ablation that removes a gate can reveal what the gate contributes. It does not prove that the gate is universally optimal. Compare more than one task family, report variation across runs, and predeclare the acceptance rules where practical. Adaptive search over many candidates can exploit noise; use untouched evaluation data or an appropriate sequential evaluation procedure before claiming an improvement.

### Testing discovery rather than producing papers

Paper count, candidate count, and tool-call count are activity measures. They do not establish scientific value. A discovery claim needs a documented novelty check, a meaningful result, and evidence that survives relevant verification. Searches of prior work have a scope and a date; an unsuccessful search cannot prove that no predecessor exists.

Successful deployment should also specify what is learned between tasks. Does the system improve candidate ranking, repair its variable definitions, learn an instrument model, or merely accumulate more text? Evaluate those changes on new problems. A memory that repeats old conclusions more confidently is not necessarily a better research policy.

<!-- page -->

## 11. The basic layer, and what readers should add

This paper intentionally stops at a basic decomposition. Its value is to make the construction problem approachable: define what the symbols refer to, specify meaningful combinations, screen cheaply where justified, choose informative tests, and preserve feedback in a form that supports revision. Readers should add, replace, and challenge the mechanisms rather than treat the diagram as a completed theory of discovery.

More advanced work can expand the representation beyond a fixed vocabulary; learn new abstractions and operators; model causal interventions; reason under uncertain or conflicting evidence; estimate experimental value with richer likelihoods; select batches of interacting tests; and manage laboratories whose measurements are noisy, delayed, or expensive. Analogy can propose mappings across domains, but correspondence and transfer must be tested rather than assumed.

Search can also improve at a second level. An attempt record can train a proposal-ranking or execution-reliability model, provided labels distinguish the relevant failure types. A low-ranked candidate is not thereby false. Updated policies should be evaluated against held-out tasks and retain a mechanism for revisiting uncertain exclusions. Automated self-updating without external checks can amplify the very errors the memory was meant to correct.

### Limitations of this working paper

The code supplied here covers only small portions of the architecture. It enumerates a fixed expression grammar, applies supplied typing rules, selects tests within a supplied model family, and checks a few update and memory properties. It does not autonomously build its own ontology, access a laboratory, search literature, or establish a new scientific result. The demonstrations have no measurement noise, realistic runtime trade-offs, or competitor baseline. Their numerical outputs cannot support a claim of matching an industrial research platform.

The architecture also depends on substantial domain work: observables must be defined, instruments calibrated, allowable interventions specified, and validation criteria chosen. These costs do not disappear because a diagram is simple. A concise account of a mechanism can still describe a difficult implementation problem.

### Conclusion

If you want to compete with Discovery Loop, a useful first step is to specify the loop you intend to build. What counts as a candidate? Which rule can reject it? What observation could distinguish it? What changes after failure? Where is the evidence kept, and who can audit the update?

The basic mechanism is open to inspection: represent, combine, screen, test, observe, and revise. The advanced layer is an invitation to further work. Add the missing methods, test their contribution, and show where this starting model needs to change. A research engine earns its value through the quality of those connections and results, not through the grandeur of its name.

<!-- page -->

## References and reproducibility

[1] Discovery Loop. *Continuous Exploration*. Company description of its approach, initial machine learning focus, and mission. Accessed 5 December 2026. https://www.discoveryloop.com/

[2] King, R. D., et al. (2004). Functional genomic hypothesis generation and experimentation by a robot scientist. *Nature*, 427, 247-252. https://doi.org/10.1038/nature02236

[3] Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., and Ha, D. (2024). The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery. arXiv:2408.06292. https://arxiv.org/abs/2408.06292

[4] Romera-Paredes, B., et al. (2024; published online 2023). Mathematical discoveries from program search with large language models. *Nature*, 625, 468-475. https://doi.org/10.1038/s41586-023-06924-6

[5] Foster, A., Jankowiak, M., Bingham, E., Horsfall, P., Teh, Y. W., Rainforth, T., and Goodman, N. (2019). Variational Bayesian Optimal Experimental Design. *Advances in Neural Information Processing Systems*, 32. https://arxiv.org/abs/1903.05480

### Executable illustrations

`mechanism_checks.py` uses only the Python standard library and writes `mechanism_checks.json`. Run `python mechanism_checks.py` from this project directory. The JSON includes every expression proposal, gate outcome, supplied model, observation, and posterior in the two constructed examples. No network connection, trained model, external API, or private dataset is used.

Assertions check the 64-proposal accounting, dimensional survivors, commutative duplicate handling, a dimensionally valid but incorrect prediction, initial expected information gains, all four model-identification traces, the handling of instrument failure and unexplained observations, and context-sensitive experiment keys. These checks establish properties of this small implementation, not the performance of a general research agent.

`build_paper.py` converts the Markdown manuscript into the PDF and reads the generated JSON for its diagrams. It requires ReportLab and Georgia/Arial TTF fonts; `DISCOVERY_FONT_DIR` can supply their directory. Fonts are not distributed. The Markdown remains the editable source.

### Authorship and assistance

Kevin T.N originated the conceptual framing and the decomposition through variables, combinations, grounding, and reusable trial-and-error data. AI assistance was used to develop the draft, formalize interfaces, locate references, implement the illustrative checks, and prepare the document. The working paper is not peer reviewed; this authorship statement does not claim priority over the established research cited above.

**Version status:** v0.1, 5 December 2026. Basic blueprint and constructed illustrations. Advanced extensions and independent empirical evaluation remain future work.
