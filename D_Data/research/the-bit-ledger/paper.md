# The Bit Ledger
## How much memory does a private service need?
Kevin T. N.  ·  Working paper  ·  4 December 2026

### Abstract
A service assigns a visible label on each of two visits. Some clients must return to the same label. Others can use any label. Both groups can have identical label frequencies on each visit and still be distinguishable from their histories. How much information about client type must the service reveal if it can carry only M distinct states from one visit to the next?

We solve this question for a finite service with N labels, uniform first assignments, equally likely types, and a probability t of a late independent assignment for flexible clients. We minimize the mutual information in the linked pair over all randomized policies. An optimal policy partitions the labels into nearly equal groups, remembers one group index, and samples uniformly inside it when free to choose. The formula holds for every integer N and M, including unequal group sizes.

The result separates a limit imposed by decision timing from one imposed by storage. We also bound disclosure when the uniformity requirement is relaxed, characterize equality for unrestricted first assignments, and construct labels whose every proper bit projection looks harmless in isolation. All numerical checks use finite synthetic laws.

> With 16 labels, four retained states and no late assignment, each visit can disclose zero bits separately. Even the best balanced policy discloses 0.548795 bits when the visits can be linked.

### Why this question arises
A system can erase a decision internally while an outside observer retains the record. Erasure then changes what the service can coordinate tomorrow. The observer still sees yesterday. The privacy consequence depends on that asymmetry.

The calculation concerns one observer, one attribute and a specified service contract. Storing identifiable history may carry other costs. Section 7 gives a procedure for deciding whether the model applies.

*Keywords · information privacy, finite memory, sequential decisions, Jensen–Shannon divergence*

---

## 1   What makes disclosure unavoidable?

Suppose an appointment desk publishes a counter number on each visit. A specialist client must return to the assigned counter. A general client can use several counters. An observer can link the two notices and cares about client type. Service correctness requires honoring the assignment rules. Several correct policies can produce different visible histories.

### From a name to a measurable quantity
We use Name–Meaning–Frame [6] recursively. Start with the word “unavoidable”. Which outcome must be delivered? Which decisions remain free? When does the information needed to exercise that freedom arrive? If it arrived earlier, which distinctions survive until the next decision? Each answer defines a constraint that can be removed in a separate comparison.

Let C be the private type, Y the complete observable transcript, and Z the observer’s initial public information. For policy π define the expected disclosure in bits per completed history by

> L(π) = I(C ; Y | Z).<br>

Fix the source law, observation rule, deadlines and valid responses. Minimize L over three nested nonempty policy classes. Write A for the infimum with advance knowledge of all exogenous assignments and unlimited storage, B for causal decisions with unlimited storage, and F for causal decisions with at most M states across the designated boundary. Advance knowledge is a hypothetical comparison. Each class permits private randomization. An infeasible class has no operational ledger.

> L(π) = A + (B − A) + (F − B) + (L(π) − F).<br>

|Quantity|Question answered|
|---|---|
|A|What remains even with foresight and unrestricted retention?|
|B − A|What does the deadline cost when memory is unrestricted?|
|F − B|What does limiting retained state cost under that deadline?|
|L(π) − F|How much could a better policy recover within both limits?|

For a feasible bounded policy every term is nonnegative by inclusion. The identity is elementary. Its interpretation depends on the order in which constraints are imposed. Timing and memory can interact. Reversing the order can redistribute their costs.

The observer’s Z and the service’s retained D play distinct roles. Changing who can link notices changes Y. Comparing ledgers across that change answers a different question.

---

## 2   A service with two decisions

There are N ≥ 2 visible labels. The type C is an independent fair binary draw for each client history and is available to the service on both visits. The observer sees the ordered pair (U,V) for that client, with no other information. There is no selection on completed histories. Both visits always occur. All logarithms use base two.

### Contract and information flow
For C = 0 an external scheduler supplies the same uniformly drawn label on both visits. The desk must publish it both times. This supplies the repeated value externally at each visit. The capacity limit below concerns the desk’s internal bridge on the flexible path. A budget for the entire scheduler would define a different service.

For C = 1 the desk must make U uniform across this population. With probability t a second assignment is mandatory and V must equal a fresh uniform label. Otherwise the desk can choose V. The override flag and mandatory value are independent of all first-visit inputs and randomization under causal operation. They become available only after U is final. Neither is visible to the observer.

Only D with at most M ≥ 1 possible values can carry dependence from U to a discretionary V. Fresh independent randomness is free at each visit. A retrievable notice, common seed, stable identifier or correlated side channel would have to count toward the bridge. D is internal. M counts distinguishable states, with fixed-width storage cost equal to the ceiling of log₂ M bits.

![Two visits linked through retained state](figures/flow.svg)

*Figure 1. The observer can join both notices. The desk can consult D and the new assignment. Only the flexible path is shown.*

### Observable distributions
Let P and Q be the laws of the pair under types 0 and 1. Write a(i,m) for the probability of retaining m given U = i, and b(m,j) for the discretionary probability of V = j given m. Each row of each array is a probability vector. Every such pair of arrays is implementable by sampling.

> Pᵢⱼ = 1{i = j} / N<br>
> Qᵢⱼ = [t/N + (1 − t) Σₘ a(i,m) b(m,j)] / N.<br>

Equal priors give L = JS(P,Q), the equally weighted Jensen–Shannon divergence [1]. Equivalently L is one bit minus the conditional entropy of C given the pair.

---

## 3   Exact minimum under balanced use

### Theorem 1
Put s = min(M,N), k = floor(N/s), r = N − sk. Define g(x) = (1+x) log₂(1+x) − x log₂ x, with 0 log₂ 0 = 0, and f(b) = b g(t/N + (1−t)/b) for positive group size b. The minimum disclosure under the contract of Section 2 is

> F(N,M,t) = 1 − [(s−r) f(k) + r f(k+1)] / (2N).<br>

It is attained with s−r groups of size k and r groups of size k+1. Retain the group of U. On a free second visit draw uniformly from that group. Both individual visits are then uniform in both types. Imposing uniformity on the second visit as well leaves the optimum unchanged.

### Proof
Only a diagonal observation can leave uncertainty about C. At (i,i) the two class likelihoods are 1/N and xᵢ/N, where xᵢ = t/N + (1−t) Σₘ a(i,m)b(m,i). Its probability is (1+xᵢ)/(2N) and the posterior probability of type 0 is 1/(1+xᵢ). Multiplying by the binary posterior entropy and summing gives

> L = 1 − Σᵢ g(xᵢ) / (2N).<br>

First fix all decoder rows b. Since g is increasing, each i can deterministically select a row maximizing b(m,i). A convex combination cannot improve that coordinate. This preserves the required first marginal. It partitions labels into at most s nonempty groups.

Next fix a group of size d. Its decoder has at most unit mass to distribute over those d coordinates. Moving any mass from outside the group into it cannot decrease the objective being maximized. Since g is concave, Jensen’s inequality gives the largest sum at equal mass 1/d, with group contribution f(d). This choice is feasible independently for each row.

Finally, splitting a group can only improve or preserve the objective since each smaller group has a larger reciprocal size. Hence s groups suffice. For real d > 0 put z = t/N + (1−t)/d. Direct differentiation gives

> f″(d) = (1−t)² g″(z) / d³ ≤ 0,     g″(z) = −1 / [ln(2) z(1+z)].<br>

If two groups differ in size by at least two, moving one label from the larger to the smaller never decreases the sum. Iterating yields the stated sizes. The constructed decoder preserves the uniform marginal by summing within each group. This proves attainment, including t = 1 when all choices tie.

---

## 4   When memory stops helping

Write j(q) = 1 − g(q)/2. If the groups have equal size, the pair discloses exactly j(q) with q = t/N + (1−t)s/N. Here q is the probability that the flexible pair matches. The match indicator retains all type information in this case. With unequal sizes a matching label can also reveal its group size.

For example, N = 3, M = 2 and t = 0 give a singleton and a pair. Looking only at agreement gives 0.190875 bits for this policy. The full pair gives 0.207519 bits. Replacing a fractional group size by an average silently loses the second signal.

![Minimum disclosure versus retained states at three late rates](figures/curve.svg)

*Figure 2. Exact minima for 16 labels. Dots mark integer capacities. Lines connect them for readability. A late independent assignment raises the minimum even at full capacity.*

### Three boundary checks
With M = 1, the optimum is an independent uniform redraw on free visits. Disclosure is j(1/N) for every t. With M ≥ N the desk can repeat U whenever free. Disclosure is j(1−t+t/N). For t = 1 a forced independent second assignment makes every memory size equivalent.

With foresight and unlimited memory the desk can set U to the future mandatory value on override histories. Otherwise it draws U uniformly and repeats it. This obeys the population balance rule and makes P = Q. Thus A = 0 and B = j(1−t+t/N). For N ≥ 2, zero causal disclosure is possible exactly when t = 0 and M ≥ N.

### Inverting the result
For a target δ, reject the contract if B exceeds δ. Otherwise find the smallest integer M with F ≤ δ by monotone search. At N = 16 and t = 0, a budget of 0.1 bit requires 14 states. At t = 0.2 the unlimited-memory floor is 0.100758 bit. With full memory the late rate must fall to approximately 19.86016% or less. Rounding the floor to one decimal would change the decision.

---

## 5   What if labels need not be uniform?

Set t = 0 throughout this section. Keep the repeated uniform law P for the assigned type. Allow the flexible type to choose its first marginal freely. The flexible law is now a mixture of at most M product laws,

> Qᵢⱼ = Σₘ wₘ aₘ(i) bₘ(j).<br>

Here w is the law of D and aₘ, bₘ are the two label distributions conditional on D. Conversely the desk can draw D first, draw U conditional on it, then reuse D to draw V independently. This is the standard finite common-variable representation [2,3].

### Theorem 2
For 1 ≤ M ≤ N, disclosure is at least 1 − √(M/N). Equality is possible exactly when N = M k² for a positive integer k. For M ≥ N the minimum is zero.

Proof. Write h for binary entropy. For 0 ≤ u ≤ 1, h(u) ≤ 2√(u(1−u)), with equality only at 0, 1/2 and 1. To see this, put x = |2u−1| and subtract h((1+x)/2) from √(1−x²). The difference vanishes at both endpoints and has derivative zero at zero. Its second derivative is

> 1 / [ln(2)(1−x²)] − 1 / (1−x²)^(3/2).<br>

It changes sign once from positive to negative, so the difference is positive inside. Applying the entropy bound to the posterior at every observation gives the familiar affinity inequality below. The next steps use subadditivity of the square root and Cauchy–Schwarz twice.

> 1 − L ≤ Σᵢ √(Qᵢᵢ / N)<br>
>           ≤ Σₘ √(wₘ / N) Σᵢ √(aₘ(i)bₘ(i)) ≤ √(M/N).<br>

Equality needs all M weights equal, aₘ = bₘ for each component, and disjoint component supports on the diagonal. Each positive diagonal entry must equal 1/N by the entropy equality condition. Thus every positive coordinate of aₘ equals √(M/N). Its support size must be the integer k = √(N/M).

Conversely take M disjoint sets of k labels. Choose a set uniformly, retain its index, and sample both visits independently and uniformly inside it. On each shared diagonal cell the likelihoods coincide. All remaining outcomes identify a type. This attains the bound. With N states one can simply reproduce P. For nonsquare ratios below full capacity this section leaves the exact free minimum open.

---

## 6   The price of changing the frame

### A gain that moves disclosure to the first visit
For N = 16, M = 4 and t = 0, Theorem 2 gives 0.500000 bit. The free optimum uses eight of the sixteen labels for flexible clients. Under balance, Theorem 1 gives 0.548795 bit. An observer who sees only the first notice would rank the same two designs in the opposite order.

|Optimal policy for each contract|First notice|Extra from second|Linked pair|
|---|---|---|---|
|Balanced, four groups of four|0.000000|0.548795|0.548795|
|Free, four groups of two|0.311278|0.188722|0.500000|

The increment column is conditional information I(C ; V given U). The joint budget alone hides when disclosure occurs. The free optimum may also be unacceptable if counters must receive equal loads.

### Even every proper projection can miss it
Take N = 2 raised to b, with b ≥ 2 and M = N/4. Represent labels by b bits. In the free construction choose all even-parity labels and partition them into pairs. On either individual visit, every strict subset of the b positions is uniform under both types. Given any values on a proper subset, exactly half the completions have even parity. Hence each such projection alone discloses zero.

The full first label reveals whether its parity is even. This gives j(1/2) = 0.311278 bit. The linked pair gives exactly half a bit by Theorem 2. This example concerns projections of one visit at a time. It makes no zero-disclosure claim for multiple projections available together. The capacity limit applies between visits.

### A bound for imperfect balance
Still take t = 0. Let the flexible first marginal R be within total variation ε of uniform. For each state m the contribution to the probability of agreement is at most the largest joint mass Pr(U = i, D = m) over i, since the decoder is a probability vector. Pick a maximizing label for each m. Group repeated picks. The sum is bounded by the R-mass of at most M distinct labels, hence by M/N + ε.

Under type 0 agreement is certain. Under type 1 its probability q is at most the preceding bound. Observing agreement alone gives j(q). Data processing and monotonicity yield

> L ≥ j(min(1, M/N + ε)).<br>

One can take the larger of this and the nonnegative affinity bound. The tolerance result gives a necessary condition. It need not be attainable. Section 4 already exhibits strictness at ε = 0.

---

## 7   Using the ledger to choose a change

Consider 16 labels, four states, and a late assignment probability of 0.2. Add a compulsory public notice. Independently with probability 0.1 it reveals C and otherwise displays a blank. The draw is separate from the pair and unavailable to the policy. This explicit extra requirement gives the first term of the ledger a positive value. By conditioning on the notice, total disclosure equals 0.1 plus 90% of the pair disclosure.

Suppose the actual desk draws independently and uniformly whenever free. The ledger below uses the same contract and observer in every row. Values are bits per history, rounded after computation.

|Constraint added|Increment|Cumulative minimum or actual|
|---|---|---|
|Mandatory notice, with foresight|0.100000|0.100000|
|Assignments known only when due|0.090683|0.190683|
|At most four retained states|0.443971|0.634654|
|Actual independent redraw|0.211028|0.845682|

Changing the policy at fixed capacity can recover 0.211028 bit. After that change, expanding to sixteen states can recover a further 0.443971 bit. Increasing storage while keeping the independent redraw recovers exactly zero. The entries measure differences between attainable optima. Engineering changes need to implement the associated policies.

### Before applying the calculation
1. Record who sees the outcome, whether notices can be joined, and what they already know. Seeing only one balanced label gives zero information in Section 2. A party that can inspect D has a different transcript.

2. Identify what the scheduler supplies again. If the desk can read back U, it effectively has the needed N distinctions for discretionary repetition, even with no dedicated internal register. Conversely, if the assigned path also has to remember its label internally, small capacities may make correctness impossible.

3. Check the type prior, uniformity within each type, independence and visibility of overrides, and whether clients return selectively. Overall load balance alone does not establish the stated conditional contract. A departure calls for a new law and a new optimization.

4. Compare the floor with the desired budget before paying for memory. Also evaluate retention costs, early disclosure, unequal service and exposure of the stored record. Those objectives are outside L.

> The same bit budget can call for a different intervention once the observer, timing or available state is specified.

---

## 8   Verification and research boundaries

### Numerical checks
The accompanying program builds the full joint tables and evaluates JS by the entropy of the mixture minus the mean entropy. This calculation is independent of the diagonal simplification used in the proof. All distributions are synthetic. Floating-point agreement checks the implementation. The proofs establish the optima.

|Check|Coverage|Outcome|
|---|---|---|
|Balanced construction|8,316 configurations|Matches Theorem 1|
|Free equality construction|95 configurations|Matches Theorem 2|
|Finite policy grid|3,888 evaluations|All four minima match|
|Random stochastic policies|5,000 trials|No bound violation|
|Single-visit parity projections|501 masks, both visits|All match|
|Binary preview control|51 accuracies|Matches j(accuracy)|

The sweep covers N from 2 through 64, M from 1 through N, and t in {0, 0.2, 0.5, 1}. Maximum absolute discrepancy across the two construction checks was below 7 × 10⁻¹⁴ bit in the recorded run. The small grid uses N = 3, M = 2, and every encoder and decoder with probabilities in {0, 1/2, 1}. There are 27 encoders and 36 decoders at each t. The grid contains an optimum. Random trials use seed 2404. Projection tests cover widths two through eight.

### A control for the timing interpretation
In a separate binary contract the flexible second notice must equal an external fair bit. Before choosing U, the desk gets only a symmetric preview, correct with probability p ≥ 1/2. The assigned class still repeats a fair label. No causal decision can match the mandatory value more often than p, by conditioning on the preview. Observing agreement gives the lower bound j(p). Following the preview attains it since the matching labels have symmetric likelihoods. Foresight gives zero. At p = 0.9 the causal floor is 0.051899 bit. More storage cannot supply an unseen outcome.

### Limits and next measurement
The ledger uses expected information under a specified prior. It does not bound worst-case harm, differential privacy, cryptographic strength or the cost of retention. Two visits and a single memory boundary are essential to the proof. A longer history may have several dependent boundaries.

A useful next test would fit a consented, de-identified scheduling dataset, estimate return selection and assignment dependence, and compare predictions against held-out linked histories with uncertainty intervals. No operational records were used here.

---

## 9   Relation to earlier work

Lin [1] develops entropy-based divergence measures. For equally likely types, the Jensen–Shannon identity translates our question into approximation of a diagonal probability law. The product-mixture representation and its relation to generating correlated variables are established topics [2,3]. A limit on the number of states differs from an average description-length budget. Approximate correlation generation also has a quantum literature [7]. Here we fix classical capacity and minimize JS under a service constraint.

The privacy funnel [4] studies information disclosure subject to utility. Work on smart-meter privacy [5] already optimizes sequential disclosure with a physical state constraint. The present contract uses exact admissibility, an external repeated assignment and a cardinality limit on internal memory. Its symmetry makes the balanced integer problem solvable by grouping.

The specific results offered for comparison are the closed form with late overrides, the equality characterization under free use, and the observer-dependent examples. The accounting identity, mutual information, product mixtures and general idea of temporal privacy are established ingredients. The literature comparison is selective. Priority for the exact formulas remains unverified.

### References
[1] J. Lin (1991). Divergence measures based on the Shannon entropy. IEEE Transactions on Information Theory 37(1), 145–151. [Publisher](https://doi.org/10.1109/18.61115)

[2] R. Jain, Y. Shi, Z. Wei and S. Zhang. Efficient protocols for generating bipartite classical distributions and quantum states. [Author manuscript](https://www.cse.cuhk.edu.hk/~syzhang/papers/QStateGen.pdf)

[3] G. R. Kumar, C. T. Li and A. El Gamal (2014). Exact Common Information. [arXiv:1402.0062](https://arxiv.org/abs/1402.0062)

[4] A. Makhdoumi, S. Salamatian, N. Fawaz and M. Médard (2014). From the Information Bottleneck to the Privacy Funnel. [arXiv:1402.1774](https://arxiv.org/abs/1402.1774)

[5] S. Li, A. Khisti and A. Mahajan (2015 preprint). Information-Theoretic Privacy for Smart Metering Systems with a Rechargeable Battery. [arXiv:1510.07170](https://arxiv.org/abs/1510.07170)

[6] Kevin T. N. Name – Meaning – Frame. A Self-Auditing Conceptual Framework. Author manuscript. Used to organize the questions. All mathematical assumptions are stated here.

[7] R. Jain, Z. Wei, P. Yao and S. Zhang. Approximate and Multipartite Quantum Correlation (Communication) Complexity. [Author manuscript](https://www.comp.nus.edu.sg/~rahul/allfiles/Approx-Multi.pdf)

### Research record
Independent working draft, version 1.0. The author supplied the conceptual program. AI assisted with derivations, implementation, numerical checks and drafting. Pending author review and external review. The companion bundle includes the source, finite-law experiments, results, and a calculator for the balanced contract.
