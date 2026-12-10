#!/usr/bin/env python3
"""Check a draft against the signs-of-ai-writing banlist.

Matches the literal phrases and simple patterns listed in
references/banlist.md, plus the chatbot artifacts listed in SKILL.md.
It cannot judge meaning, so a clean run is not a pass: read the draft
once more for the entries marked "eye only" in references/banlist.md.

Usage:
    python3 check_tells.py draft.md [other.md ...]
    python3 check_tells.py - < draft.txt

Severity:
    ban    the banlist forbids this form outright; rewrite it
    check  the word also has legitimate literal senses; read it in context

Fenced code blocks, inline code, link targets, bare URLs and YAML front
matter are skipped (artifact rules still scan everything).

Exit status: 1 if any ban hit was found, 2 on a usage or file error, else 0.
Needs only the Python 3 standard library.
"""

import argparse
import bisect
import re
import signal
import sys
from dataclasses import dataclass

BAN, CHECK = "ban", "check"
RANK = {BAN: 2, CHECK: 1}


@dataclass
class Rule:
    id: str
    severity: str
    pattern: "re.Pattern"
    hint: str
    raw: bool = False  # scan every raw line, code and front matter included


@dataclass
class Hit:
    rule: str
    severity: str
    line: int
    col: int
    start: int
    end: int
    text: str
    hint: str
    structural: bool = False


RULES = []


def rule(rule_id, severity, pattern, hint, raw=False, flags=re.IGNORECASE):
    RULES.append(Rule(rule_id, severity, re.compile(pattern, flags), hint, raw))


# ---------------------------------------------------------------------------
# Reflective poses and invented journeys

rule("sit-with", BAN,
     r"\bworth sitting with\b|\ba hard thing to sit with\b"
     r"|\b(?:sit|sits|sitting|sat) with (?:that|this|it)\b"
     r"|\bsit(?:s|ting)? with the (?:discomfort|tension|question|idea|feeling|uncertainty)\b",
     "Reflective pose. State the feeling or the plain thing.")
rule("arriving-at", BAN, r"\b(?:keep|keeps|kept) arriving at\b",
     "Pseudo-reflective verb. State the thing directly.")
rule("arriving-at", CHECK,
     r"\barriv(?:e|es|ed|ing) at (?:the (?:same|question|idea|point)|a (?:question|place where))\b",
     "Pseudo-reflective 'arriving at'. Literal arrivals are fine.")
rule("coming-back-to", BAN,
     r"\b(?:keep|keeps|kept) coming back to\b"
     r"|\bthe question (?:that )?(?:keeps|kept) coming up\b"
     r"|\bthe (?:question|word|idea|thing|line|phrase) I keep(?: coming back to| returning to| asking)?\b",
     "Recurring-thought cleft. Ask the question or state the idea.")
rule("coming-back-to", CHECK, r"\bcoming back to\b",
     "Reflective 'coming back to'. Literal returns are fine.")
rule("keep-noticing", BAN,
     r"\bwhat I keep (?:running into|noticing|seeing|finding|hearing)\b|\bwhere I keep landing\b",
     "Cleft that stages a history of noticing. State the observation.")
rule("brings-back", BAN, r"\bbrings? (?:me|us) back to\b",
     "Narrates circling back. Make the next point.")
rule("where-i-landed", BAN,
     r"\bwhere I (?:landed|land|come down|came down)\b",
     "Narrates reaching a conclusion. State the conclusion.")
rule("discovery-arc", BAN,
     r"\bI did(?:n't| not) set out to\b|\bI did(?:n't| not) plan (?:it|this|that),? but\b"
     r"|\bwhat I did(?:n't| not) expect to find\b|\bcan't unsee\b"
     r"|\bthe (?:thread|thing) I did(?:n't| not) plan\b",
     "Discovery-arc framing. Cut the origin story and state the thing.")
rule("cant-stop-thinking", BAN, r"\bI can(?:'t|not) stop thinking about\b",
     "False intimacy. Say what you think about it.")
rule("false-resonance", BAN,
     r"\b(?:hit|hits|struck|strikes|striking) a (?:nerve|chord)\b"
     r"|\b(?:stuck|stayed|stays|sticks) with me\b|\breally landed (?:for|with) me\b",
     "Borrowed reaction. Say exactly what the reaction was.")
rule("got-me", BAN,
     r"\bthe (?:thing|part|bit) that (?:got (?:to )?me|hooked me)\b|\bwhat got (?:to )?me (?:was|is)\b",
     "Crowned item plus invented reaction. Say what the reaction was.")
rule("chest-placement", CHECK,
     r"\bin (?:my|the same|the|your|our|his|her|their) (?:chest|gut|ribcage)\b",
     "Body placement of a feeling. Name the feeling.")
rule("stays-yours", BAN,
     r"\b(?:stays?|stayed|remains?) (?:yours|mine|ours|theirs)\b|\bthe rest is yours\b"
     r"|\byours to (?:keep|own|decide|make)\b|\bthe part that stayed\b",
     "Ownership glow. Say what the reader does or what you did.")
rule("nobody-handed", BAN, r"\b(?:nobody|no one|no-one) (?:handed|gave) (?:you|it|that|this|them|me|us)\b",
     "Denies help nobody claimed. Say what the person built.")
rule("want-you-to-see", BAN,
     r"\bwhat I(?: keep wanting| want| wanted|'d like| would like) (?:you|people|readers) to (?:see|take away|notice|remember)\b",
     "Author-desire framing. Make the point.")
rule("leave-you-with", BAN, r"\bleav(?:e|ing) you with\b",
     "Announces the parting thought. Say it.")
rule("seen-this-movie", BAN,
     r"\b(?:we've|we have|we've all|I've|I have) (?:seen this (?:movie|film|one)|been here|stood here) before\b"
     r"|\bseen this (?:movie|film) before\b|\bwe keep meeting it\b",
     "Knowing-narrator cliche. State the precedent or give the example.")

# ---------------------------------------------------------------------------
# Value claims

rule("worth-x", BAN,
     r"(?<!net )(?<!self-)\bworth (?:\w+ing\b|a (?:look|try|read|shot|listen|watch|visit|mention)\b|it\b|the\b|your\b|our\b|their\b|every\b)",
     "Value claim. Cut 'worth ...' and let the thing show its value.")
rule("this-matters", BAN,
     r"\b(?:because (?:it|this|that)|this|that|it all|and that|which|why (?:this|it|that)|the (?:distinction|difference|detail|nuance))"
     r" (?:really |actually |still )?matters\b"
     r"|\bwhat (?:really |actually |truly )?matters (?:here |most )?is\b",
     "Tells the reader what to value. Say the thing.")
rule("right-x", CHECK,
     r"\bthe right (?:time|question|questions|way|answer|tool|move|call|approach|thing|choice|lens|frame)\b",
     "Asserted rightness. Questions that contain 'right' are exempt.")
rule("the-point-is", BAN, r"\b(?:the (?:real |whole )?|my )point is\b",
     "Throat-clearing. Make the point.")
rule("useful-frame", BAN,
     r"\b(?:the|here's the|the most) useful (?:thing|part|bit|move|question)\b|\bwhat's (?:most |really )?useful\b",
     "Announces usefulness. Cut the label and state the thing.")
rule("honest", BAN,
     r"\bhonestly,|,\s*honestly\b|\bto be honest\b|\bin all honesty\b"
     r"|\bthe honest (?:version|answer|truth|take|snapshot|breakdown|picture|assessment|reading)\b"
     r"|\ban honest (?:snapshot|breakdown|look|assessment|take|answer|version|reading)\b",
     "Self-qualifier. Implies the rest isn't honest. Cut it.")
rule("honest", CHECK, r"\bhonest(?:ly|y)?\b",
     "Fine for a third party ('be honest with yourself'); not as a self-qualifier.")
rule("the-tell", BAN, r"\b(?:that's |this is |here's )?the (?:real |biggest |clearest )?tell\b(?! (?:me|him|her|them|you|us)\b)",
     "Insider-giveaway framing. Say what the thing shows.")
rule("judging-interesting", BAN,
     r"\bthe (?:most|least|really|truly|genuinely) interesting (?:part|thing|bit|question|detail|finding)\b"
     r"|\bwhat's (?:most |really |genuinely )?interesting (?:here |about this )?is\b",
     "Judges interest for the reader. Let them decide.")
rule("great-question", BAN, r"\b(?:great|excellent|fantastic) question\b|\bI love that you asked\b",
     "Preamble flattery. Answer.")

# ---------------------------------------------------------------------------
# Crowns, totals and absolutes

rule("whole-x", BAN,
     r"\bthe (?:whole|entire) (?:game|ballgame|point|story|lesson|job|trick|secret|idea|argument|thing|diagnosis|metric|problem)\b",
     "Totalizing intensifier. Say what the thing does, at its real size.")
rule("whole-x", CHECK, r"\bthe (?:whole|entire) \w+",
     "'The whole [X]' intensifier. Literal totality ('the whole team') is fine.")
rule("only-x", BAN,
     r"\bthe only (?:thing|part|question|variable|difference|factor|change) that (?:matters|mattered|changed|happened|counts|counted)\b",
     "Claims nothing else was involved. Say what differed.")
rule("only-x", CHECK, r"\bthe only \w+ (?:that|which|who)\b",
     "'The only X that' crown. Check that it is literally true and needed.")
rule("crowned", BAN,
     r"\bthe (?:one|thing|part|example|detail|bit) that (?:surprised|struck|stuck with|stayed with) me\b"
     r"|\b(?:surprised|struck) me (?:the )?(?:most|hardest)\b|\bwhat struck me\b|\bstuck with me (?:the )?most\b"
     r"|\bif I had to pick (?:just )?one\b|\bthe best thing you can do\b|\bthe one (?:that|which) pays off\b"
     r"|\b(?:pays off|helps) (?:the )?most\b|\bthe most \w+ you can (?:get|do|make)\b"
     r"|\bmy favou?rite (?:detail|thing|part|example) in the (?:entire|whole)\b",
     "Crowned superlative. Present items on their merits; give a reason, not a crown.")
rule("crowned", CHECK, r"\bthe one (?:that|which) \w+",
     "Possible crown. If one item comes first, give the reason.")
rule("hits-hardest", BAN, r"\b(?:hit|hits|land|lands|strike|strikes) (?:the )?hardest\b",
     "Impact intensifier. Write 'is most exposed', 'shows up first'.")
rule("catastrophize", CHECK,
     r"\b(?:wreck(?:s|ed|ing)?|destroy(?:s|ed|ing)?|shatter(?:s|ed|ing)?|obliterat(?:e|es|ed|ing)|blow(?:s|ing)? up|blew up|blown up)\b",
     "Match the verb to the effect. Literal destruction is fine.")
rule("what-moved", BAN,
     r"\bwhat (?:actually |really )?moved (?:is|was)\b|\bwhat (?:actually |really )?changed (?:is|was) the\b"
     r"|\bthe (?:real )?(?:shift|unlock) (?:is|was|here is)\b",
     "One-item verdict on a many-part change. Describe the change at its real size.")
rule("false-consensus", BAN,
     r"\bthe (?:\w+ )?(?:failure|question|problem|risk|thing|mistake|cost|step|part) (?:nobody|no one) (?:plans for|asks|talks about|mentions|sees|notices|warns you about|tells you)\b"
     r"|\b(?:what|the thing) everyone (?:does|knows|thinks) and (?:nobody|no one)\b",
     "False-consensus flourish. State the finding.")
rule("falsifiable-absolute", CHECK,
     r"\b(?:nobody|no one) (?:has|is|was|ever|really|actually)\b|\band no one has\b|\beveryone (?:is|has|knows|agrees)\b",
     "Absolute the reader can disprove. Name the split instead.")
rule("most-people", CHECK,
     r"\bmost (?:people|teams|companies|organizations|organisations|founders|engineers|writers|readers|users|leaders|managers)\b"
     r"|\bthe (?:people|teams|founders) I've (?:watched|talked to|worked with|seen)\b"
     r"|\beveryone I've (?:worked|talked|spoken) with\b|\bin my experience\b|\ba lot of folks\b|\bnobody I know\b",
     "Invented observation unless it happened or a source says it. Cut it.")
rule("settled", BAN, r"\b(?:un)?settled\b|\bback into an open one\b",
     "Banned in every form. Write 'we have not worked out X', 'people disagree about X', 'paid'.")
rule("settled", CHECK, r"\bsettl(?:e|es|ing)\b",
     "Same family as 'settled'. Prefer a plain verb.")

# ---------------------------------------------------------------------------
# Borrowed metaphors

rule("physics", BAN, r"\bdifferent physics\b|\brules of physics\b|\bthe physics of\b",
     "Pseudo-scientific grandeur. Write 'how it works' or 'the conditions'.")
rule("physics", CHECK, r"\bphysics\b",
     "Fine when the subject is physics. Use --ignore physics for physics writing.")
rule("shape", CHECK, r"\bshape of\b",
     "Usually means 'how it feels', 'the structure' or 'the direction'. Say which.")
rule("lives", BAN,
     r"\b(?:risk|tension|work|value|problem|answer|insight|difference|magic|judgment|judgement|meaning|cost|truth|nuance"
     r"|power|bottleneck|question|interest|signal|skill|craft|trust|complexity|friction|danger|opportunity|action|leverage)s?"
     r" (?:still |really |actually |now )?(?:lives|live|lived|living)\b",
     "Placement metaphor. Write 'is', 'happens' or 'shows up'.")
rule("lives", CHECK,
     r"\blives (?:somewhere|between|inside|upstream|downstream|in (?:the gap|the details|the margins|the seams|the tension|how|what|whether|that))\b",
     "Placement metaphor for an abstraction? Write 'is' or 'happens'.")
rule("engine", BAN,
     r"\b(?:is|was|becomes|became|remains) the (?:real |true |hidden |main |core )?engine\b",
     "Mechanical metaphor. Say what works, or cut the sentence.")
rule("engine", CHECK, r"\bthe engine (?:of|behind)\b",
     "Metaphorical 'engine'? Literal engines are fine.")
rule("hold", BAN,
     r"\bhold(?:s|ing)? (?:that thought|two things|both (?:things|ideas|truths)|the tension|a tension|space for|both at once)\b"
     r"|\bthe line it holds\b|\bholding (?:them|both|it|these|two \w+) (?:at the same time|at once|together)\b",
     "Abstract 'hold'. Write 'believing both at once', 'both are true'.")
rule("carry", BAN,
     r"\bcarr(?:y|ies|ied|ying) (?:this|that|it|these) (?:with you|forward)\b|\bthe thing to carry\b|\bask you to carry\b"
     r"|\bcarr(?:y|ies|ied|ying) (?:the|a|two|three|real|hidden|its own|their own) (?:weight|costs?|argument|point|load|meaning|section)\b",
     "Abstract 'carry'. Write 'remember', or 'there are two costs'.")
rule("doing-the-work", BAN,
     r"\bdoing (?:the|all the|most of the|a lot of the) heavy lifting\b|\bheavy lifting\b"
     r"|\bholding (?:the|this|that) (?:sentence|paragraph|argument|piece) up\b|\bcarrying the (?:argument|sentence|piece|paragraph)\b"
     r"|\bdoing (?:all |most of )?the lifting\b",
     "Words personified as workers. Say what actually happened.")
rule("doing-the-work", CHECK, r"\bdoing (?:the|all the|most of the) work\b",
     "Fine for people doing work; not for a word or idea 'doing the work'.")
rule("moves", CHECK,
     r"\b(?:attention|argument|conversation|focus|debate|discussion|question|story|piece|essay|energy|weight|power|value|risk)"
     r" (?:moves|moved|shifts|shifted|travels|migrates)\b|\bmoves (?:from one|onto|somewhere)\b",
     "Abstract motion. Say what happens.")
rule("points", BAN,
     r"\bpoint(?:s|ing)? (?:in )?the same direction\b"
     r"|\b(?:evidence|everything|it all|all of this|the data|this|these|that|both|signs|results|findings) (?:all )?(?:points?|pointing) (?:to|toward|towards|at)\b",
     "Implies a conclusion without stating it. State it.")
rule("pointed-at", CHECK,
     r"\bpointed at\b|\bpoint(?:ing)? (?:it|them|this|that|the model|the tool|an? \w+) at\b|\baimed at\b|\baim(?:s|ing)? (?:it|them|this|that) at\b",
     "Aim-the-weapon reflex. Say the action: used on, run against, given.")
rule("rides-along", BAN, r"\brides? along\b|\briding along\b",
     "Write 'comes with it' or 'with X attached'.")
rule("rides-along", CHECK, r"\brides on\b",
     "Metaphorical 'rides on'? Literal riding is fine.")
rule("hands", BAN,
     r"\bhands (?:you|it back|them back|you back|back)\b|\bhanded (?:you|it back|back)\b",
     "Stage-prop transfer. Write 'gives you', 'returns', 'produces'.")
rule("hand-waving", BAN,
     r"\bhand[- ]?wav(?:e|es|ed|ing)\b|\ba wave of the hand\b|\bwav(?:e|es|ed|ing) (?:it|them|this|that|the \w+) away\b",
     "Gesture in place of substance. State what went unanswered.")
rule("earns-keep", BAN, r"\bearn(?:s|ed|ing)? (?:its|their|his|her|my|your|our) keep\b",
     "Hired-hand idiom. Say what the thing does.")
rule("load-bearing", CHECK, r"\bload[- ]bearing\b",
     "Engineering metaphor. Literal walls and beams are fine.")
rule("substrate", CHECK, r"\bsubstrates?\b",
     "Borrowed science noun. Name the thing. Literal chemistry is fine.")
rule("compounds", BAN,
     r"\bcompounds over time\b|\bkeeps compounding\b"
     r"|\b(?:trust|advantages?|knowledge|learning|habits?|skills?|context|insight|reputation|momentum|everything) (?:compounds|compound|compounded)\b"
     r"|\bcompounding (?:advantage|effect|value|benefit|trust|knowledge)s?\b",
     "Finance metaphor for 'builds'. Real compounding, like interest, is fine.")
rule("compounds", CHECK, r"\bcompound(?:s|ed|ing)?\b",
     "Metaphorical 'compounds'? Write 'builds', 'adds up', 'grows'.")
rule("turns-on", CHECK,
     r"\b(?:it all|everything|this|that|which|the (?:argument|question|sentence|case|story|piece|essay|decision|debate|outcome|answer))"
     r" (?:really |all |ultimately )?turns on\b",
     "Pivot verb. Write 'depends on' or 'comes down to'.")
rule("names", CHECK,
     r"\bnames (?:the|what|a|an|this|that|it|its|why|how)\b|\bnaming (?:it|that|this|the|what)\b",
     "Writerly 'names'. Write 'says directly', 'spells out', 'calls it'.")
rule("surface", CHECK,
     r"\bsurfac(?:e|es|ed|ing) (?:the|a|an|insights?|patterns?|issues?|problems?|signals?|risks?|it|them|that|this|what|new|hidden|key|relevant|important)\b",
     "Verb 'surface'. Write 'find', 'show', 'flag'.")
rule("quieter-louder", BAN,
     r"\b(?:quieter|louder) (?:version|claim|argument|point|move|form|thing|signal|problem|cost|truth|story)\b",
     "Opaque metaphor. Write 'less explicit' or 'more direct'.")
rule("quietly", CHECK, r"\bquietly\b",
     "Hidden-drama adverb. Say what happened or cut it. Literal quiet is fine.")
rule("reaching-for", CHECK, r"\breach(?:es|ing|ed)? for\b",
     "Grasping metaphor. Literal reaching is fine.")
rule("bumped-into", BAN, r"\bbump(?:s|ed|ing)? into\b",
     "Write 'ran into'. Literal collisions are fine.")

# ---------------------------------------------------------------------------
# Announcers and throat-clearing

rule("here-it-gets", BAN,
     r"\bhere(?:'s| is) where (?:it|things|this) gets? (?:interesting|tricky|good|fun|weird|complicated)\b",
     "Lecture-hall framing. Deliver the turn.")
rule("epiphany-announcer", BAN,
     r"\bhere(?:'s| is) the (?:analogy|moment|thing|part|bit|line|insight|idea) (?:that )?(?:clicked|hit me|landed|stuck|made it click)\b",
     "Announces insight with self-narration. Open with the thing.")
rule("this-is-where", BAN, r"\b(?:this|that)(?:'s| is) where (?:\w+ ){1,3}comes? in\b",
     "Lecture-hall framing. Introduce it when needed.")
rule("throat-clearing", BAN,
     r"\bit(?:'s| is) (?:important|crucial|critical|essential|vital) to (?:note|remember|consider|understand|recognize|recognise|keep in mind)\b"
     r"|\bwhen it comes to\b|\bat its (?:core|heart)\b|\blet's break (?:it|this|that) down\b"
     r"|\b(?:cannot|can't|can not) be overstated\b|\bit goes without saying\b|\bneedless to say\b",
     "Throat-clearing. Delete the frame.")
rule("signposting", BAN,
     r"\blet's (?:explore|dive|delve|unpack|walk through|take a (?:closer |deeper |quick )?look)\b"
     r"|\bnow let's turn to\b|\bmoving on to\b|\bwithout further ado\b",
     "Signposting. Make the next point.")
rule("announce-structure", BAN,
     r"\bI(?:'m| am) going to (?:make|cover|walk (?:you )?through|share|outline) (?:two|three|four|five|a few|several|some) (?:points|things|ideas|lessons|reasons|steps)\b"
     r"|\bin this (?:article|post|piece|section|essay|guide),? (?:I|we)(?:'ll| will| are going to| am going to)\b",
     "Announces the structure. Make the points.")
rule("sweeping-opener", BAN,
     r"\bin today's (?:rapidly |ever-|fast-|increasingly )?(?:evolving|changing|paced|connected|digital|competitive|complex|world|landscape|age)\b"
     r"|\bin an (?:era|age) (?:of|where|when)\b|\bin (?:the|this) (?:digital age|modern era)\b",
     "Sweeping opener. Start with the specific claim.")
rule("summary-speak", BAN,
     r"\breflect(?:s|ing)? a broader (?:trend|shift|movement)\b"
     r"|\bmark(?:s|ed|ing)? a (?:significant|major|pivotal|key) (?:shift|turning point|moment|milestone)\b",
     "AI summary-speak. Say what happened.")
rule("conclusion-frame", BAN,
     r"\bin (?:summary|conclusion|closing)\b|\bto (?:sum up|summarize|summarise|conclude)\b",
     "Section-ending summary. End when the content ends.")
rule("false-modest", BAN,
     r"\bI want to be careful here\b|\bwith (?:the )?(?:appropriate|usual|necessary|all the usual) caveats\b",
     "False-modest aside. State the caveat or drop it.")
rule("vague-stakes", BAN,
     r"\bthe (?:question|conversation|reckoning|moment|day) (?:is coming|will come|is going to (?:happen|come|arrive))\b",
     "Gestures at stakes. Name the question or event.")
rule("visibility-framing", CHECK,
     r"\bharder to ignore\b|\bwill become (?:more )?visible\b"
     r"|\b(?:line|gap|difference|divide|split|contrast|distinction) will (?:be(?:come)?|get|grow) (?:more visible|clearer|starker|more obvious)\b",
     "Visibility language. Use outcome language when the stakes are real.")

# ---------------------------------------------------------------------------
# Vocabulary

rule("corporate", BAN,
     r"\bat the end of the day\b|\bdouble[- ]click(?:s|ed|ing)? (?:on|into)\b|\blean(?:s|ed|ing)? (?:into|out)\b|\bleant (?:into|out)\b"
     r"|\bthrough-?lines?\b|\blessons learned\b|\bparadigm shifts?\b",
     "Corporate filler. Use the plain word.")
rule("corporate", CHECK, r"\bunpack(?:s|ed|ing)?\b|\bleverag(?:e|es|ed|ing)\b",
     "Verb 'unpack' or 'leverage'? Write 'explain', 'use'.")
rule("consultant", BAN,
     r"\bpressure[- ]test(?:s|ed|ing)?\b|\bright[- ]siz(?:e|es|ed|ing)\b|\bnorth star\b|\btrue north\b|\bstrategic imperatives?\b",
     "Consultant phrasing. Write 'test', 'resize', 'goal'.")
rule("mckinsey-structure", BAN,
     r"\b(?:two|three|four|five|\d) things (?:to know|you need to know)\b|\b(?:key|main) takeaways?\b",
     "Consulting-deck structure. Let the content decide the structure.")
rule("hype-vocab", BAN,
     r"\bunderscor(?:es|ed|ing)\b|\bshed(?:s|ding)? (?:new |some )?light on\b|\bpav(?:e|es|ed|ing) the way\b|\bpivotal\b"
     r"|\btransformative\b|\bgame[- ]?chang(?:er|ers|ing)\b|\bgroundbreaking\b|\bcutting[- ]edge\b|\bseamless(?:ly)?\b"
     r"|\bholistic(?:ally)?\b|(?<!old )(?<!new )(?<!and )\btestaments?\b|\bdelv(?:e|es|ed|ing)\b|\bdeep[- ]dives?\b"
     r"|\btapestr(?:y|ies)\b|\bshowcas(?:e|es|ed|ing)\b|\bmeticulous(?:ly)?\b|\binterplay\b|\bmultifaceted\b"
     r"|\bgarner(?:s|ed|ing)?\b|\bbolster(?:s|ed|ing)?\b|\bindelible\b"
     r"|\bboasts (?:a|an|the|over|more|some|several|numerous|\d)",
     "AI vocabulary. Rewrite around the fact; don't swap synonyms.")
rule("hype-vocab", CHECK,
     r"\brobust(?:ly|ness)?\b|\bcomprehensive(?:ly)?\b|\bintricat(?:e|ely|acies|acy)\b|\bnavigat(?:e|es|ed|ing)\b"
     r"|\blandscapes?\b|\bfoster(?:s|ed|ing)?\b|\bharness(?:es|ed|ing)?\b|\bvibrant\b|\bcrucial(?:ly)?\b"
     r"|\benhanc(?:e|es|ed|ing|ement)\b|\bhighlight(?:s|ed|ing)?\b|\badditionally\b|\bvaluable\b|\benduring\b"
     r"|\brealms?\b|\bdiv(?:e|es|ed|ing) into\b|\balign(?:s|ed|ing)? with\b|\bunderscore\b|\bboast(?:s|ed|ing)?\b",
     "AI vocabulary unless literal (foster care, a landscape painting).")

# ---------------------------------------------------------------------------
# Writing rules from the main catalog in SKILL.md

rule("significance", BAN,
     r"\bstand(?:s)? as (?:a|an|the)\b|\bstood as (?:a|an|the)\b|\bis a (?:testament|reminder) (?:to|of)\b"
     r"|\bplay(?:s|ed|ing)? an? (?:vital|significant|crucial|pivotal|key|central|major|important|instrumental) role\b"
     r"|\b(?:enduring|lasting) (?:legacy|impact|commitment|influence)\b|\bindelible mark\b|\bsetting the stage for\b"
     r"|\bkey turning point\b|\bevolving landscape\b|\bfocal point\b|\bdeeply rooted\b|\breflects? broader\b"
     r"|\bsymboli[sz](?:e|es|ing) (?:its|their|the) (?:ongoing|enduring|lasting)\b|\brepresents? a (?:significant |major )?shift\b",
     "Inflated significance. State the fact; attribute any claim of importance.")
rule("significance", CHECK,
     r"\bserve(?:s|d)? as (?:a|an|the)\b|\bshaping (?:the|our|how)\b|\bcontribut(?:e|es|ed|ing) to the\b",
     "Possible inflation. Prefer 'is' and the concrete effect.")
rule("trailing-ing", BAN,
     r",\s+(?:thereby\s+|further\s+|ultimately\s+)?(?:highlighting|underscoring|emphasi[sz]ing|reflecting|symboli[sz]ing"
     r"|showcasing|ensuring|contributing to|fostering|cultivating|encompassing|enhancing|solidifying|marking)\b",
     "Trailing interpretation. Delete it or give a sourced consequence.")
rule("promo", BAN,
     r"\bnestled\b|\bin the heart of\b|\bbreathtaking\b|\bdiverse array\b|\b(?:stunning|natural) beauty\b"
     r"|\bcontinues? to (?:captivate|inspire|thrive|enchant)\b|\brich (?:cultural )?(?:heritage|history|tradition)\b"
     r"|\bcommitment to (?:excellence|quality|innovation|sustainability)\b",
     "Brochure tone. Cut judging adjectives; keep measuring ones.")
rule("promo", CHECK, r"\brenowned\b|\bprofound(?:ly)?\b|\bexemplif(?:y|ies|ied|ying)\b",
     "Renowned by whom, for what? Give the specific.")
rule("vague-attribution", CHECK,
     r"\bexperts (?:argue|say|believe|agree|suggest|note)\b|\bobservers (?:have )?(?:noted|cited|said|argued)\b"
     r"|\b(?:some )?critics (?:argue|say|have (?:said|argued|noted))\b|\bindustry reports\b"
     r"|\bwidely (?:regarded|considered|interpreted|seen|recognized|recognised)\b|\bseveral (?:sources|publications|outlets)\b"
     r"|\bstudies (?:show|suggest|have shown)\b",
     "Weasel attribution. Name the source or cut it.")
rule("associated-with", CHECK,
     r"\bassociated with\b|\bin (?:association|connection) with\b|\bconnected (?:with|to)\b",
     "Vague relationship. Name the relationship.")
rule("notability-talk", CHECK,
     r"\bindependent coverage\b|\b(?:local|regional|national|international) media outlets\b|\btrade publications\b"
     r"|\b(?:featured|profiled) (?:in|by)\b|\bactive social media presence\b",
     "Talks about sources instead of what they report.")
rule("source-hedging", BAN,
     r"\bwhile specific details (?:are|remain) (?:limited|scarce)\b|\bnot widely documented\b|\bbased on (?:the )?available information\b"
     r"|\bin the provided sources\b|\bno significant controvers(?:y|ies) (?:has|have) been documented\b",
     "Hedge about missing sources. Remove it and any guess that follows.")
rule("challenges-formula", BAN,
     r"\bdespite (?:these|its|their|such|the) (?:challenges|setbacks|obstacles|hurdles)\b"
     r"|\bfaces? (?:several|numerous|many|a number of) challenges\b|\bcontinues? to thrive\b|\bbright future\b"
     r"|\b(?:poised|well[- ]positioned) for (?:a )?(?:bright|promising|continued)\b|\bfuture (?:prospects|outlook)\b",
     "Challenges-then-bright-future formula. Cut it.")
rule("false-range", CHECK, r"\bfrom [^,.;]{2,40} to [^,.;]{2,40}, from [^,.;]{2,40} to\b",
     "Stacked 'from X to Y'. Is there a real scale between X and Y?")
rule("assistant-residue", BAN,
     r"(?:^|(?<=[.!?] ))(?:certainly|of course|absolutely|sure thing)!|\bI hope (?:this|that|it) helps\b"
     r"|\blet me know if (?:you'd|you would|you want|you need|there's)\b|\bwould you like me to\b"
     r"|\byou're (?:absolutely|completely|totally) right\b|\bas an AI(?: language model| assistant| model)?\b"
     r"|\bas of my (?:last|latest) (?:knowledge|training) (?:update|cutoff)\b"
     r"|\bhere(?:'s| is) (?:a|an|the|your) (?:revised|rewritten|updated|polished|improved|refined) (?:version|draft|text)\b"
     r"|\bfeel free to (?:ask|reach out|let me know)\b|\bin a neutral,? encyclopedic tone\b",
     "Chatbot residue meant for the user, not the reader. Delete it.")
rule("placeholder", BAN,
     r"\[(?:[A-Z][A-Za-z']*(?: [A-Za-z']+){0,4} (?:Name|Title|Date|URL|Company|Source|Topic|Link|Number|Address)"
     r"|(?:Describe|Insert|Add|URL of|Link to)\b[^\]]{0,80})\]|\b\d{4}-xx-xx\b",
     "Unfilled template. Fill it or cut it.")

# ---------------------------------------------------------------------------
# Punctuation and emoji

rule("em-dash", BAN, "—", "Em dash. Use a comma, colon, parentheses or a new sentence.")
rule("em-dash", CHECK, r"(?<=[\w)]) -- (?=[\w(])|(?<=[a-z])--(?=[a-z])|(?<=\w) – (?=\w)",
     "Dash standing in for an em dash. Same rule applies.")
rule("emoji", BAN,
     "(?:[\U0001F000-\U0001FAFF☀-➿⬅-⬇⬛⬜⭐⭕⌚⌛⏩-⏳⏸-⏺"
     "‼⁉ℹ〰〽][️‍⃣]*)+",
     "No emoji anywhere.", flags=0)
rule("arrow-glyph", CHECK, "[←-⇿]+", "Arrow glyph. As a call to action it falls under the emoji ban.", flags=0)

# ---------------------------------------------------------------------------
# Sentence patterns

rule("negative-parallelism", BAN,
     r"(?:\bnot|n't) (?:just|only|merely|simply) (?:about )?[^.;:!?]{1,60}?[,;:—–]\s*(?:but|it's|it is|it was|they're|they are|this is|that's|rather)\b"
     r"|(?:\bnot|n't) (?:just|only|merely|simply) (?:about )?[^.;:!?]{1,60}?[.!?]\s+(?:it's|it is|it was|they're|they are|this is|that's)\b"
     r"|(?:\bnot|n't) (?:really )?about\b[^.;!?]{1,60}?[.;:—–,]\s*(?:it's|it is|it was|this is|they're|they are|but)(?: really| actually)? about\b"
     r"|\bit's not (?:a |an |the )?[^.;!?,]{1,40}[,;—–]\s*it's\b"
     r"|\bnot only\b[^.!?]{1,80}?\bbut\b",
     "Negative parallelism. State the positive claim.")
rule("negative-parallelism", CHECK,
     r"\b(?:isn't|is not|aren't|are not)\b[^.;!?]{1,50}[.;]\s+(?:it's|it is|they're|they are|this is)\b",
     "Possible 'This isn't X. It's Y.' contrast.")
rule("staccato-negation", BAN,
     r"(?:\bno [^.!?]{1,30}[.!?]\s+){2,}(?:just|only)\b"
     r"|\bnot an? [^,.;]{1,30}, not an? [^,.;]{1,30}, (?:just|only)\b|\bno [^,.;]{1,30}, no [^,.;]{1,30}, (?:just|only)\b",
     "'No X. No Y. Just Z.' Write the claim plainly.")

# Hard artifacts: scanned on every raw line, code and front matter included.
rule("artifact", BAN,
     r"turn0(?:search|image|news|file)\d+|contentReference\[oaicite|oai_citation|attributableIndex"
     r"|utm_source=(?:chatgpt\.com|openai)|\[(?:attached_file|web):\d+\]|<\|endoftext\|>",
     "Chatbot tool artifact. Strong evidence of chatbot involvement.", raw=True)
rule("artifact", CHECK, "[↩-]", "Chat-interface back-arrow or private-use character.", raw=True, flags=0)

# Rules checked by code below rather than by a single pattern.
STRUCTURAL = {
    "horizontal-rule": (BAN, "Divider between sections. Use a heading."),
    "bold-label-list": (BAN, "List item opening with a bold label and colon. Write a plain item or prose."),
    "title-case": (CHECK, "Title Case heading. Use sentence case; proper nouns are fine."),
    "stacked-dashes": (CHECK, "More than one dashed aside in a sentence."),
    "staccato-run": (CHECK, "Four or more short sentences in a row. Mix lengths."),
    "falsifiable-absolute": (CHECK, "High density of 'nobody'/'no one'. Keep to about one per page."),
}

# ---------------------------------------------------------------------------

NORMALIZE = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})
FENCE = re.compile(r"^\s{0,3}(```|~~~)")
ATX = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$")
HR = re.compile(r"^\s{0,3}(?:(?:-\s*){3,}|(?:\*\s*){3,}|(?:_\s*){3,})$")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
BOLD_LABEL = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\*\*|__)[^*_]{1,80}?(?::\s*(?:\*\*|__)|(?:\*\*|__)\s*[:—–-])")
INLINE_CODE = re.compile(r"`+[^`]*`+")
LINK = re.compile(r"!?\[([^\]]*)\]\(([^)]*)\)")
URL = re.compile(r"https?://\S+|www\.\S+")
COMMENT = re.compile(r"<!--.*?-->")
QUOTED = re.compile(r'"[^"]{0,400}"')
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])[\"')\]]*\s+(?=[\"'(\[]?[A-Z0-9])")
WORD = re.compile(r"[A-Za-z0-9][\w'-]*")
DASH_ASIDE = re.compile(r"\s[-–—]{1,2}\s|—")
NOBODY = re.compile(r"\b(?:nobody|no one|no-one)\b", re.IGNORECASE)


def blank(text, pattern, keep_group=None):
    """Replace matches with spaces, keeping length (and optionally one group's text)."""
    def repl(m):
        if keep_group is None:
            return " " * len(m.group(0))
        start, end = m.span(keep_group)
        s0 = m.start(0)
        return " " * (start - s0) + m.group(keep_group) + " " * (m.end(0) - end)
    return pattern.sub(repl, text)


def clean(text, skip_quoted):
    text = blank(text, COMMENT)
    text = blank(text, INLINE_CODE)
    text = blank(text, LINK, keep_group=1)
    text = blank(text, URL)
    if skip_quoted:
        text = blank(text, QUOTED)
    return text


def classify(lines):
    """Return a kind for each line: front, code, blank, hr, heading, setext, list, quote, text."""
    kinds = []
    in_code = False
    in_front = bool(lines) and lines[0].strip() == "---"
    for i, line in enumerate(lines):
        if in_front:
            kinds.append("front")
            if i > 0 and line.strip() in ("---", "..."):
                in_front = False
            continue
        if FENCE.match(line):
            kinds.append("code")
            in_code = not in_code
            continue
        if in_code:
            kinds.append("code")
            continue
        if not line.strip():
            kinds.append("blank")
        elif HR.match(line):
            prev = kinds[-1] if kinds else "blank"
            kinds.append("setext" if prev in ("text", "quote") and line.strip().startswith(("-", "=")) else "hr")
        elif re.match(r"^\s{0,3}=+\s*$", line) and kinds and kinds[-1] == "text":
            kinds.append("setext")
        elif ATX.match(line):
            kinds.append("heading")
        elif LIST_ITEM.match(line):
            kinds.append("list")
        elif line.lstrip().startswith(">"):
            kinds.append("quote")
        else:
            kinds.append("text")
    return kinds


def blocks(lines, kinds):
    """Group lines into prose blocks: (kind, [line indexes])."""
    out = []
    cur, cur_kind = [], None
    for i, kind in enumerate(kinds):
        if kind in ("front", "code", "blank", "hr", "setext"):
            if cur:
                out.append((cur_kind, cur))
            cur, cur_kind = [], None
            continue
        starts_new = kind in ("heading", "list") or cur_kind == "heading" or (kind == "quote") != (cur_kind == "quote")
        if cur and starts_new:
            out.append((cur_kind, cur))
            cur, cur_kind = [], None
        if not cur:
            cur_kind = kind
        cur.append(i)
    if cur:
        out.append((cur_kind, cur))
    return out


def check_text(text, path, skip_quoted=False, ignore=()):
    text = text.replace("\r\n", "\n").replace("\r", "\n").translate(NORMALIZE)
    lines = text.split("\n")
    line_start = [0]
    for line in lines:
        line_start.append(line_start[-1] + len(line) + 1)
    kinds = classify(lines)
    hits = []

    def add(rule_id, severity, line_idx, col0, length, matched, hint, structural=False):
        if rule_id in ignore:
            return
        start = line_start[line_idx] + col0
        hits.append(Hit(rule_id, severity, line_idx + 1, col0 + 1, start, start + length,
                        matched, hint, structural))

    # Raw rules: every line.
    for i, line in enumerate(lines):
        for r in RULES:
            if r.raw:
                for m in r.pattern.finditer(line):
                    add(r.id, r.severity, i, m.start(), len(m.group(0)), m.group(0), r.hint)

    # Line-level structure.
    for i, (line, kind) in enumerate(zip(lines, kinds)):
        if kind == "hr":
            add("horizontal-rule", BAN, i, 0, len(line), line.strip(),
                STRUCTURAL["horizontal-rule"][1], structural=True)
        elif kind == "list" and BOLD_LABEL.match(line):
            m = BOLD_LABEL.match(line)
            add("bold-label-list", BAN, i, 0, m.end(), m.group(0).strip(),
                STRUCTURAL["bold-label-list"][1], structural=True)
        elif kind == "heading":
            title = ATX.match(line).group(1)
            words = re.findall(r"[A-Za-z][A-Za-z'-]*", title)
            rest = [w for w in words[1:] if len(w) >= 4]
            if len(rest) >= 2 and all(w[0].isupper() for w in rest) and not all(w.isupper() for w in rest):
                add("title-case", CHECK, i, 0, len(line), title, STRUCTURAL["title-case"][1], structural=True)

    # Prose rules: block by block.
    total_words = 0
    nobody_hits = []
    for kind, idxs in blocks(lines, kinds):
        if kind == "quote" and skip_quoted:
            continue
        joined = "\n".join(lines[i] for i in idxs)
        offs = []
        o = 0
        for i in idxs:
            offs.append(o)
            o += len(lines[i]) + 1
        prose = clean(joined, skip_quoted).replace("\n", " ")
        # Sentence lengths are measured with quotes kept, so --skip-quoted can't fake a staccato run.
        full = clean(joined, False).replace("\n", " ")

        def locate(pos):
            k = bisect.bisect_right(offs, pos) - 1
            return idxs[k], pos - offs[k]

        for r in RULES:
            if r.raw:
                continue
            for m in r.pattern.finditer(prose):
                li, col = locate(m.start())
                add(r.id, r.severity, li, col, len(m.group(0)), m.group(0), r.hint)

        total_words += len(WORD.findall(prose))
        for m in NOBODY.finditer(prose):
            nobody_hits.append(locate(m.start()))

        if kind != "text":
            continue
        # Sentence-level structure.
        pos = 0
        run = []
        sentences = []
        for piece in SENTENCE_SPLIT.split(full):
            start = full.find(piece, pos)
            pos = start + len(piece)
            if piece.strip():
                sentences.append((start, piece))
        for start, sent in sentences:
            if len(DASH_ASIDE.findall(sent)) >= 2:
                li, col = locate(start)
                add("stacked-dashes", CHECK, li, col, 0, sent.strip()[:60], STRUCTURAL["stacked-dashes"][1], True)
        for start, sent in sentences + [(None, None)]:
            short = sent is not None and len(WORD.findall(sent)) <= 7
            if short:
                run.append((start, sent))
                continue
            if len(run) >= 4:
                li, col = locate(run[0][0])
                sample = " ".join(s.strip() for _, s in run)
                add("staccato-run", CHECK, li, col, 0, sample[:60], STRUCTURAL["staccato-run"][1], True)
            run = []

    allowed = max(1, total_words // 500)
    if len(nobody_hits) > allowed:
        li, col = nobody_hits[allowed]
        add("falsifiable-absolute", CHECK, li, col, 0,
            "%d uses in %d words" % (len(nobody_hits), total_words), STRUCTURAL["falsifiable-absolute"][1], True)

    # Keep one hit per overlapping span, preferring ban over check, then the longer match.
    hits.sort(key=lambda h: (-RANK[h.severity], -(h.end - h.start), h.start))
    kept, spans = [], []
    for h in hits:
        if not h.structural:
            k = bisect.bisect_left(spans, (h.start, h.start))
            neighbours = spans[max(0, k - 1):k + 1]
            if any(h.start < e and s < h.end for s, e in neighbours):
                continue
            bisect.insort(spans, (h.start, h.end))
        kept.append(h)
    kept.sort(key=lambda h: (h.line, h.col, -RANK[h.severity]))
    return kept


def list_rules():
    seen = {}
    for r in RULES:
        seen.setdefault(r.id, {"sev": set(), "hint": r.hint})["sev"].add(r.severity)
    for rid, (sev, hint) in STRUCTURAL.items():
        seen.setdefault(rid, {"sev": set(), "hint": hint})["sev"].add(sev)
    for rid in sorted(seen):
        sev = "/".join(s for s in (BAN, CHECK) if s in seen[rid]["sev"])
        print("%-22s %-9s %s" % (rid, sev, seen[rid]["hint"]))


def main(argv=None):
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    ap = argparse.ArgumentParser(description="Check a draft against the signs-of-ai-writing banlist.")
    ap.add_argument("files", nargs="*", help="files to check, or - for standard input")
    ap.add_argument("--skip-quoted", action="store_true",
                    help="ignore text inside double quotes and blockquotes (for documents that discuss the phrases)")
    ap.add_argument("--ignore", default="", help="comma-separated rule ids to skip")
    ap.add_argument("--bans-only", action="store_true", help="report only ban hits")
    ap.add_argument("--list-rules", action="store_true", help="print every rule id and exit")
    args = ap.parse_args(argv)

    if args.list_rules:
        list_rules()
        return 0
    if not args.files:
        ap.print_usage(sys.stderr)
        return 2

    ignore = {s.strip() for s in args.ignore.split(",") if s.strip()}
    totals = {BAN: 0, CHECK: 0}
    by_rule = {}
    for path in args.files:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8", errors="replace").read()
        except OSError as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        name = "<stdin>" if path == "-" else path
        for h in check_text(text, name, args.skip_quoted, ignore):
            if args.bans_only and h.severity != BAN:
                continue
            totals[h.severity] += 1
            by_rule[h.rule] = by_rule.get(h.rule, 0) + 1
            snippet = " ".join(h.text.split())
            if len(snippet) > 60:
                snippet = snippet[:57] + "..."
            print('%s:%d:%d: %-5s %s: "%s"  %s' % (name, h.line, h.col, h.severity, h.rule, snippet, h.hint))

    if totals[BAN] or totals[CHECK]:
        top = ", ".join("%s %d" % kv for kv in sorted(by_rule.items(), key=lambda kv: -kv[1])[:8])
        print("\n%d ban, %d check. Most frequent: %s." % (totals[BAN], totals[CHECK], top))
    else:
        print("No hits.")
    print("Rule ids are explained in references/banlist.md. The checker matches literal forms only;"
          " finish with the eye-only checks there.")
    return 1 if totals[BAN] else 0


if __name__ == "__main__":
    sys.exit(main())
