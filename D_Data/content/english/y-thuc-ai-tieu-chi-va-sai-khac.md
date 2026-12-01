---
slug_key: y-thuc-ai-tieu-chi-va-sai-khac
source_note: "Full English reading edition from the completed video script, including Who sets the criteria."
translation_gate: "23 paired source sections; existing bilingual script paragraphs preserved; matching image and source blocks."
---

![A chibi character hypnotizes an A.I robot with a pocket watch. Vietnamese caption: Give me back my tokens.](/assets/images/y-thuc-ai-tieu-chi-va-sai-khac/thumbnail-vi.png)

## 1. Before asking whether the machine is conscious

An A.I system answers you in remarkably fluent sentences.

It analyzes, compares, objects. Sometimes it even says it understands how you feel.

So what is going on inside that machine?

Before we argue about whether it is conscious, I want to try something simpler: set the conversation in language aside for a moment, and look at how those distinctions and choices are actually carried out.

Here, I am looking at large language models running on digital computers. I am not using one explanation to cover every system that might exist in the future.

And I am not yet using the ability to answer as grounds for any conclusion about the capacity for experience. Let's start with the part we can check.

On the surface, you put in a question and get an answer back.

But the question does not travel through the components in the shape of the words you are reading right now.

It gets encoded. Inside the model, representations are transformed through many computational steps. Information is combined, degrees of influence are adjusted, and then the system produces values used to generate the output.

There may be many layers, a huge number of parameters, and a complicated structure. For now, I'll gather all of that into a single processing block so we can see the overall relationship:

The input, together with the current state, passes through a transformation rule and produces a resulting state. A selection mechanism uses that state to produce the output.

In the digital LLMs we are looking at, the states that serve the computation are represented by numbers.

Not necessarily one single number. It can be a whole set of numbers, holding many different relationships. After the selection step, the result can be decoded back into text for you to read.

What I want to hold on to is this: a distinction that does any work during processing has to be realized somewhere inside that process.

If we say the machine distinguishes two options, we have to be able to trace how the two options are represented, where they differ, and which mechanism uses that difference.

## 2. I put two numbers in front of you

Now, I place two cards in front of you.

Each card shows a zero.

I ask you to pick one of the two.

You could just pick at random. You could pick the one on the side of your dominant hand. You could also ask me what I want you to choose by.

Suppose I add this: you must pick one card, and you may not pick the one on the left.

So now, you pick the card on the right.

I haven't changed the two numbers. They are still equal.

So what just changed the problem?

I added a criterion, and that criterion uses a difference that was already there: the positions of the two cards.

Being equal in numerical value does not mean being identical in every piece of information.

If you look only at value, both cards are zero. If you look at position, one card is on the left and the other is on the right.

The criterion I choose decides which kind of difference becomes relevant and gets brought into the choice.

## 3. A difference is there, and it's still not enough

I change the number on the right card to five.

Now, the left is zero. The right is five.

I tell you to pick the larger number. You pick five.

I change the request to picking the smaller number. You pick zero.

The two objects are the same as before. The difference between them is the same as before. But the criterion changed, and the result of the choice changed.

So just seeing that there is a difference doesn't tell you what I want.

Conversely, having a criterion without a suitable difference may still leave you unable to choose.

If both cards show zero, and I ask you to pick the card whose value is greater than the other one's, then no card qualifies.

To go on, I have to allow a tie, add a secondary rule, or change the request.

And if I tell you to pick at random, that too is a way of specifying the choice. In a computer, it is carried out by a sampling mechanism.

What to look at is the relationship between the information available and the rule that uses that information.

A difference only becomes grounds for a choice when it is relevant to the criterion being applied.

## 4. Bringing it back to everyday life

Now I place two glasses of water in front of you.

One glass is full, the other is low.

If you are very thirsty and I tell you to just take a glass and drink, the amount of water may become the thing that matters.

But if you have to carry the glass across a crowded room and want to avoid spilling it, that same amount of water may lead you to choose differently.

If one glass once burned you, that memory may take part in the decision even before you sit down to explain your reasons.

The same two objects in front of you. But the chooser's body, experience, purpose and situation have changed what gets noticed and what deserves priority.

A criterion here is not necessarily a sentence read aloud inside your head.

You don't need to state a full set of rules every time you reach for a glass. Some priorities come from habit, from the state of your body, from experience, or from what the situation demands.

I am using this example to look at the structure of a choice. I am not saying the brain works exactly like an LLM, or that human thirst is a number we have already pinned down.

The common ground being examined is narrower: what can the system distinguish, and what makes that difference affect its response?

## 5. Back to the machine: from symbols to a row of numbers

I just said those differences are represented by numbers. But saying only that is not enough. Let's open up some of the calculations, plug in numbers, and see what they actually produce.

The operations here can be checked against public papers and source code. The small sets of numbers on screen are examples I've set up so we can calculate step by step. They are not values I've smuggled out of the head of a trained model.

First, the text is turned into tokens, and then into the matching ID numbers. An ID is used to look up a row in a table of representations.

Our small example has two IDs: eleven and twenty-nine. The first one leads to the row one, zero. The second one leads to the row zero, one.

Don't take this to mean that twenty-nine is smarter than eleven. At this step, an ID is an address for looking something up. What goes into the following transformations is the rows of numbers we just pulled out.

## 6. What if the machine had eyes, ears and hands?

You might ask: what if the A.I doesn't just read text? What if it has a camera to observe the world, a microphone to record sound, and even an arm to act with?

Then we have more sources of information and more ability to interact. But let's keep following the path that information takes in the digital computer system we're examining.

Light reaches the camera sensor, is converted into a signal, and then forms image data. A color pixel can be represented by three values for three color channels. The pixel's position, the moment it was captured, and its relationship to the pixels around it are also information to take into account.

Sound makes the microphone produce an electrical signal. Once digitized, that signal becomes numerical samples over time. The order of the samples and the sampling rate matter too; keep just a pile of numbers and throw away their order, and you no longer have the information of the sound intact.

In a robot arm, sensors can report joint position, velocity or force. Those quantities go into the control system as matching numerical representations.

Strictly speaking, the signal does not necessarily turn into lines of program code. It becomes data that the program processes. Code specifies the operations; parameters and the current state take part in the result of the calculation.

## 7. Closing the feedback loop

Let's try a very small illustrative controller. The joint is at position zero, and the target is one. Subtract the current position from the target position, and we get an error of one. Under the rule we've set, the system sends a move command in the positive direction.

In this simulation, after one step, the joint reaches zero point five. The sensor reports back the new position. The error is now zero point five, so the same rule produces a smaller command.

At the target, the error is zero. If we change the target back to zero while the joint is at one, the error becomes minus one, and the command reverses direction.

This example is a simple controller for seeing the relationships clearly, not a full description of a robot or of a language model. But you can see the loop: the environment produces signals, sensors provide data, the system computes and acts, the action changes the environment, and then there is new data.

The camera and the microphone may also pass through their own encoders before the information is combined. Not every sensor necessarily feeds straight into an LLM, and not every response of a robot is necessarily decided by an LLM.

So adding eyes, ears and hands doesn't make the original question disappear. It widens that question: which differences in the world are kept in the system, how are they represented, and which rules make them affect the next action?

## 8. What does one layer compute?

Now take an input made of two values: two and minus one.

To produce the first component of the output, we multiply two by three, multiply minus one by four, add those up, and then add one more. The result is three.

To produce the second component, we multiply two by minus two, multiply minus one by one, add those up, and then add two. The result is minus three.

So the input two, minus one has become the output three, minus three, through one specific set of coefficients.

Written compactly, it is the linear transformation plus an added term that you see on screen. Written out in full, it is the multiplications and additions we just did.

I keep the coefficients and change the input, and the result can change. I keep the input and change the coefficients, and the result can change too. In a trained network, a great many coefficients like these are parameters that have been adjusted through learning.

## 9. Magnitude and order enter the calculation too

But a network doesn't just repeat one single multiply-and-add over and over.

There is a normalization step. For instance, with the row three, four, we square each value, take the average, add a tiny amount, and then take the square root. Then we divide the components by that denominator. In this example, the result is approximately zero point eight four eight five and one point one three one four.

No answer has been chosen here yet. We have only transformed how a row of numbers is represented.

The order of the elements also needs a way to take part. In one position-encoding mechanism used in the model we're checking against, pairs of components in the queries and keys are transformed by a rotation that depends on position.

In the picture, one, zero becomes zero, one after a rotation by a right angle. This is a rotation inside a numerical representation. It does not mean a word in the sentence is spinning around in physical space.

The point to keep is this: position can also change the values that later steps use.

## 10. Attention: from scores to weights

At a step usually called attention, we compute scores between a query and the keys, turn those scores into weights, and then use the weights to combine rows of values.

In the small example on screen, the two weights are approximately zero point six seven and zero point three three.

## 11. Attention: combining information with weights

The first row is two, zero. The second row is zero, four.

Multiply each row by its own weight and add them up, and we get approximately one point three four and one point three two.

Notice: both rows contribute to the result. There is no case yet of one row winning and the other being thrown out.

The name attention may remind you of human attention. But at the step we're looking at, we can say concretely what it does: compute weights, multiply, and then combine the values.

## 12. Transformations that are no longer linear

Next there may be a layer of nonlinear transformation. The formula looks longer, but we can still work it out piece by piece.

With the row one, minus one in this example, one branch goes through the SiLU function, and another branch is doubled. We multiply the matching components of the two branches, and then apply one more transformation.

The final result is two and approximately zero point nine two four two.

I'm not asking you to memorize the function's name. I want you to see that behind that name there is a definite rule that takes input values and produces new values.

And the minus one here is not a negative percentage of probability either. Don't give the same meaning to every number that shows up in the system.

## 13. Places where a branch really is chosen

In an architecture with many expert branches, a routing mechanism can compute scores and then pick a few branches to do the processing.

Say we have three branches, but we only pick two. The current values favor the first and the second branch.

In one code path of the source we're checking against, a bias can be added to the scores used for selection. Then the third branch is brought in instead of the second. However, the weights used to combine the results are still taken from the original values, before the selection bias was added.

That means even inside one mechanism we have to ask: is this number used to choose who takes part, or to decide how much each one contributes?

Both are called scores, but their roles are not the same.

## 14. From output scores to a choice

After many layers, the system produces a row of scores for the tokens that could come next.

Take a separate example with two options, A and B, whose scores are eight and three.

If the rule is to take the highest score, A is chosen.

But eight and three are not yet eighty percent and thirty percent. To use a probability distribution, we need a specific conversion.

With softmax at a temperature of one, those two scores give probabilities of about ninety-nine point three three percent and zero point six seven percent.

## 15. Rules, constraints and random draws

If we sample from this distribution, A is very likely to be chosen, but B can still be chosen. On the probability bar, a sampled value that lands in B's very small region still returns B.

Raise the temperature parameter to two, keep the same two scores, and the probabilities become about ninety-two point four one percent and seven point five nine percent.

We haven't changed the order of the scores. We have changed how those scores are turned into a distribution for sampling.

And if the program removes A entirely from the allowed set, the probability of choosing A can be pushed down to zero, and B becomes the only option in this two-choice example.

Don't confuse that operation with writing in the prompt that A must not be chosen. An instruction sentence still has to be processed by the model. A hard constraint in the program is a different mechanism.

So here, you have seen how values, criteria and the selection mechanism relate to one another.

## 16. How are those preferences learned?

That leaves one more question: where do the parameters that produce those scores come from?

An important part of them is formed through training. We set an objective, compute a quantity that evaluates the result, and then use an algorithm to adjust the parameters.

Let's continue with the small example, but this time treat the two scores themselves, eight and three, as two adjustable parameters. We set B as the target answer.

Because the probability given to B is very low, the loss function in this example gives a value of about five point zero zero six seven.

Compute the derivatives and take one simple update step, and the two scores become about seven point zero zero six seven and three point nine nine three three. The loss drops to about three point zero six one three.

The probability of B rises from about zero point six seven percent to four point six eight percent.

A still has the higher score. One update step does not turn the model into a star pupil. But you can see that the direction of adjustment was produced by a specific objective and a specific calculation rule.

A real network has a vast number of parameters, and its optimization is far more complex than this example. The point to see is that a criterion does not have to sit there as a pre-written instruction for each situation. It also takes part in how the parameters are formed, before you ever send your question.

When it answers, the learned parameters, together with the input and the context, produce the values of the current computation. Learned parameters should not be mixed up with the scores that were just computed.

## 17. Putting one complete pass together

So far, we have taken the operations apart into small examples. Now let's put together a small model that runs from start to finish.

I have deliberately made it tiny: two input elements, each with two numerical components, one attention head and one processing block. The weights are all set in advance for checking, and this model has not been trained to understand language.

The two input IDs look up two rows of numbers. The rows are normalized, and the queries, keys and values are formed. Position enters the queries and the keys. A mask specifies that an earlier element may not use an element that comes after it.

## 18. The full pass: attention and addition

Then we compute the attention weights, combine the values, and add the result to the state that came into the block.

## 19. The full pass: down to two output scores

Next come normalization, the nonlinear transformation layer, and one more addition. From the final state, one transformation produces two output scores.

There is no spot in the picture that needs a number to appear just because whoever made the video thought it looked reasonable. Every intermediate value in the example has been computed and saved.

With the IDs in the order eleven then twenty-nine, the final scores are approximately zero point zero eight six and two point eight two seven. If we pick the highest score, the result is B.

## 20. Swap the input order, keep the algorithm

Now keep the weights exactly as they are, and only swap the order of the two input IDs. Run that very same model again, and the final scores become about two point seven seven three and zero point five five seven. The pick-the-highest-score rule now returns A.

This small model does not prove that reversing the order of any sentence changes the answer. It gives us one case we can check: the same set of calculations, the same weights, a different input order, and the intermediate states and the final result come out different.

So if we say that context has an influence, this is one way to see which steps that influence passes through. There is no need to imagine that every new sentence forces the machine to rewrite its whole algorithm.

## 21. When no information is left to tell things apart

Suppose two situations out in the world are different, but once they enter the system they are represented as the very same state.

Every other piece of information the system can use is also the same. The parameters and the rules are the same too.

A deterministic process will produce the same result. If the process includes random sampling under the same law, the conditional distribution of results is also the same, even though individual runs may choose differently.

That randomness does not by itself bring back a difference the system failed to keep in the first place.

It's like closing your eyes and happening to pick the right card. Picking the right one doesn't tell us what you saw.

So when we evaluate an A.I, the question is not only which answer it just gave.

What information did it have? Which differences were kept? Which differences were ignored? And under what conditions does it respond?

## 22. So can we call it consciousness yet?

Now let's return to the question from the start of the video.

Are you asking whether the system can distinguish information, keep track of context, produce scores and give responses? For the mechanism we've examined, we have pointed to the calculations that help carry out those tasks.

Or are you asking whether a subjective experience goes along with that process? Is there something that the system itself feels?

That is a different demand. The formulas we've just seen do not settle that question on their own.

The fact that the system is implemented in numbers does not by itself prove that experience is certainly there, nor does it by itself prove that experience cannot be there.

What we can do here is more concrete: trace how information is represented, transformed and used to produce a response, before we give a name to the whole process.

On the surface, you see an answer.

Going inside the digital model we've examined, we find states represented by numbers, transformations, and selection rules.

Not everything shrinks down to one single number. There can be whole rows, whole tables, and relationships among a great many values.

But a distinction that does work in a calculation has to be realized in some way in the system. And a result that gets selected has to be tied to a specific selection mechanism.

I give you two equal numbers, and you can pick at random. I add a condition, and you pick by that condition. I change the values, or change the criterion, and the choice can change.

In the machine, we have just traced some of those relationships through calculations that can be checked.

So before calling it understanding, thinking, or being conscious, which criterion are you using?

And what is that criterion actually able to determine?

## 23. Who sets the criteria?

There is one more thing. The criteria, constraints and goals we have just traced inside the machine were all chosen by people: the data, the loss function, which options are excluded, and what the output is used for.

So before worrying about a machine becoming conscious, when we cannot yet define consciousness, ask a closer question. Who is setting its criteria, and whom do they serve?

The first thing to fear is not what the machine wants. It is what the people holding it want.

## References

These sources document computational mechanisms and data representations discussed in the essay. The numerical examples use chosen inputs and executable calculations; they are not recordings of a pretrained DeepSeek model’s activity.

- [Attention Is All You Need — Vaswani et al. (2017)](https://arxiv.org/abs/1706.03762)
- [DeepSeek-V3 — inference/model.py](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/model.py)
- [DeepSeek-V3 — inference/generate.py](https://github.com/deepseek-ai/DeepSeek-V3/blob/main/inference/generate.py)
- [RoFormer — Su et al. (2021)](https://arxiv.org/abs/2104.09864)
- [PyTorch — RMSNorm](https://docs.pytorch.org/docs/2.15/generated/torch.nn.RMSNorm.html)
- [PyTorch — CrossEntropyLoss](https://docs.pytorch.org/docs/2.15/generated/torch.nn.CrossEntropyLoss.html)
- [OpenCV — Operations with images](https://docs.opencv.org/4.x/d5/d98/tutorial_mat_operations.html)
- [Microsoft — PCM: Devices and Data Types](https://learn.microsoft.com/en-us/windows/win32/multimedia/devices-and-data-types)
- [ROS — JointState](https://github.com/ros/common_msgs/blob/noetic-devel/sensor_msgs/msg/JointState.msg)
