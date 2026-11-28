---
slug_key: hieu-lam-can-ban-luong-tu
source_note: "Author-approved English episode script, preserved in full with aligned mathematical reading aids."
translation_gate: "24 paired sections; source paragraphs retained verbatim; equations and references aligned."
---

![FUNDAMENTAL MISUNDERSTANDINGS ABOUT QUANTUM PHYSICS](/assets/images/hieu-lam-can-ban-luong-tu/thumbnail-en.png)

A bilingual reading edition of the video script. The slap examples and ideal interferometer are illustrative models, not new experimental datasets.

## 1. What, exactly, have you understood?

You may have heard that a cat is both alive and dead, or that particles change their behavior as soon as someone observes them. Those lines are easy to remember. But once you remember them, have you understood an experimental result, a mathematical model, or simply acquired a strange picture in your head? A picture that is easy to imagine is not necessarily an accurate explanation.

This video begins with an epistemological question: what steps take us from the information we obtain to the conclusions we draw about reality? To see those steps, we do not need a particle accelerator, a laboratory, or even a cat. We need two people, a blindfold, and a rather unfriendly proposal: within the next five seconds, I am going to slap you.

## 2. A game with explicit rules

Call the person delivering the slap A, and the recipient B. A offers B a thousand dollars for correctly predicting which cheek will be struck. This is an imaginary situation, and we need rules before we calculate: exactly one slap will occur, it will strike only one cheek, B will not dodge, and A will not change the choice after hearing the guess. Left and right are always defined from B's bodily perspective.

To make the two sides genuinely equally likely, A secretly tosses a fair coin: one outcome selects the left cheek, the other selects the right. B cannot see the result. We now have two outcomes to distinguish, each with a probability of one half. That number comes from the fair selection procedure. It does not appear automatically because we listed two possibilities or admitted that we do not know.

<div class="essay-equation"><span class="equation-label">Formula · F01</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F01"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(Y=L)=P(Y=R)=1/2"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>Y = L</mtext><mo>)</mo></mrow><mo>=</mo><mrow><mi>P</mi><mo>(</mo><mtext>Y = R</mtext><mo>)</mo></mrow><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac></mrow></math></div><p class="equation-note">L/R are B&#x27;s left/right cheeks; equal probabilities follow from the fair coin.</p></div>

## 3. The question determines what we keep

Our question is narrow: which of B's cheeks will be struck? The model therefore needs only two outcome labels, left and right. It does not yet describe the force, the sound, the position of every finger, or the depth of A's regret. Those things may matter to other questions. For the question we are asking, we have deliberately left them out.

In ordinary conversation, B could simply say that there are two anticipated outcomes: pain in the left cheek or pain in the right. B need not announce that two realities are overlapping in front of him. A model containing two possibilities does not by itself establish the existence of two worlds. That conclusion would require an additional argument, rather than being smuggled in through a name.

## 4. A seemingly useful clue

A adds that the slap will use the right hand. What do you predict? If you picture the two people facing each other and A swinging an open palm in the familiar way, you may expect B's left cheek to be more likely. But keep the right hand and change the movement: use a backhand in the opposite direction, or change where A stands. The same hand can deliver the slap to the other cheek.

Notice what happened: you received information about the hand, but may have supplied the contact surface, the swing, and the posture yourself. You then treated your additions as though A had supplied them too. A gave you one sentence, and your mind directed half a movie. You might even be remarkably confident about that movie.

## 5. Keep the outcomes, open up the mechanism

Let us name three groups of variables: the hand, the movement, and the relative position. The cheek struck depends on their combination. The expression on screen records that relationship. It does not claim that these three groups exhaust the physics of a slap. They are sufficient for the simplified version we are examining, with the other conditions held fixed.

In this game, A used the coin to select the cheek, then chose an appropriate movement to strike it with the right hand. Since either coin outcome can be implemented, announcing the right hand does not reveal the selected cheek. The probabilities remain one half each. But change the rules so that A always stands opposite B and uses a palm strike in a fixed direction, and the predictive value changes. Whether information helps depends on the mechanism connecting it to the outcome.

<div class="essay-equation"><span class="equation-label">Formula · F02–F03</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F02–F03"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Y=f(H,M,X)"><mtext>Y = f(H, M, X)</mtext></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(Y=L given H=R)=1/2"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>Y = L | H = R</mtext><mo>)</mo></mrow><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac></mrow></math></div><p class="equation-note">H: hand; M: movement; X: position. The probability equality applies to the stipulated rule: select the cheek first, then implement it with the right hand.</p></div>

## 6. Two outcomes do not mean two routes

When we do not know the mechanism completely, we can list combinations of hand, movement, and position, and assign probabilities using the available information. To calculate the chance of the left cheek being struck, we collect the contributions that lead there. That is what the sum on screen does. Each term represents a case, and its weight expresses how likely that case is taken to be.

Yet the outcome table still has only two cells. Two cells do not mean there are only two ways to produce them. Knowing part of the mechanism may not determine the outcome; knowing the outcome may not uniquely identify the mechanism either. If you only need to name the possible cheeks, say left or right. If you want to explain why or predict better, then open up the variables you left out.

<div class="essay-equation"><span class="equation-label">Formula · F04</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F04"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(Y=y given I) = sum over h,m,x of P(Y=y given h,m,x,I) times P(h,m,x given I)"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>Y = y | I</mtext><mo>)</mo></mrow><mo>=</mo><munder><mo>∑</mo><mtext>h,m,x</mtext></munder><mrow><mi>P</mi><mo>(</mo><mtext>Y = y | h,m,x,I</mtext><mo>)</mo></mrow><mrow><mi>P</mi><mo>(</mo><mtext>h,m,x | I</mtext><mo>)</mo></mrow></mrow></math></div><p class="equation-note">I is available information. The sum uses discrete configuration bins and retains dependencies between variables; independence is not assumed.</p></div>

## 7. The game's probabilities and the player's beliefs

Now suppose B believes that a right hand almost certainly means a left-cheek slap. He assigns the left cheek an eighty percent chance. This number illustrates B's belief; it is not experimental data. Meanwhile, the fair coin still selects the two sides equally. B's confidence has changed, but the procedure producing the slap has not.

This is why we must distinguish probabilities under the stipulated mechanism from a person's estimates based on their information. An estimate can be good or bad. It needs checking. Finding a story that convinces you does not necessarily mean you have found information that improves your predictions.

<div class="essay-equation"><span class="equation-label">Formula · F05</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F05"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="B&#x27;s illustrative belief: 0.8"><mtext>q_B(Y = L | I) = 0.8</mtext></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Fair-coin model: 0.5"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>Y = L | I</mtext><mo>)</mo></mrow><mo>=</mo><mn>0.5</mn></mrow></math></div><p class="equation-note">0.8 is an illustrative belief held by B. Information I does not reveal the coin result.</p></div>

## 8. Is prediction worth the effort?

One person picks a side immediately and stops thinking about it. Another watches, analyzes, and searches for clues. Both submit a guess for a chance at the prize; the difference is the extra effort they invest. We can compare the additional expected reward with the cost of gathering information and reasoning. The expression on screen is a simple decision model: improvement in the chance of guessing correctly, multiplied by the reward, minus the cost of effort.

If the chance of being right remains one half, the extra effort provides no predictive benefit in this model. But if a clue genuinely helps and the reward is large enough, the effort may be worthwhile. We need not canonize either the person who shrugs or the person who analyzes. We need to ask what information they are processing, how useful it is, and what it costs.

<div class="essay-equation"><span class="equation-label">Formula · F06</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F06"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Incremental expected value equals reward times improvement in success probability minus effort cost"><mtext>V = R(p₁ − p₀) − C(E)</mtext></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="No improvement means negative effort cost"><mtext>p₁ = p₀ = 1/2  ⇒  V = −C(E)</mtext></math></div><p class="equation-note">V is the incremental value of analysis. C(E) must use the same utility units as reward R, not raw joules subtracted from money.</p></div>

## 9. Add four more people

Now A randomly selects one of five people, each equally likely, and then uses a fair coin to choose the cheek. We have added a variable: who gets selected. A particular person has a one-in-five chance of selection, and, once selected, a one-in-two chance of a left-cheek slap. Multiplying those steps gives that person a one-in-ten chance of being struck on the left cheek.

Ten cells appear on screen: five people, two cheeks each. This is a table of joint outcomes. For person three, there is an eighty percent chance of no slap, a ten percent chance of a left-cheek slap, and a ten percent chance of a right-cheek slap. We have expanded the model, not discovered ten realities occupying the room.

<div class="essay-equation"><span class="equation-label">Formula · F07–F08</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F07–F08"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Joint probability = 1/5 times 1/2 = 1/10"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>J = j, Y = y</mtext><mo>)</mo></mrow><mo>=</mo><mfrac><mn>1</mn><mn>5</mn></mfrac><mo>×</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo>=</mo><mfrac><mn>1</mn><mn>10</mn></mfrac></mrow></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="No slap: 4/5"><mtext>No slap / Không bị tát: 4/5</mtext></math></div><p class="equation-note">J is the selected person. Personal outcomes have probabilities 4/5 for no slap, 1/10 for the left cheek, and 1/10 for the right.</p></div>

## 10. Same game, different question

Now A points to person three. That person knows for certain that they have been selected. Asked which cheek will be struck, the answer returns to one half for each side. The earlier ten percent and the current fifty percent do not contradict each other. One answers whether I will receive a left-cheek slap; the other asks which cheek, given that I will receive a slap.

The five people may also process information differently: one analyzes, another shrugs, another watches the posture, and another merely hopes the coin will be merciful. Under our stated rules, those strategies do not themselves change A's selection of person or cheek. If A reacts to them and changes the choice, we must revise the model. We cannot change the mechanism halfway through and keep conclusions derived from the old rules.

<div class="essay-equation"><span class="equation-label">Formula · F09</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F09"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Conditional probability = (1/10)/(1/5) = 1/2"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>Y = L | J = j</mtext><mo>)</mo></mrow><mo>=</mo><mfrac><mfrac><mn>1</mn><mn>10</mn></mfrac><mfrac><mn>1</mn><mn>5</mn></mfrac></mfrac><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac></mrow></math></div><p class="equation-note">Knowing you were selected changes the question and denominator, not the fairness of the coin.</p></div>

## 11. The slap arrives

B feels pain on the left. Suppose, in this example, that the sensation identifies the struck cheek correctly. That signal resolves the uncertainty about the side. B updates the prediction to certainty about the left cheek for the slap that just occurred. You could joke that the slap wave function has collapsed. But remember that it is a joke: our calculation describes an information update, not yet a measurement of a quantum state.

And pain is not the only way to know. A video recording, a witness, or another trace could provide information. If the sensation is unreliable, the conclusion is no longer absolutely certain either. What matters is the relationship between the received signal and what we want to establish. This brings us to the next question: how does a signal become information?

<div class="essay-equation"><span class="equation-label">Formula · F10</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F10"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(left given perfect left-pain indication)=1"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>Y = L | O = left pain</mtext><mo>)</mo></mrow><mo>=</mo><mn>1</mn></mrow></math></div><p class="equation-note">This assumes perfect side identification in the example; it is a classical information update.</p></div>

## 12. Five listeners, one sentence

Imagine a visitor speaking a sentence to five listeners who speak different languages. One may understand both the language and the sentence. Another may recognize the language without understanding the sentence. Or perhaps none of them understands or even recognizes it. The sentence is the same, but the receiving side does not have the same capacity to distinguish and interpret it.

Even in the last case, they can still hear a sound. They can record it, count pauses, notice repeated sounds, or measure its duration. Not understanding the content does not mean receiving no signal at all. The question therefore needs to be more specific: what do you not know, what are you trying to determine, and what means do you have to determine it?

## 13. What does the instrument bring?

A measuring system also has a particular structure and response. Take a resistance thermometer: temperature affects the sensor's electrical resistance, a circuit reads that change, and a calibrated relationship allows temperature to be inferred. The number in degrees Celsius does not walk out of the measured object by itself. It emerges through an interaction, a signal, and a conversion relationship checked under specified conditions.

The language example helps us notice that the receiver already has a capacity for discrimination. But an instrument does not need to understand a sentence the way a person does. Physical interactions and records can arise before anyone reads them. An instrument does not read all of reality; it provides information about features its design and procedure can investigate, within the system's sensitivity and accuracy limits.

## 14. What is a quantum experiment measuring?

Return to an experiment with two possible paths. A detector at the final screen records where a particle arrives. Repeating the experiment with the same preparation produces a distribution of points. A path detector, by contrast, is arranged to distinguish which branch the particle is associated with. These instruments answer different questions. Saying only that observation occurs or does not occur, without saying what is measured, leaves out an important part of the experiment.

In an electron experiment published in nineteen ninety-eight, a path through a quantum dot was placed near an electrical detector. An electron in that branch affected the detector's conductance, making path discrimination possible; the researchers investigated the associated suppression of interference. They did not station someone with a supernatural gaze beside the electron. They built a physical relationship between the system under investigation and an instrument.

## 15. Switching on a device is not the whole story

A powered device that does not interact in the appropriate way does not automatically obtain path information. The question is whether the two paths leave distinguishable detector states. When path information is encoded in another system, interference in the distribution of the system being examined can diminish or disappear. That relationship does not wait for someone to open and read a record.

The environment can also carry such traces without being called a measuring device. But not every interaction provides useful information, and interaction does not always eliminate interference completely. We should not replace one mystical slogan with another mechanical slogan. We must specify the coupling, the distinguishability, and the way results are counted. Here the slap story provides conceptual groundwork, but it does not replace quantum physics.

## 16. Still probability, with the conditions kept explicit

In quantum interference, what we predict is still the probability of possible recorded outcomes. But we must specify: the probability of which outcome, with which preparation and measurement arrangement? A table assigning fifty percent to each path answers a question about a path measurement. It does not yet contain enough information to predict every other measurement on that system.

In a suitable interference arrangement, the model retains relative phase, combines amplitudes, and then calculates outcome probabilities. Arrows help illustrate the calculation: alignment can reinforce contributions, while opposition can cancel them; these represent amplitudes, not electron trajectories. Amplitudes are not probabilities, but the results calculated from them are still probabilities. The point is therefore not that interference escapes probability, but that the path-probability table alone omits relationships needed to calculate the results for this arrangement.

<div class="essay-equation"><span class="equation-label">Formula · F00 · F12</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F00 · F12"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Probability of the outcome for a specified preparation and measurement arrangement"><mrow><mi>P</mi><mo>(</mo><mtext>outcome | preparation, measurement</mtext><mo>)</mo></mrow></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(y)=absolute value of a1(y)+a2(y), squared"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>y</mtext><mo>)</mo></mrow><mo>=</mo><msup><mrow><mo>|</mo><mtext>a₁(y) + a₂(y)</mtext><mo>|</mo></mrow><mn>2</mn></msup></mrow></math></div><p class="equation-note">The output is still probability. Amplitudes retain relative phase; the contextual notation does not assert one hidden-value table for all incompatible measurements.</p></div>

## 17. Two fifty-fifty tables, two different results

Consider an ideal interferometer with two preparations, P and Q, differing in their relative phase. These are labels for a calculation using standard quantum-mechanical rules, not the names of two experimental datasets. Path measurements on separate trials give a probability of one half for each path in both preparations. On other trials, we do not measure the path and instead recombine the paths through the same mixer. With the two chosen phases, P then gives probability one at the first output, while Q gives probability one at the second.

Those results are still probabilities, including when they equal zero or one. What changes is the experimental question and the relationships the calculation must retain, not whether we are dealing with probability. Changing the measurement arrangement changes a physical condition, rather than merely informing an observer about an unchanged arrangement. This example shows that the original fifty-fifty table is insufficient; by itself, it does not rule out every other model with additional variables. Nor does it establish that all quantum uncertainty is merely missing information about values that already exist.

<div class="essay-equation"><span class="equation-label">Formula · F13</span><div class="equation-scroll" tabindex="0" role="region" aria-label="Formula F13"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(D1)=cos squared(phi/2)"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>D₁</mtext><mo>)</mo></mrow><mo>=</mo><msup><mi>cos</mi><mn>2</mn></msup><mo>(</mo><mfrac><mi>φ</mi><mn>2</mn></mfrac><mo>)</mo></mrow></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="P(D2)=sin squared(phi/2)"><mrow><mrow><mi>P</mi><mo>(</mo><mtext>D₂</mtext><mo>)</mo></mrow><mo>=</mo><msup><mi>sin</mi><mn>2</mn></msup><mo>(</mo><mfrac><mi>φ</mi><mn>2</mn></mfrac><mo>)</mo></mrow></math><math xmlns="http://www.w3.org/1998/Math/MathML" display="block" aria-label="Phase zero yields (1,0); phase pi yields (0,1)"><mtext>φ = 0 → (1,0);  φ = π → (0,1)</mtext></math></div><p class="equation-note">Ideal recombiner model, not measured data. Path and recombination measurements use separate trials; the two output probabilities always sum to 1.</p></div>

## 18. Now we can open Schrödinger's box

In nineteen thirty-five, Schrödinger proposed a thought experiment: a decay event could trigger a device that kills a cat inside a box. He stipulated conditions giving equal probabilities to the two alternatives over the interval considered. If the quantum description is extended through the entire chain, the description of the system contains components corresponding to decay and a dead cat, or no decay and a living cat.

He was not reporting an experiment in which he had seen a cat both alive and dead. The story pushed a descriptive problem to a scale that was hard to ignore: how should we understand the expression for the whole system when it involves different macroscopic outcomes? What connects the model to what is observed? This was a challenge about interpretation, not a demonstration of a magical cat.

## 19. A challenge remembered as a declaration

We can paraphrase Schrödinger's challenge this way: if you read the model like that, what will you do with this cat? That is this video's paraphrase, not a quotation. In the original paper, he warned against naively treating a blurred model as a picture of reality. But that warning does not establish that every quantum state is merely a predetermined outcome we have not learned yet.

Schrödinger also discussed difficulties with assigning definite but unknown values. We cannot use him as a stamp of approval for whichever simple explanation we prefer. What matters is the question he forced others to confront. When a challenge is retold as a declaration that the cat really is both alive and dead, the function of the story has changed.

## 20. Why call it superposition?

The word superposition did not originate with quantum mechanics. Its meaning of placing one thing over another predates the theory by centuries, and it acquired uses in different contexts. Combining vibrations was an idea in classical physics long before quantum theory. Schrödinger's wave-mechanics papers from nineteen twenty-six used combinations of oscillations; their English translation uses superposition. Dirac's nineteen thirty textbook presents the principle in its opening chapter.

Those milestones do not establish who first used the word in every context. They show an old word acquiring new technical content. The Vietnamese translations, chồng chập and chồng chất, preserve its image of placing things over one another. But if a listener uses that image to infer ordinary objects physically piled together, they have added an interpretation that the name alone does not guarantee.

## 21. A new name is not the whole solution

Calling possible recorded outcomes possibilities can make an explanation clearer. If the question is simply what outcomes can be obtained, state those outcomes and the relevant conditions. To calculate probabilities after interference, we must also retain the preparation, relative phase, and measurement arrangement; the list of possibilities and the previous measurement's probability table alone are insufficient. Technical terminology should identify the structure used in the calculation, rather than being offered as a complete explanation merely because it sounds profound.

The theory's founders were hardly strangers to probability: Max Born introduced the statistical interpretation of the wave function in nineteen twenty-six. Dirac warned that quantum superposition was fundamentally different from its classical counterpart. We can criticize a misleading term without assuming that the people using it did not understand probability. The more useful question is what technical meaning gets lost when the idea is explained to someone else.

## 22. Two places to trace the explanation

The first is the scientific community: researchers construct mathematical tools, test predictions, and propose interpretations of what those tools say about the world. The interpretations do not always agree. A confirmed prediction does not automatically establish every accompanying account of reality. Even among the founding generation, the cat thought experiment shows that interpretation was contested.

The second is science communication and the media. Experimental conditions, model limitations, and disagreements can be cut away until one memorable sentence remains. A model represents this can then turn into reality definitely is this. But identifying an error requires comparing a specific statement with a specific source. One clumsy explanation cannot stand in for all physicists or all science communication.

## 23. Three layers we must not swap

Place three things side by side: the instrument's record, the model used to predict that record, and the interpretation of what the model says about the world. They are related, but they are not three names for the same thing. Some interpretations may give the same predictions within the experiments under consideration. To distinguish them experimentally, we need to identify predictions that differ and can be tested.

Nor can we dismiss evidence by saying that everything is only a model. Models answer to results; they do not license any story we please. What we need to avoid is replacing steps in an argument with an easy picture. The cat does not solve the measurement problem for us, a gaze does not describe an instrument, and our slap does not turn itself into a quantum experiment.

## 24. Before believing the picture in your head

When you encounter the next explanation, ask four questions: what quantity or outcome is being investigated; what interaction supplies the information; which conditions has the model retained or omitted; and is the conclusion about a measurement, a prediction, or an interpretation of reality? These questions do not ask you to reject physics. They help you identify which part of it you understand.

A word can lead you toward a phenomenon, but it can also make you feel that you understand merely because a picture has appeared in your head. Before trusting that picture, ask what was measured, what was calculated, and what is being narrated. And if someone tells you they will use their right hand, remember: you have learned something about the hand. You may have supplied the rest yourself.

## Further reading

- [Schrödinger (1935), Trimmer translation (1980), §§5–6](https://personal.lse.ac.uk/robert49/teaching/partiii/pdf/SchroedingerPresentSituation1935%281980trans%29.pdf)
- [Feynman: quantum behavior and amplitudes](https://www.feynmanlectures.caltech.edu/III_01.html)
- [IBM Quantum: plus/minus states and Hadamard](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information)
- [Buks et al. (1998): which-path detector](https://buks.net.technion.ac.il/files/2012/07/physicab.pdf)
- [JCGM: measurement](https://jcgm.bipm.org/vim/en/2.1.html)
- [JCGM: calibration](https://jcgm.bipm.org/vim/en/2.39.html)
- [History of Dirac's textbook](https://mprl-series.mpg.de/studies/2/11/index.html)
- [Etymology of superposition](https://www.dictionnaire-academie.fr/article/A9S3439)
- [Max Born: Nobel Prize and statistical interpretation](https://www.nobelprize.org/prizes/physics/1954/born/facts/)

The reconstructed Schrödinger question in section 19 is a paraphrase, not a quotation. The first quantum use of the term and the first Vietnamese translator have not been established here.
