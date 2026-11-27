---
slug_key: llm-quan-nuoc
source_note: "English script supplied for the published video; imported without substantive rewriting."
translation_gate: "Existing bilingual episode scripts; formatting and pairing checked."
---

[Watch on YouTube](https://www.youtube.com/watch?v=vOKmKu-snh8) · [More videos](/media/)

![IF AN LLM RAN A COFFEE SHOP](/assets/images/video-catalog/vOKmKu-snh8/cover.jpg)

## 1. “Guess what I’m having today.”

Claire walks into the café, puts down her bag, and looks at the person behind the counter.

“Guess what I’m having today.”

Alex takes a moment before answering.

Claire is a regular. She usually orders a latte. But today, before reaching the counter, she mentioned that she barely slept last night and wanted to avoid caffeine.

“Would you like to try something without caffeine today?”

Claire laughs.

“How did you know?”

The answer sounds like understanding.

But Alex might still be wrong. Claire could have something completely different in mind.

The question worth asking is: **why did Alex give that particular answer, out of thousands of possible replies?**

To understand that, we need to go back to before the café opened.

## 2. Before opening day

Emma rents a small place on a street corner and names it **Corner Cup**.

The coffee machine is still in its box. The tables and chairs have yet to be arranged. There is no sign above the door.

But Emma has already started preparing her employee.

She brings in a large collection of material: menus, recipes, ordering conversations, customer reviews, descriptions of drinks, and many other kinds of writing.

Alex encounters sentences such as:

> “I’ll have a latte.”

> “I’d like something that isn’t too sweet.”

> “Do you have anything without cow’s milk?”

But the material contains much more than clear, straightforward requests.

Some people use abbreviations. Some talk around what they want. Some change their minds halfway through a sentence. Some use the same word to mean different things.

“Light” might refer to caffeine, strength of flavor, or sweetness.

“The same as last time” only makes sense if you know what happened last time.

Alex needs to develop the ability to work with those relationships.

In our story, this represents **pretraining**.

## 3. The exercise: what might come next?

Imagine Emma giving Alex an unfinished piece of conversation:

> “I can’t drink cow’s milk. Do you have any…”

Alex has to predict what comes next.

It might be “oat milk.”

It might be “soy milk.”

But “chairs outside the door” would fit this context much less well.

For an autoregressive language model, the basic training task is to predict **the next token** from what has already appeared. A token is a unit the model processes. It may correspond to part of a word, a whole word, or a punctuation mark.

Through repeated predictions and adjustments, the model learns relationships that help it perform that task.

In our café analogy, Alex gradually picks up on:

- Which expressions tend to appear together.
- What information a request might relate to.
- How answers are usually organized.
- How distant parts of a conversation can connect.

What develops is more than a list of questions paired with answers.

With only that list, Alex would struggle as soon as a customer asked something that had never appeared in exactly those words.

## 4. Knowing how to talk is not enough

Emma’s collection includes friendly conversations and arguments.

Some people give customers genuinely useful answers.

Some make exaggerated sales pitches.

Others produce perfectly grammatical sentences that do nothing to help the customer.

During one practice session, Emma asks:

“What would you recommend for someone who doesn’t like bitter drinks?”

Alex replies:

“Everyone has different preferences.”

That may be true.

But Emma is waiting for a recommendation.

She asks again:

“So, can you help me choose?”

“You need to determine your personal preferences.”

Emma looks at Alex, then at the coffee machine that still hasn’t been installed.

Her employee can talk.

But working at Corner Cup will require more specific preparation.

## 5. Practicing how to respond

Emma prepares sample situations.

A customer says:

> “I’d like something light.”

The sample answer is:

> “Do you mean mild in flavor, less sweet, or lower in caffeine?”

A customer says:

> “I’ll have what I had yesterday.”

If the order history is unavailable, the employee needs to ask a question or look it up.

A customer asks:

> “Does this contain milk?”

The answer should come from ingredient information, rather than a guess based on the drink’s name.

Alex practices with these examples.

This is how we can picture **supervised fine-tuning**: further training a model on selected inputs and outputs to shape how it performs a task.

Emma cannot anticipate every question.

She is helping Alex develop ways of responding that can carry over to new situations.

She wants more than an employee who can produce a wide range of sentences.

She wants someone who can help customers choose, ask questions when information is missing, and avoid making unsupported claims.

## 6. The people judging the answers help shape them

Emma presents a request:

> “I can’t decide between black coffee and a latte.”

Alex produces three replies.

**The first:**

> “They are different drinks.”

**The second:**

> “If you want a more pronounced coffee flavor, you could choose black coffee. If you prefer a milkier drink, a latte might suit you better.”

**The third:**

> “A latte is definitely the best choice for you.”

Emma and the people helping her test the café prefer the second answer.

It gives the customer information to work with, without pretending to know their preferences for certain.

Judgments like these can become data for further training. In one approach to reinforcement learning from human feedback, or RLHF, human evaluations are used to train a reward model, which then helps guide adjustments to the model producing the answers.

But Emma also has to think about the judging criteria.

If she always rewards answers that make customers happy on the spot, Alex might learn to agree too readily.

A customer says:

“The most expensive drink must be the best.”

Alex might reply:

“Absolutely!”

An answer that earns praise is not necessarily well supported.

**The way answers are evaluated helps shape the kinds of responses the system will favor.**

## 7. Opening day and the instructions behind the counter

On opening morning, Emma puts up a set of instructions behind the counter:

> You are serving customers at Corner Cup.
>
> Be clear and polite.
>
> Ask questions when a request is unclear.
>
> Get prices and stock information from the café’s system.
>
> Do not make promises the café has not confirmed.

Beside it is today’s notice:

> We are out of oat milk.
>
> Lemonade is on special.
>
> We close at six this evening.

This information is supplied while the café is operating.

Emma does not necessarily need to run another round of training to make it available.

The instructions behind the counter represent **system instructions**. The daily notice provides additional information about the current situation.

Alex is still Alex. But serving somewhere with a different menu, role, and set of rules could lead to different answers.

Learned capabilities are being used under particular conditions.

## 8. A customer arrives, and context takes shape

Claire walks in.

“Guess what I’m having today.”

That is the customer’s request.

But when Alex prepares to answer, more than that one sentence may be available:

- The café’s instructions.
- The current menu.
- Ingredient availability.
- What Claire has just said.
- Her order history, if the system has retrieved the right record.

The information supplied for processing forms part of what we call **context**.

Clothing and tone of voice can also feature in this story, but there has to be a way for that information to enter the system. A system that accepts images or audio can process those inputs. A text-only system would need a written description.

Information existing somewhere in the world does not mean it is already in the context.

Claire might have changed her preferences last week.

If the café has not learned about that change, her old order history could still lead Alex to suggest something she no longer wants.

## 9. Does the color of her shirt help predict her order?

Claire is wearing a blue shirt.

She is carrying a black bag.

She usually drinks lattes.

And she has just said:

“I want to avoid caffeine today.”

Those details do not contribute equally to suggesting a drink.

Suppose that, in the data and conditions we are considering, shirt color adds no useful information for predicting an order. Alex might rely on it less.

Order history is more useful.

But Claire’s new request means her usual choice needs to be reconsidered.

We could illustrate this by placing pieces of information around the employee: the shirt color fades, the order history becomes clearer, and the phrase “avoid caffeine” is highlighted.

That gives us an intuitive way into **attention**. In a Transformer, information across positions is combined using weights that depend on the representations of the input.

The illustration helps convey the idea of giving information different emphasis. It is not a direct view into the model’s thoughts.

Then Emma changes the notice:

> “Today, anyone wearing blue gets a discount on lemonade.”

Now shirt color may become a useful signal.

How relevant a detail is depends on the task and the relationships present in the context.

## 10. “I remember you” can mean different things

Alex says:

“You usually have a latte, right?”

Claire nods.

But where did that information come from?

Claire might have just said:

> “I have a latte every day.”

Alex only needs to use the sentence that was just supplied.

Or the system might have found Claire’s account, checked her order history, and passed that information to Alex.

This is **retrieval**: bringing in information from outside the model to help generate an answer. Retrieval-augmented generation, or RAG, combines a generative model with retrieved information in this way.

From the customer’s perspective, either situation can feel like:

> “The employee remembers me.”

But the information is being stored and supplied differently.

That difference has practical consequences.

If Claire’s record gets confused with someone else’s, Alex may speak very naturally about preferences Claire has never had.

If the history is out of date, the answer may reflect the Claire of several months ago.

## 11. One new sentence can change the conversation

Alex suggests a drink.

Claire shakes her head.

“I don’t like that one. I’d like something a little tart, and not too sweet.”

The new sentence becomes part of the context.

Alex switches to suggesting lemonade and asks about sweetness.

There is no need to close the café, send the employee back to training, and only then resume service.

The additional information has changed the conditions under which the answer is produced.

Suppose Claire gives an example:

> “The last one was still too sweet. The one the week before was closer to what I like.”

Those examples help clarify what she means by “not too sweet.”

This is where we introduce **in-context learning**: the model uses examples or instructions supplied while it is processing a request, without necessarily changing its trained parameters.

So we need to keep three things distinct:

**Using information in the current conversation.**

**Storing information so it can be retrieved next time.**

**Using data in a training process to adjust the model.**

All three can change later answers. But they work through different mechanisms.

## 12. How does an answer take shape?

Claire hears Alex say:

> “Would you like to try lemonade with less sugar?”

To the listener, that is a complete sentence.

For the kind of autoregressive language model we are discussing, the output is built progressively.

The model calculates possibilities for the next token based on the context available. Once a token is selected, the newly generated text becomes part of the conditions for producing the next one.

Imagine the reply appearing on a screen, piece by piece.

Choices made near the beginning influence what can follow.

Alex might begin with a suggestion:

> “You could try…”

Or with a question to clarify the request:

> “Would you prefer…”

In either case, the reply is being generated from the available information and learned relationships.

It is more than pulling a complete, ready-made sentence from a drawer.

## 13. When an answer sounds right but has not been checked

Another customer, Daniel, asks:

“Do you still have oat milk?”

Alex knows that an oat milk latte appears on the menu.

In many familiar situations, the reply might be:

> “Yes, we do.”

But a drink appearing on a menu does not establish that its ingredients are in stock right now.

If Alex simply says yes, the answer may be fluent, grammatical, and factually wrong.

This gives us a situation for explaining **hallucination**: the system generates false or unsupported information and presents it as though it can be trusted.

Emma asks Alex to check the stock.

The system returns:

> Oat milk: out of stock.

Alex answers:

“We’re out of oat milk at the moment. Would you like me to check the alternatives?”

The difference is that the reply has now been informed by something that can be checked.

## 14. The employee and the tools behind the counter

Daniel orders two drinks and asks:

“How much is that with today’s discount?”

Alex can use the checkout tool.

The tool receives the items and the discount conditions, calculates the total, and returns the result.

Alex uses that result to answer the customer.

If the system is also tasked with placing the order, it can send a request to the sales software, receive a status, and confirm what happened.

The sequence begins with receiving a request, identifying missing information or an action to perform, calling a tool, getting the result, and then producing the next response.

At this point, something becomes clear:

Alex is not the whole of Corner Cup.

The café also has data stores, checkout software, an order system, and rules for connecting them.

An employee who can answer well still needs the right connections to the right tools to perform those tasks.

## 15. When the conversation outgrows the workspace

Claire stays for a long time.

She talks about her drink preferences, asks for a recipe, tells a story about a trip, and then changes her order.

Imagine Alex working at a desk with limited space. Each piece of information is a sheet of paper placed on it.

The more sheets arrive, the harder it becomes to keep everything in view.

That is our image for the **context limit**.

The system may keep the most recent material, summarize earlier parts, or save information so it can be retrieved when needed.

But summarization can lose details.

If the summary keeps:

> “Claire likes mildly tart drinks.”

but leaves out:

> “Claire has asked for no cow’s milk.”

then an important piece of information is no longer in the material being used.

Claire might say:

“I already told you!”

She is right.

But information that appeared earlier and information available in the current processing step can be different.

## 16. After a day of service, what should change?

After closing, Emma reviews what went wrong.

Sometimes Alex talked for too long.

Sometimes the system retrieved the wrong customer.

Sometimes the stock information had not been updated.

Sometimes a request was vague, but Alex guessed instead of asking.

Emma cannot fix all of these problems in the same way.

Incorrect stock information calls for a better update process.

Retrieval mistakes call for changes to how records are found.

Unclear instructions call for clearer guidance.

A recurring pattern of poor responses may need an appropriate round of training.

Customer feedback can be saved, evaluated, and used for later improvements.

But a compliment or correction during a conversation does not automatically mean the model has just been retrained.

The café operates a system with several parts. The final result depends on how those parts work together.

## 17. So what is an LLM, seen this way?

Now return to Claire’s question:

“Guess what I’m having today.”

We have covered a great deal to understand one short answer:

The data collected before opening.

The relationships learned during training.

Examples shaping how customers should be served.

The criteria used to evaluate answers.

The café’s instructions.

Information the customer has just supplied.

Retrieved order history.

Results from tools.

And the reply as it is being generated.

**If we package learned capabilities into a mechanism that can receive context and produce output, we can view an LLM as a model that generates responses conditioned on the information available.**

“Conditioned” means that its response depends on what the model receives, the relationships it has learned, and the output it has already produced.

For the kind of text-generating model we are discussing, this happens piece by piece. The model uses the available context and the text already written to calculate what might come next. Each selected piece adds to the conditions for the next step.

That processing is shaped by parameters learned during training. We can think of them as internal values that help determine how information is processed and combined.

Those parameters are not a set of written house rules. Nor are they simply a list of questions paired with answers.

In the café, Alex represents that core.

**Corner Cup as a whole—with Alex, customer histories, the menu, the checkout tools, and the service workflow—represents an application built around an LLM.**

Everything from preparing data and training to testing, opening, and improving the café represents **the process of building and operating that system**.

This distinction helps us identify what we are observing.

When an assistant answers better because it has retrieved a new document, the change may be in the information source.

When it answers differently because a customer adds a requirement, the change is in the context.

When it receives further training, the model’s parameters may change.

Three different routes can all produce different outputs.

## 18. The same question, different conditions

The next day, Claire walks into Corner Cup again.

The same blue shirt.

The same black bag.

The same question:

“Guess what I’m having today.”

But this time she adds:

“I slept well last night. I’ll have my usual.”

If the system has the right history, Alex may suggest a latte.

Without that history, Alex needs to ask what her usual is.

If the ingredients have run out, the answer has to change again.

The opening question is the same, but the conditions for producing a response are different.

So, to understand an answer from a system using an LLM, we can follow a few concrete questions:

**What was it trained on?**

**What information is it receiving right now?**

**Is it using retrieved information?**

**Has it checked anything with a tool?**

**And what instructions are guiding the response?**

Claire hears Alex suggest exactly what she wants.

“How did you know?”

From the customer’s side, it may feel like a perfectly natural moment.

From the system’s side, it is the result of a process: **learned capabilities are brought to bear on a particular context, combined with the information available, and used to produce a response.**

That is what the café helps us see in an LLM: **a model that generates output under particular conditions, operating within a system that can supply additional information, tools, and feedback loops.**
