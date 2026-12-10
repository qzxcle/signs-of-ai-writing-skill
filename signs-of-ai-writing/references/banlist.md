# Banlist

Strict rules for prose you write or revise. Everything in this file is banned in your own drafts. There are four exceptions and no others:

1. The user, or the house style you were given, explicitly asks for something on the list.
2. The words are inside a quotation of text you are reviewing or citing.
3. The passage is code.
4. The entry itself allows a literal sense ("the whole team came", a load-bearing wall).

A phrase being common in human writing is not an exception. Neither is how often it already appears in work that was published before: those uses are a backlog to fix.

The list adapts Claudisms (https://claudisms.ai), a public-domain catalog of the phrases and sentence patterns that give Claude's writing away, and merges it with the writing rules in SKILL.md. Claudisms is a practitioner's banlist built from editing real drafts, not a corpus study. For your own writing that makes no difference: the rules are hard. For reviewing someone else's text it does: a hit here is one more sign to weigh, never proof.

## How to use this file

1. Read it before drafting anything longer than a few paragraphs.
2. After drafting, run the checker from the skill's folder:

   ```bash
   python3 scripts/check_tells.py draft.md
   ```

   Fix every `ban` hit. Read every `check` hit in context and rewrite it unless an allowed literal sense applies. Run it again until no `ban` hits remain.
3. Read the draft once more for the entries marked "eye only", and for any banned construction with a new word in the slot. The script matches literal phrases. It cannot see "the whole [new noun]", an invented ranking, or a closing line that restates the thesis.

Most entries come down to two tests.

The first is the cool-people rule, as Claudisms puts it: cool people don't need to tell people they are cool. Don't tell the reader what to think of something (that it matters, deserves attention, is the right answer, is honest or interesting). Say the thing and let it show its own value. Entries below call this a value claim.

The second is the drawing test for metaphors: could a reader draw what the sentence claims is happening? A word "doing the work", a risk that "lives" somewhere, an idea you "hold": no. Replace the image with the plain statement.

Each heading below is the rule id the checker prints.

## Reflective poses and invented journeys

These dress a plain observation up as a moment of reflection or a discovery. The fix is almost always the same: cut the frame and state the thing.

### sit-with

"sit with", "worth sitting with", "sitting with", "a hard thing to sit with", "sit with that".

Sounds thoughtful and says nothing. Write the plain thing ("hard to shake", "hard to get past") or state the feeling.

### arriving-at

"arriving at", "keep arriving at".

False depth. It often pairs with "the question I keep...". State the thing directly. Don't swap in "keep coming back to", which is banned in its own right.

### coming-back-to

"coming back to", "keep coming back to", "keeps coming back to", "I keep coming back to", "the word I keep coming back to", "the idea I keep coming back to", "the question that kept coming up", "the question that keeps coming up", "the question I keep coming back to".

Frames a thought as a recurring one so it seems weightier. Ask the question or state the idea. "What keeps coming up" as a plain sentence opener, without the "the question that..." cleft, is allowed. Literal returns ("coming back to the office") are fine.

### keep-noticing

"what I keep running into", "what I keep noticing", "where I keep landing".

The same cleft with a different verb, and it stages a history of noticing that was never described. The verb alone is fine ("I ran into a wall"); the cleft is the tic. Write "There's no shortcut to production quality", not "What I keep running into is that there's no shortcut to production quality."

### brings-back

"which brings me back to", "brings me back to", "that brings us back to".

Narrates circling back. Make the next point.

### where-i-landed

"here is where I landed", "where I landed", "here's where I come down".

Narrates the act of reaching a conclusion. State the conclusion.

### discovery-arc

"the thread I didn't plan but can't unsee", "the thing I didn't plan but keep noticing", "I didn't set out to X, but", "I didn't plan it, but", "what I didn't expect to find".

Stages a small story of stumbling onto an insight, so the observation borrows weight from the journey. A set of pieces is not a story about the author discovering something. Write "Every one of these depends on the same decision", not "The thread I didn't plan but can't unsee: every one of these..."

### cant-stop-thinking

"I can't stop thinking about".

False intimacy. Say what you think about it.

### false-resonance

"hit a nerve", "struck a nerve", "stuck with me", "stayed with me", "struck a chord", "it really landed for me".

Generic borrowed reactions in place of the real one. "Hit a nerve" and "struck a chord" can also smuggle in a wounded or negative feeling that may be wrong. Say exactly what the reaction was: "interesting, relevant, and something I could act on".

### got-me

"the thing that got me", "what got me was", "the thing that got to me", "the thing that hooked me".

Two tics at once. It crowns a single item when there is rarely just one, and "got me" invents a reaction the writer never stated. Say what the reaction was (liked it, appreciated it, was surprised by it) and don't anoint one item.

### chest-placement

"in the same chest", "in my chest", "in the chest", and any gut or ribcage placement of an emotion.

Physical placement for a feeling. Name the feeling: "both at once", "I felt both".

### stays-yours

"stays yours", "stay yours", "what stays yours", "that part stays yours", "the rest is yours", "yours to keep", "yours to own", "yours to decide", "the part that stayed mine", "the part that stayed X".

A warm, proprietary glow in place of saying what the reader does. It turns up in marketing and bio copy ("what it changes, what it doesn't, and what stays yours"), which is how it leaks into prose. Write "you decide what done means", "you make the call", "you set the standard", "the review is on you". For the past-tense "stayed mine" version, say what you did or kept. Literal possession ("that laptop is yours") is fine.

### nobody-handed

"nobody handed", "nobody handed you that", "nobody handed it to you", "no one handed you", "nobody gave you that".

Denies help nobody claimed, so the achievement sounds bigger. It invents a version of events only to knock it down, and flatters the person in the same breath. Say what the person built and let the work show where it came from.

### want-you-to-see

"what I keep wanting people to see", "what I want you to see", "what I want people to take away".

Readers don't care what the author wants them to notice. The substance shows it or it doesn't. Make the point.

### leave-you-with

"what I'd leave you with", "I'll leave you with", "leaving you with", "what I want to leave you with".

Announces the parting thought. Say it.

### seen-this-movie

"we've seen this movie before", "we have seen this movie before", "seen this one before", "we have stood here before", "we've been here before", "we keep meeting it", and variations.

A tired cliché posing as wry recognition, with a knowing narrator's gravitas. State the precedent or give the example.

## Value claims

Each of these tells the reader that something deserves attention, is correct, is useful or is interesting, instead of showing it.

### worth-x

Every "worth [X]" construction: "worth noting", "It's worth noting that", "worth talking about", "worth sitting with", "worth asking", "worth a look", "worth it", "worth the", "worth drawing", "worth making", "worth examining", "worth considering", "worth exploring".

If "worth" is there to say that something deserves attention, effort or consideration, cut it and let the thing demonstrate its value. Prices and "net worth" are fine.

### this-matters

"because it matters", "this matters", "and that matters", "why this matters", "the distinction matters because".

Tells the reader what to value before they've decided. Say the thing. (The Wikipedia guide reports models editorializing about why "this distinction matters" since mid-2026.)

### right-x

"the right time", "the right question", "the right way", "the right answer", "the right tool".

Asserted correctness dressed up as a conclusion. Questions that contain "right" ("are these the right ones?") are inquiries, not assertions, and are exempt.

### the-point-is

"the point is".

Throat-clearing. Make the point.

### useful-frame

"useful", "the useful thing", "what's useful", "here's the useful part", whenever it announces usefulness ("the useful thing she does is").

Labels the value. Cut the label and state the thing; a useful thing shows itself. "A useful tool" describing an object plainly is fine.

### honest

"honest", "honestly", "the honest version", "the honest version is...", "an honest snapshot", "an honest breakdown", "to be honest".

Calling one of your own statements honest implies the others aren't. Write as though everything is honest by default. Describing a third party or an outside state is fine ("an honest accounting" of someone else's reporting, "be honest with yourself"). In spoken scripts it is louder still.

### the-tell

"the tell", "that's the tell", "the tell is".

Poker diction that presents an observation as a secret giveaway the writer cleverly spotted. Say what the thing shows. Instead of "The song is the odd one out, and that's the tell", say why the song differs.

### judging-interesting

"the most interesting part", "the least interesting thing", "what's interesting here is".

Haughty. Let the reader decide.

### great-question

"Great question", "I love that you asked".

Preamble flattery. Answer.

## Crowns, totals and absolutes

These inflate one true thing into the only thing, the best thing or everyone's thing. They are versions of a broader aversion to absolute framing (always, never, every time).

### whole-x

"the whole game", "that's the whole game", "the whole ballgame", "that's the entire point", and every phrase built the same way: "the whole [X]", "the entire [X]", "the whole point of [Y]", whatever the noun ("the whole lesson", "the whole story", "the whole job", "the whole thing", "the entire diagnosis", "the whole metric").

Nothing is literally the whole game. It announces magnitude instead of demonstrating it. Say what the thing does or unlocks and let it stand at its real size. The checker bans common nouns and flags the rest; a new noun in the slot is the same tic, so catch it by eye. Literal totality ("the whole team came") is fine.

### only-x

"the only thing that matters", "the only thing that changed", "the only thing that mattered", "the only thing that happened", "the only X that [verb]".

Claims nothing else was involved. That is often false on its face, since other things plainly changed too, and even when true it crowns one factor for drama. Write "what differed was the tone", not "the only thing that changed was the tone". A new verb in the slot needs the eye.

### crowned

"the one that surprised me most", "what struck me hardest", "the part that stuck with me most", "because it surprised me most", "if I had to pick one", "the best thing you can do is", "the one that pays off most", "where AI helps most", "helps most", "the most X you can get", "the one that [verb]". Spoken forms: "my favorite detail in the entire pile", "the most interesting thing about this", "the best record on the panel".

Collapses a set into a single dramatic peak, which is binary thinking dressed as a recommendation. The ranking is usually invented, and it demotes everything else without saying why. Present each thing on its merits ("One example.", not "the example that surprised me most"). If one item does come first, give the reason, not the crown. Aloud it is even more conspicuous, because a listener can't skim past it. A new noun or verb in the slot reads the same, so this one also needs the eye.

### hits-hardest

"hits hardest", "hits the hardest", "lands hardest", "lands the hardest", "strikes hardest", "strikes the hardest".

A dramatic-impact intensifier. Write "is most exposed", "is most affected", "shows up first", "is most replaceable".

### catastrophize

"wreck", "wrecked", "destroy", "shatter", "obliterate", "blow up", for a measured effect.

Match the verb to what happened. A one-point drop on a seven-point scale "made the work worse"; it didn't wreck it. Literal destruction is fine.

### what-moved

"what moved is", "what actually moved", "what changed is the", and relatives such as "the shift is", "the unlock is".

A cleft that gives one verdict on a many-part change, using a motion image the sentence hasn't earned. It is almost always narrower than the truth. Describe the change at its real size: "you no longer start at a blank page, and it keeps you inside the method while you work".

### false-consensus

"the failure nobody plans for", "the question nobody asks", "what everyone does and nobody says", "the thing everyone does and nobody writes down".

Asserts a universal to manufacture insight: if nobody plans for it, the writer is the one who sees. Plain factual uses are fine ("nobody reacts", "a wiki page nobody opens"). Test: if cutting "nobody" leaves the sentence true and only duller, it was the tic. State the finding: "The failure happens at a boring moment."

### falsifiable-absolute

"nobody has revisited it", "nobody is doing this", "and no one has".

An absolute the reader can disprove from their own experience costs more credibility than the emphasis buys. "That assumption is no longer true, and nobody has revisited it" is false as soon as one organization has fixed it. Name the split instead, which is also the stronger claim: "a few have rebuilt those rules deliberately; most have not looked at them since." Use the absolute only when the universal is itself the finding and you can defend it. Watch density as well: eight uses of "nobody" in 570 words reads as a tic even if each is defensible. Keep to about one per page; the checker flags more than one per 500 words.

### most-people

"most people", "most people I've talked to", "the people I've watched", "everyone I've worked with", "in my experience, most teams", "a lot of folks", "nobody I know".

Invented observation, the writerly version of "people say". Two failures stacked: it credits a claim to a crowd nobody can check, and it fabricates a first-person history of watching or asking people. Unless the observation was actually made or appears in the source material, it doesn't exist, and softening it ("many people", "a lot of the time") doesn't rescue it. Cut the sentence or make the point without a crowd behind it. If it didn't happen, it can't go in.

### settled

"settled", "isn't settled", "not settled yet", "nobody has settled", "unsettled", "a settled question", "a question we thought was settled", "reopens a settled question", "back into an open one".

Banned as a word, in every form. Two moves hide behind it, and both manufacture drama. One claims a prior agreement has come undone, though the agreement is never stated, so the reversal is invented. The other, common in AI writing about AI, announces that a question is open and nobody has worked it out, which flatters the writer for standing at the edge of something big and tells the reader how unresolved to feel. Write "it raises a new question", "we have not worked out X yet", "people disagree about X". For literal senses pick another verb too: "paid the bill", "moved to Ohio".

## Borrowed metaphors

Verbs and nouns lifted from physics, engineering, finance, the body or a staged scene to make a plain relationship sound weightier. Literal use is fine in every case; the tic is the metaphor. Apply the drawing test.

### physics

"physics", "different physics", "rules of physics", "the physics of".

Pseudo-scientific grandeur. Write "how it works" or "the conditions". When the subject really is physics, run the checker with `--ignore physics`.

### shape

"shape", as in "the shape of the experience", "shape of the time", "the shape of the trend".

Used constantly. It almost always means "how it feels", "the structure" or "the direction". Say which.

### lives

"lives", for abstractions: "the risk lives somewhere specific", "the work lives at the operator level", "the tension lives in the gap".

Write "is", "happens" or "shows up".

### engine

"the engine", for what drives value: "the challenge function is the engine", "tension is the engine of growth", "that dynamic is the engine".

Write "what works", "what makes companies sharp", "the productive part", or cut the sentence and let the ones around it stand.

### hold

"hold", "holding", for thoughts, lines, tensions or ideas: "holding them at the same time", "the line it holds", "hold that thought".

Treats an idea as an object gripped in the hand. Write "believing both at once", "the rule it keeps", "both are true".

### carry

"carry", "carries", "carrying", for ideas, arguments, costs or sections. Two forms, both banned. The instruction to the reader ("carry this with you", "the thing to carry forward", "what I'd ask you to carry") means "remember" or "keep in mind". Abstract agency ("that carries two costs", "the sentence carries the weight", "the framing carries the argument") means "there are two costs" or "the argument only works because of the framing". Say the plain version.

### moves

"moves", "moving", for things that don't travel: "the class's attention moves onto you", "the argument moves from one thing to the next", "the conversation moved somewhere else".

Say what happens: "the class stops listening to the teacher and looks at you", "the next section is about X". A kid moving to the back of the room is fine.

### points

"points", "pointing": "both costs point the same direction", "the evidence points toward", "everything is pointing at the same conclusion".

Lets the writer imply a conclusion without stating it. State it: "both of them make a kid less likely to ask". A person pointing, and "point" as a noun, are fine.

### pointed-at

"pointed at", "point it at", "aimed at".

Treats a tool as something you sight and fire, then stops. "Pointed at decisions with consequences" never says what the tool does to the decision, so it reads as vivid and says little. Swapping "pointed at" for "aimed at" fixes nothing. Say the action: used on, run against, given, turned loose on, sold into, or the plain verb for whatever happens.

### rides-along

"rides along", "rides on", "riding along": "a summary rides along", "the risk rides on the decision".

Write "comes with it", "with a summary attached".

### hands

"hands", "hands you", "hands it back": "the moment the AI hands you something", "what the model hands back".

Stages the output as an object passed across a table. Write "gives you", "produces", "returns", "comes back with".

### hand-waving

"hand-waving", "hand-wave it", "hand-waved it", "a wave of the hand", "waves it away", "waves the question away".

A gesture in place of what was skipped and why skipping it was wrong. State what went unanswered: "they never say how", "the strongest argument against it goes unanswered", "the number is asserted and never sourced".

### doing-the-work

"doing the work", "the word was doing the work", "X is doing the work here", "doing the heavy lifting", "carrying the argument", "holding the sentence up", "the noun is doing all the lifting".

Personifies a word, sentence or idea as an employee. It shows up constantly in writing about language and arguments. Say what happened: "the sentence only sounded smart because of the word", "take the word out and nothing is left". People doing actual work are fine.

### earns-keep

"earns its keep", "earn its keep", "earning its keep".

A hired-hand idiom that gives a plain point an air of tough judgment. Say what the thing does: "Claude checks each number and tells you when one is wrong", not "this is where Claude earns its keep".

### load-bearing

"load-bearing".

An engineering metaphor turned tic. Say which part the argument depends on. Literal walls and beams are fine.

### substrate

"substrate".

A borrowed science noun for "the base layer" or "what everything else builds on". Sounds precise and says little. Name it: the notes, the files, the meeting history. Literal chemistry and biology are fine.

### compounds

"compounds", "compound", "compounding": "the advantage compounds", "trust compounds", "it compounds over time".

Finance borrowed as a grand word for "builds". Write "builds", "adds up", "grows", or describe the mechanism. Real compounding, like interest, is fine.

### turns-on

"turns", "turns on", as a pivot: "the sentence turns on the word", "it all turns on trust".

Write "depends on", "comes down to", "is about". Keep "turns" for navigation and switches.

### names

"names" as a verb ("names the move", "names the question", "names what's at stake"), and "naming", "naming that", "naming it" as an opener ("Naming that changes what you expect", "Naming the phase is the first step").

Writerly diction. Write "says directly", "spells out", "calls it what it is", "recognizes", or cut the frame and state the consequence.

### surface

"surface" as a verb: "surface the insight", "surface a pattern".

Corporate and vague. Write "find", "show", "flag", "bring up".

### quieter-louder

"quieter", "louder", about writing or argument: "a quieter version of the same thing", "the louder claim".

Opaque to readers. Write "less explicit" or "more direct".

### quietly

"quietly", for a creeping change ("removes that step quietly", "shifts quietly", "erodes quietly") or an understated act ("what they quietly refuse to use", "quietly dropped support").

The first sense asserts that nobody noticed, with no evidence that anyone failed to. The second credits an ordinary decision with a discretion nobody claimed and flatters the writer for spotting it. Say what happened, or cut the adverb. The Wikipedia guide also lists "quietly" among words newer models overuse.

### reaching-for

"reaching for", "reach for", "reaches for", "reaching", for grasping at an effect: "reaching for gravitas", "reaches for a vivid metaphor".

Write "wants", "goes for", "tries for", or state what happens. Literal reaching and ordinary senses ("reach out", "reach a conclusion", "audience reach", "reach parity") are fine.

### bumped-into

"bumped into".

Sounds casual and reads as a tic. "Three things I ran into" is the plain choice. Literal collisions are fine.

## Announcers and throat-clearing

These tell the reader what is coming, or how to feel about it, before delivering it.

### here-it-gets

"Here's where it gets interesting".

Lecture-hall framing that skips ahead without earning the turn. Deliver the turn.

### epiphany-announcer

"Here's the analogy that clicked for me", "Here's the moment that hit me", "Here's the thing that landed", "Here's the part that stuck".

Announces incoming insight and adds self-narration on top. Open with the analogy, the moment or the thing.

### this-is-where

"This is where X comes in".

Lecture-hall framing. Introduce X when the text needs it.

### throat-clearing

"It's important to note that", "It's crucial to remember", "When it comes to...", "At its core...", "Let's break it down", "It cannot be overstated", "It goes without saying".

Delays or inflates the point. Delete the frame. A real caveat becomes a plain, sourced statement.

### signposting

"Let's explore", "Now let's turn to", "Moving on to", "Let's dive in", "Let's take a closer look".

Make the next point. Headings handle the rest.

### announce-structure

"I'm going to make three points", "In this section, we will discuss...".

Trust the reader to follow. Make the points.

### restate-question (eye only)

Restating the question before answering it. Answer.

### sweeping-opener

"In today's rapidly evolving X...", "In an era of...".

Start with the specific claim.

### summary-speak

"Reflecting a broader trend toward", "Marking a significant shift in".

Say what happened. Leave the trend out unless a source makes the claim.

### conclusion-frame

"In summary", "In conclusion", "To sum up", a "Conclusion" heading, or a closing sentence that restates the paragraph it ends.

End when the content ends. See "Section-ending summaries and conclusions" in SKILL.md.

### one-liner-close (eye only)

A closing one-liner that restates the thesis. Over-formula. Sometimes the piece just ends.

### false-modest

"I want to be careful here", "with appropriate caveats".

Usually a hedge, not care. State the caveat itself, or drop it.

### vague-stakes

"the question is coming", "the conversation is going to happen", "the reckoning will come".

Gestures at stakes without naming them, so the reader has nothing to grip. Name the question, the conversation or the event.

### visibility-framing

"the line will be harder to ignore", "the gap will become more visible", "the difference will be clearer".

When describing how something changes a field, outcome language (who survives, what disappears, what builds up) says more than visibility language. Use outcomes when the stakes are real.

## Vocabulary

### corporate

"at the end of the day", "double-click on", "unpack", "leverage" (verb), "lean into", "lean out", "throughline", "lessons learned", "paradigm shift".

Corporate filler and tired buzzwords. Use the plain word: "use" for leverage, "explain" or "look at" for unpack. Unpacking a suitcase and financial leverage (the noun) are fine.

### consultant

"pressure-test", "right-size", "north star", "true north", "strategic imperative".

Consultant phrasing. Write "test", "resize", "goal", "priority".

### mckinsey-structure

"three things to know", "key takeaways", and neat bullet summaries at the end.

Structure borrowed from consulting decks. Let the content decide the structure, and stop when it ends.

### hype-vocab

"underscore", "underscoring the importance of", "foster", "shed light on", "pave the way", "pivotal", "plays a pivotal role", "transformative", "game-changing", "groundbreaking", "cutting-edge", "robust", "seamless", "intricate", "comprehensive", "holistic", "navigate" (figurative), "realm", "landscape" (figurative), "testament", "is a testament to", "delve", "dive into", "harness". From the vocabulary table in SKILL.md: "tapestry", "boasts" (meaning "has"), "showcase", "meticulous", "interplay", "garner", "bolster", "vibrant", "crucial", "enhance", "highlight" (verb), "additionally", "valuable", "enduring", "align with", "multifaceted".

Hype adjectives and tech-press words that look substantive and say nothing. Don't swap synonyms ("pivotal" to "key"); rewrite the sentence around the fact. The checker reports words with common literal senses (foster care, a dog's harness, a landscape painting, the underscore character) as `check`.

## Punctuation and formatting

### em-dash

The em dash (`—`).

Banned outright. Models use it as an all-purpose connector far more than people do. Use a comma, a colon, parentheses or a new sentence. The checker also flags a double hyphen or a spaced en dash used the same way.

### stacked-dashes

More than one dashed aside in a sentence, whatever the dash.

A rhythmic tic. One aside at most; prefer none.

### emoji

Emoji anywhere: articles, newsletters, post blurbs, share text, headlines.

Banned with no exceptions, including where LinkedIn convention invites them, and especially the arrow or pointing hand under a "read more" line. Let the words supply the energy. A glyph telling the reader where to look or how to feel is a value claim.

### arrow-glyph

Arrow characters used as decoration or a call to action ("Read more →").

Part of the emoji ban. Arrows inside code, diagrams or keyboard instructions are fine, which is why the checker reports them as `check`.

### horizontal-rule

`---`, `***` or `___` as section dividers.

Multi-section pieces use headings. A bare divider is structure that gives the reader no orientation. YAML front matter is exempt.

### bold-label-list

List items that open with a bold label and a colon, then a sentence (`- **Speed:** It runs fast.`).

The most recognizable AI list pattern. Avoid it even when bullets are appropriate: write plain items, or prose.

### title-case

Title Case In Every Heading.

Use sentence case unless the house style says otherwise. Proper nouns keep their capitals; the checker can't tell them apart, so it reports `check`.

## Sentence patterns

### negative-parallelism

"It's not just X, it's Y", "Not only X, but Y", "This isn't about X. It's about Y.", "X isn't merely A; it's B", "It's not a bug, it's a feature."

The most-cited AI tell. Banned outright. State the positive claim. This family is wider than the "the question that..." cleft above.

### staccato-negation

"No X. No Y. Just Z.", "Not a career, not a body of work, just a viral moment."

A sub-form of negative parallelism. Banned outright.

### staccato-run

Four or more short declaratives in a row with no variation.

Short sentences work as punctuation, and punctuation needs longer sentences around it. Mix lengths. The checker counts sentences of seven words or fewer.

### rule-of-three (eye only)

Compulsive triplets of adjectives or parallel phrases. Not every list has three items. See "Rule of three" in SKILL.md.

### elegant-variation (eye only)

Renaming the same person or thing in every sentence to avoid repeating a word. Repeat the name. See "Elegant variation" in SKILL.md.

### hyping (eye only)

Stakes, metaphors or cosmic framing where plain would be stronger. Most entries in this file are special cases of it.

## Spoken word

For scripts, podcasts and dialogue. The prose rules apply too, and three are more conspicuous aloud because a listener can't skim past them: crowned superlatives (`crowned`), "the whole [X]" (`whole-x`) and "honestly" as a self-qualifier (`honest`).

### cross-voice-echo (eye only)

Two speakers stating the same substantive point back to back in different words ("So nothing here is theoretical." / "Very little of it is theoretical.").

Emphasis to the writer, padding to the listener. One idea, one speaker, once. Short backchannels ("Right.") are fine; a rephrase that adds nothing is not.

### sprinkled-disfluency (eye only)

"um", "uh", "you know", "right?" seeded evenly across turns, especially short ones.

Real fillers cluster at moments of heavy planning and are spoken softly. A typed one gets rendered at full energy, so it lands about twice as loud. Put a filler only mid-passage in a turn of three or more sentences, or in one long complex sentence. Never on a one-liner, a question or a backchannel. Fewer is better.

## Rules from the main catalog

The checker also enforces writing rules from the Wikipedia-based catalog. Their explanations are in SKILL.md:

| Rule id | Section in SKILL.md |
|---|---|
| significance | Inflated significance, legacy and broader trends |
| trailing-ing | Superficial analysis |
| promo | Promotional, brochure-like tone |
| associated-with | Vague connection or association |
| vague-attribution | Vague attributions and overgeneralized opinion |
| notability-talk | Canned emphasis on notability, coverage and attribution |
| source-hedging | Hedging about missing sources, and speculation to fill the gap |
| challenges-formula | Formulaic "challenges" and "future outlook" endings |
| false-range | False ranges |
| assistant-residue | Chatbot leftovers |
| placeholder | Chatbot leftovers (unfilled templates) |
| artifact | Markup and tool artifacts |

## Credits

Adapted from "Claudisms: a living banlist of AI-writing tells" (https://claudisms.ai), released into the public domain under CC0 1.0. Its entries are regrouped by family, merged where two covered the same phrase, given rule ids and lightly reworded. A few replacement examples were changed because they used phrases the list itself bans. The "imported from external AI-writing references" section of Claudisms, which draws on Will Francis's "How to Stop Claude Writing Like an AI", Wikipedia's "Signs of AI writing" and a Washington Post analysis of ChatGPT messages, is merged into the families above.
