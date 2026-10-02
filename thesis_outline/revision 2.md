# Revision 2: reorganizing the integrated outline

This file is the procedure record for the second revision of the paper's outline. Its target
is `thesis_outline/integrated_outline.md` ("the outline" below). **Every revision is specified here
first and does not reach the outline until the user approves it and says to apply it** (§1.1).
Line numbers cite the outline as it stood on 2026-09-27, before any change.

Opened 2026-09-27. The first round covers the two background sections and the introduction; the
revision of Sections 3–6 is a later round.

**Status at a glance**

| Block | Tasks | Status |
|---|---|---|
| §2 Composition guide | CG1–CG5 | **Applied 2026-09-27** to `agent/composition guide.md` (the only file this round has changed) |
| §3 Section 0, Introduction | IN1–IN5 | **Applied 2026-09-27** (§11) |
| §4 Section 1 | S1-1–S1-9 | **Applied 2026-09-27** (§11) |
| §5 Section 2 | S2-0–S2-6 | **Applied 2026-09-27** (§11) |
| §6 Pointers | P1 | **Applied 2026-09-27** with Sections 0–2; pointers into Section 3 to be re-checked in Section 3's round |
| §7 Language sweep | L1–L5 | L1, L2, L4, L5 **applied 2026-09-27** across the outline body; **L3 deferred** to Section 3's round (the four terms after the footnote, in Sections 3–6) |
| §8 Section 3 intake | — | Holding list for content moved out of Section 2 |
| §9 Questions for the user | Q1–Q18 | All answered, 2026-09-27 |
| §10 Rulings | R2-1–R2-29 | Index of the user's rulings; R2-6 applied |

---

## 0. Instructions (the user's, verbatim, 2026-09-27)

> I have reviewed the integrated outline and there some major organization issues to be resolved
> before we can start drafting.
>
> To start the outline revision process, first create a procedure documentation md named
> "revision 2.md". For now, any revision should be specified here and should not reach the
> integrated outline yet. Then name the existing content in composition guide.md section 1:
> 'general'; then add a new section, section 2: 'dissertation content organization'.
> Let's start with the two background sections first.
>
> { The following is an overview list of things that should be relocated or added:
>
> Introduction section:
> The introduction (currently named "opening" should start with the current opening and then
> followed by contents that are currently under "Dissertation thesis and structure". Add this rule
> to composition guide: ''an introduction always explicitly states the thesis'. The introduction
> section should be numbered section 0. In addition to the above, one point about Marr's three
> levels should be called to the reader's attention: we cannot comfortably take for granted that it
> is in the first place possible that a computational goal can be well-defined while agnostic of
> the algorithm it takes, or that an algorithmic goal can be well-defined while agnostic of the
> implementation it takes. Hence, the Marr's level is at best a conjecture that attempts to work
> around the current bound of observability. Since we are short of a better alternative, we adopt
> this three-level distinction.  Section 1:
> In section 1.4, define what property does 'grammatical' refer to per the Chierchia, Fox & Spector
> paper. Then add this discussion: grammatical accounts claim themselves to be a priori or
> prior-independent, but what identifies 'coherence' and 'add information' if the process avoids
> reference to a prior?
>
> In section 1.5, be explicit on the tension between the grammatical account and standard RSA.
>
> In section 6, we want to pose the following questions (and any major proposals regarding them in
> literature if any): Suppose scalar resolution involves an alternatives set, then (a) does this
> alternative set has a maximum and minimum cardinality of this set; (b) does this set include all
> entries in the lexicon that belong to the given scale?; (c) if not, by what process does this set
> select its members?; (b) given that it takes effort to compute such a set, what would be a
> system's motivation to compute such a set?
>
> We need one additional discussion in section 1.7: current literature on how is a scale formally
> defined, and what does it mean to belong to the same scale. This waned definition consists of two
> questions: what is the category(plain set? field? open subset of a field? Real number space?
> Binary boolean?) and identity of a scale, and what defines a lexical item's belonging to a given
> uniquely identifiable scale.
> Rename section 1.8 to section 1 synthesis. The third item in section 1.8 is misleading if not
> inaccurate. Remove it. The fourth item does not belong to section 1, remove it.
>
> Section 2:  This section needs substantive revision. All contents concerning the architectural
> decisions of our current model needs to be moved to section 3 instead. Add this to composition
> guide.md: a background section only concerns how existing literature establishes the motivations
> of the undertaken proposal.  Here are several explanatory goals of section 2: 1. The standard
> definition of Gaussian distribution and the space this distribution lives in. The bayesian brain
> hypothesis. 2. The general form of pc with FEP as defined by Bogacz. You can refer to Bogacz's
> sequence of presenting the major components of his construction. No need to mention anything
> about matrix. Expain everything in his one-dimensional version. Clarify that this construction
> assumes hidden states are represented in Gaussian form and why the construction would break if
> assumption unmet. 3. The general progression of pc with FEP literature. Start with Rao & Ballard
> and their canonical visual processing network. Then, what does FEP proposes in addition to the
> canonical pc. How was Friston's reception. What is locality's role in this landscape. Where does
> Bogacz's construction stand in this landscape? 4. The challenges that the pc with FEP framework
> faces. Short of implementation level specifications. Underconstrained with precision learning.
> The lack of empirical evidence for the Gaussian and locality stipulations.  5. Among all empirical
> data and methodologies we have access to, is elicitation a good choice to tell us about what
> happened during sensory inference? And more generally, what philosophy should be adopted when we
> consider the falsifiability of a proposed network in relation to the range of empirical
> observations available to us. Should we be comfortable with the empiricist assumption that a
> unique interpretation follows from a given observation. Given this question, how should
> stipulations be treated when we consider the representational appropriateness of a given
> construction. }
> ;
> { The following are language usages and composition things that needs to be revised:
> Add to composition guide.md: the dissertation and its outline uses academic English and APA 7th
> edition in-text citation standard throughout. Use complete and grammatical sentences. Spelling
> and punctuation should adhere to standard British English.
>  Whenever a description of the proposed model is mention in the background section, add a
> pointer to relevant subsequent sections or notebook text cells that first formally describe this
> design. Add this as a rule to composition guide.md: 'always add a pointer when referencing
> contents that are not elaborated in the present subsection. A pointer takes the form such as (see
> section x; main.ipynb text cell x ) or (cf. section x) or (section x). A pointer can point to a
> preceding section, a subsequent section, or a notebook text cell.'
>
> In the end of section2, Add a footnote defining the senses in which the following terms are used:
> 'the simulation', 'the architecture', and 'the model' are not used interchangeably. All three are
> part of this dissertation's proposal, but they differ in their generality. 'The simulation'
> refers to the main.ipynb and Appendix_E.ipynb python implementation of the architecture. 'The
> architecture' refers to the presently specified and defined mathematical model, it includes the
> simulation as well as all the simulation-independent convergence and identifiability claims. 'The
> model' refers to the collection of all proposed mechanisms in this dissertation that are
> specified or underspecified. Also 'the construction' should be used in the sense that is defined
> in the notebook. The four terms' relation is that the narrower term is an instantiation of the
> broader term.
> }

**Reading of the instruction, recorded so it can be corrected.** "In section 6" is read as
**Section 1.6** (*The source and bounds of alternatives*), since the instruction sits under
"Section 1" and poses questions about the alternatives set. The fourth question, labelled "(b)" a
second time, is read as **(d)**.

---

## 1. Procedure

### 1.1 The rule of this revision

1. A revision is **specified** in this file: the site in the outline, the change, the content it
   must carry, and any open point.
2. The user **approves** a block, amends it, or rejects it. Approval of one block does not extend
   to another.
3. Only on the user's word is a block **applied** to `integrated_outline.md`, and it is marked
   applied here with the date and the commit.
4. After application the block is **verified** (§1.5) and marked verified.

`background_sections.md` and `sections_3-6.md` are kept as reference only (Q11) and are not
edited by this revision.

**One change has reached the outline outside this cycle, at the user's direct instruction:** the
reference list was moved from `background_sections.md` to the end of `integrated_outline.md` on
2026-09-27 (R2-6, §10).

### 1.2 Task identifiers and status

Tasks carry the prefix of their block: **CG** (composition guide), **IN** (Section 0), **S1-**
(Section 1), **S2-** (Section 2), **P** (pointers), **L** (language), **ER** (the external review
of 2026-09-28, §12), with **T-ER** for a task that review opened, and **S3-** (Section 3's round, §13), with
**S3-R** for that round's rules. A task's status is one of
*Specified*, *Approved*, *Applied (date, commit)*, *Verified*. A task an agent added on its own
judgement is marked **agent addition** so the user can reject it separately.

### 1.3 Order of application

The order follows the composition guide's own stage order (planning and moving content before
drafting, Entry 6 last):

1. CG1–CG5, the guide itself (done), because every later task is judged against it.
2. IN, S1-, S2-: content moves and additions, Entries 7 and 8.
3. P1: pointers, Entry 9, once the content they sit in has stopped moving. Pointers into Section 3
   are re-checked after Section 3's own round, because §8's intake will renumber it.
4. L1–L3: register, spelling and citation, Entry 6, last, since every earlier task writes new
   sentences.
5. The word allocation (outline lines 24–33) is re-derived after the round (Q10).

### 1.4 Checkpoint and backups

- The composition guide change was a rewrite of a standard file, a high-risk change under
  `agent/agent.md` §4.1. The tree was clean apart from one untracked file, so the checkpoint is
  **HEAD 4c97365** (§4.2, step 2).
- **`integrated_outline.md` is untracked** and was not made in this session. Under `agent/agent.md`
  §4.2 step 4 it is the user's, and it had to be committed as the baseline before any block of this
  revision is applied to it. **Committed unchanged at the user's request, 2026-09-27: 7ecc834.**
  Every line number in this file cites that version.

### 1.5 Verification after each application

- Diff the outline against the baseline and check that every change in the diff is one this file
  specifies, and that every specified change is in the diff.
- Nothing moved out of Section 2 is lost: every bullet in §5.1's map is either in its new home, in
  §8's intake, or marked deleted as a duplicate with the line that duplicates it.
- Every pointer resolves (Entry 9).
- Every new citation is in the paper's reference list, at the end of `integrated_outline.md`
  since R2-6 (`agent/agent.md` §2, coupling 11).

### 1.6 New citations

Works proposed below that are **not yet in the reference list** are marked **[verify]**. **Amended
2026-09-27 at application (agent, confirmed by user 2026-09-27):** such a work may enter the outline
with its **[verify]** mark kept visible in the text, but enters the reference list only after it is
checked against its source; the mark is removed at that check. Works checked against a PDF in
`agent/literature/` (or, for Bogacz, `agent/`) (Chierchia et al., 2012; Katzir, 2007; Bogacz, 2017) carry page numbers and no mark. Four
works cited from Chierchia et al. (2012) — Dalrymple et al. (1998), Fox and Hackl (2006), Magri
(2009) and Matsumoto (1995) — have their bibliographic details in that chapter's reference list,
but still need entries in ours. They are
candidates from the agent's knowledge of the literature: none has been checked against its source
in this session, and none may enter the outline until it has been, as with the two `[verify]`
checks still open from `revisions.md`. Works already in the reference list carry no mark.

---

## 2. Composition guide (applied 2026-09-27)

Applied to `agent/composition guide.md` on 2026-09-27, before any other block, at checkpoint
4c97365.

| Task | Change | Decided by |
|---|---|---|
| **CG1** | The existing content (Entries 1–5 and their "How to use it") becomes **Section 1. General**; a new **Section 2. Dissertation content organization** is added. The scope line now names `integrated_outline.md` and the dissertation. | user (2026-09-27) |
| **CG2** | **Entry 6**, *Register, spelling, and citation*, in Section 1: academic English, APA 7th in-text citations, complete and grammatical sentences, standard British spelling and punctuation. | user (2026-09-27); its **placement in Section 1** is agent, pending user confirmation (Q1) |
| **CG3** | **Entry 7**, *The introduction states the thesis*, in Section 2. | user (2026-09-27) |
| **CG4** | **Entry 8**, *What a background section concerns*, in Section 2. | user (2026-09-27) |
| **CG5** | **Entry 9**, *Pointers*, in Section 2, with the user's wording and forms. | user (2026-09-27) |
| **CG6** | Entry 8 gains the user's ruling R2-1: a background section is faithful to the literature, and divergence from it is dealt with in Section 3. | user (2026-09-27) |

**Agent choices in applying CG1–CG5, pending confirmation (Q1):**

- **Entry numbers run on across the two sections** (1–6, then 7–9), instead of restarting at 1 in
  Section 2. Citations such as "Entry 3b" appear in `agent/decisions.md`, `agent/history.md` and
  the change records; restarting would make each of them ambiguous.
- Entry 6 sits in Section 1 because it governs how any sentence is written, not where content
  belongs. Two sentences under it gloss what the rule means for the outline's bullets and for APA
  7th author lists; they add no requirement the user did not state.
- Each new entry carries one short paragraph on how to apply it, and the pass checklist gained
  lines for Entries 6–9. Section 2 received a stage note: its entries are applied when content is
  planned or moved, and re-checked after Entry 3.

**Found in passing, not changed:** Entry 5b gives the citation form `(c.f. "work")`. Entry 9's
form, and standard usage, is *cf.* (Q1).

---

## 3. Section 0: Introduction

Site: outline lines 5–22 (*Dissertation thesis and structure*, with *Core terminology*) and 37–44
(*Opening*).

### IN1. Renumber, retitle and merge (user, 2026-09-27)

- The *Opening* becomes **Section 0. Introduction**. Proposed title: *0. Introduction: three
  questions and the level at which they are asked* (agent, pending; the current Opening title with
  the section number).
- Section 0 **starts with the current Opening** (lines 39–44) and **continues with the content now
  under *Dissertation thesis and structure*** (lines 7–13) and *Core terminology* (lines 15–22).
- **The word allocation table (lines 24–33) is not dissertation content** and stays at the head of
  the file as outline metadata (agent, pending; Q10).
- Sections 1–6 keep their numbers.

### IN2. Remove what the merge duplicates (agent addition)

Placing the thesis block after the Opening makes two Opening bullets repeat it:

- Line 41 ("State the three dissertation questions in the order given above…") is replaced by the
  thesis block itself. Its one piece of new content, the **definition of a single feedforward
  pass**, moves into question 2's bullet (line 10), where the term is first used.
- Line 42's level claim ("The present model makes claims at both the free-energy-normative and
  predictive-coding-style algorithmic levels, but generally not at the neural-circuit level") is
  the one statement of the dissertation's level. Section 2's copy of it (line 146) is deleted in
  S2-0's map, and the exception it names, Appendix E's relay, receives a pointer here (P1).

### IN3. State the thesis explicitly (user's rule, Entry 7; wording is an agent draft)

**Approved by the user, 2026-09-27 (Q2).**

The outline states three questions and their answers, but no sentence states the thesis as a
claim. Decision C10 (2026-09-24) makes the thesis the dissertation's answer to the three
questions. A proposed statement, to follow the three questions:

> This study proposes that the process of scalar resolution can be represented by a predictive
> coding network under the locality constraint and the free-energy objective, which then generates
> the structure of our present architecture; that in such an architecture scalar resolution is not
> a single feedforward pass but a joint settlement of the situation and utility states once the
> lexical state is clamped; and that scalar implicature and extreme-favouring posterior can arise
> from that settlement as an algorithmic-level peculiarity, without explicit within-trial
> competition among alternatives.

**The user's revised wording, 2026-09-27 (R2-9), verbatim; it replaces the agent's draft.** Two
consequences for other sites: the thesis now names **extreme-favouring posteriors** alongside
scalar implicature, which question 3's answer (line 11) already carries; and it speaks of "the
process of scalar resolution" being represented, the relation the S2-6 footnote defines (R2-4).
It keeps C10's scope qualifications: "at this
architecture's scope" for the second answer, and the standing qualification of line 13 (what the
claims bear on in human processing) directly after.

### IN4. The status of Marr's levels (user, 2026-09-27)

**Approved by the user, 2026-09-27 (Q2), with "algorithmic specification".**

**Content.** After Marr's levels are introduced through RSA (line 42), and before the bullet that
says an algorithmic-level result does not refute a computational-level theory (line 43), add the
point the user states:

- It cannot be taken for granted that a computational goal can be well defined while agnostic of
  the algorithm that achieves it, or that an algorithmic specification can be well defined while
  agnostic of the implementation that realizes it.
- Marr's three levels are therefore at best a conjecture that works around the present bounds of
  observability.
- Since no better alternative is available, this paper adopts the three-level distinction.

The user takes this position, so under Entry 3 it is asserted and not reserved.

**Consequences for other sites (agent addition).**

- The *Core terminology* definitions of computational-level theory, algorithmic-level theory and
  **algorithmic-level peculiarity** (lines 20–22) presuppose that the levels separate. Once IN4
  lands they should be read as definitions **within the adopted distinction**. One clause at
  line 22 is enough, e.g. "Under the adopted distinction, an algorithmic-level peculiarity is…".
  The same presupposition carries question 3 and §5.5 (*What the algorithm specifies*). §5.5
  belongs to a later round and is noted here only so it is not missed.
- The user wrote "an algorithmic goal". Marr's algorithmic level specifies a representation and
  an algorithm, not a goal, so the outline would say "algorithmic specification" (agent, pending;
  Q2).

**Candidate literature on whether the levels separate** (optional; the user's point stands
without it): Griffiths, Lieder and Goodman (2015), already listed, on levels between the
computational and the algorithmic; Churchland and Sejnowski (1992) [verify] on the co-evolution of
levels; Love (2015) [verify] on the algorithmic level as a bridge; Poggio (2012) [verify] on
revising the levels framework.

### IN5. Pointers in Section 0

See P1, rows 0-1 to 0-6.

---

## 4. Section 1

### S1-1. Section 1.4: what "grammatical" names (user, 2026-09-27)

Site: after line 98, the first bullet, which introduces grammatical accounts.

**Checked against the source, 2026-09-27** (`agent/literature/Chierchia_scalarimplicature_2012.pdf`, pp.
2297–2331; the user added it for Q3). Page numbers below are the chapter's.

**Content.** In Chierchia, Fox and Spector (2012), "grammatical" names **where the scalar
implicature is computed**: "within grammar and not by a theory of language use (pragmatics)"
(abstract). The chapter lines the semantics–pragmatics divide up with the divide between
**compositional and postcompositional** processes (p. 2298). The property that makes a process
compositional, and so grammatical, is that it applies "in an automatic fashion, blind to external
considerations", namely speaker intentions and contextual knowledge (p. 2298). Three points the
subsection states, each from the chapter:

1. **The mechanism.** A covert exhaustivity operator, which the chapter writes **O**, "akin to
   *only*". Given a sentence *S* and a set of alternatives ALT, O_ALT(*S*) conjoins *S* with the
   negation of every member of ALT that *S* does not entail (their (15), p. 2304). Because O is part
   of logical form, it can occur at embedded sites, which is the chapter's main empirical claim.
2. **Blind, but not independent of context.** "Sentence meaning is blind to context, but not
   independent of it" (p. 2298): variables in a logical form, such as a quantificational domain,
   take their values from context by a postcompositional process. The set of alternatives is
   generated "by UG-driven principles" and, in the most typical cases, lexically constrained by
   Horn scales (pp. 2299, 2301).
3. **Encapsulation** (their §4.2). The notion of informativity that scalar-implicature
   computation uses is "logical entailment, rather than entailment given contextual knowledge", so
   the module that computes it is **encapsulated from contextual knowledge** (pp. 2319–2321,
   citing Fox & Hackl, 2006, and Magri, 2009).

**Corrections to the agent's first reading (2026-09-27).** (i) The chapter writes **O**, not
`exh`; the outline's \(\mathsf{Exh}\) is kept as the generic name and the subsection says that CFS
write O. (ii) Relevance is not listed by the chapter as what remains pragmatic on its view; the
pragmatic residue it names is the values of contextual variables such as the domain (p. 2298).
(iii) "Blindness" is the chapter's own word (p. 2298; O applies "'blindly'", p. 2321), so Magri
(2009) is cited as the chapter cites him, for further arguments, and not as the source of the
term.

**"Local" in the grammatical sense (the user, 2026-09-27; R2-8).** The chapter's own term is
kept: it writes of "a local exhaustivity operator", "local implicatures", and inserting O
"locally at an embedded level" (pp. 2309–2311). The agent's earlier proposal to rename it
*embedded* is withdrawn, and line 101's "locally exhaustified" stands. **A footnote** at the first
such use in Section 1.4 separates the two senses. Proposed text:

> In the grammatical literature, *local* describes exhaustification applied at an embedded
> constituent rather than at the root of the sentence, as in "local implicatures" (Chierchia et
> al., 2012, p. 2310). This sense differs from the locality argued for in this paper, which is
> Bogacz's (2017): a unit's update uses only quantities available at that unit, and a synapse's
> update uses only the activities it connects (see Section 2.2). It also differs from locality
> in Chomskian syntax, where the term names constraints on how far a syntactic dependency may
> reach (e.g. Rizzi, 1990). One might nonetheless find a similar conceptual motivation behind
> Chomskian locality and the locality in question; this paper notes the resemblance and reserves
> its position on it.

**Point for the user (Q14).** In syntax, "Chomskian locality" usually names the constraints that
bound the distance of a dependency (e.g. Chomsky, 1973 [verify]; Rizzi, 1990 [verify]; phases in
Chomsky, 2001 [verify]), motivated in minimalist work by economy of computation (Chomsky, 2005
[verify]). The "local" of local implicature is a different, scope sense: embedded versus root.
The draft therefore mentions three senses: the scope sense the footnote is attached to, Chomskian
locality, and Bogacz's. **The user: yes (Q14, R2-12)** — the footnote now says outright that
the scope sense also differs from Chomskian locality. Rizzi (1990) is cited as the example; it is
marked [verify] until checked. The last sentence reserves the paper's position (Entry 3b), because
the resemblance is noted and not argued.

### S1-2. Section 1.4: prior-independence and what fixes "coherence" and "adds information" (user, 2026-09-27; position taken, Q4)

Site: after line 102 ("…does not depend on the listener's current probabilistic beliefs about the
world"), which states the claim the discussion interrogates.

**The question, as posed by the user.** Grammatical accounts present themselves as a priori, or
prior-independent. If the process avoids reference to a prior, what identifies "coherence", and
what identifies an interpretation that "adds information" (line 100)?

**Faithfulness (R2-1).** The chapter does not call itself a priori or prior-independent; its
words are **blind** to, and **encapsulated** from, contextual knowledge (S1-1). The subsection
reports the claim in those words, and "prior-independent" enters only as the paper's
question about it.

**What the chapter supplies on each notion:**

1. **"Adds information"** is **logical strength**. The chapter's candidate principle for choosing
   among parses is the **Strongest Meaning Hypothesis** (their (85), p. 2327, after Dalrymple et
   al., 1998): a sentence without an occurrence of O is preferred to the sentence with it if it is
   logically stronger. Logical strength needs a set of worlds and **no measure** over them.
2. **That principle does not decide every case, and the chapter says what fills the gap.** In
   upward-entailing contexts it expresses no preference between matrix and embedded insertion
   sites, and "more general considerations (such as, for instance, the plausibility of a given
   reading) might create a preference" (p. 2327). **Plausibility is world knowledge.**
3. **"Coherence"** is non-contradiction. Because O applies blindly, its output can contradict what
   the context establishes, and the chapter takes the resulting oddness as evidence for the view
   (their (62), pp. 2319–2321). The contradiction is detected against the context, after O has applied.

**Position (the user's instruction to take one, Q4; wording is an agent draft).** The claim is
accurate as a claim about the **operator**: O computes over logical entailment and consults no
measure and no contextual knowledge. It does not hold of the **process of interpretation as a
whole**, on the chapter's own account: contextual variables take their values from context,
contradiction is judged against the context, and plausibility decides where logical strength does
not. World knowledge therefore enters grammatical accounts too, at the points where readings are
chosen and judged rather than where they are generated. The subsection states this as its
conclusion. The one pointer it carries is to where the paper's proposal represents world
knowledge and lexical content in one contest (P1 row 1-9).

### S1-8. Section 1.4: Stalnaker's possible worlds, a priori knowledge, and a Bayesian prior (the user, 2026-09-27; R2-10)

Site: Section 1.4, after S1-2's point on coherence, since the context against which contradiction
is judged is a Stalnakerian set of worlds.

**The user's point, verbatim.** "The representation of possible worlds as defined by Stalnaker is
not a priori. Specifically, identifying a given presupposition x in the nearest possible world
requires the identity of x, which is priori. Nevertheless, being priori does not entail that this
representation is a bayesian prior. We want to think about what makes the two distinct (or one an
instance of the other) by definition."

**The user's terms (the user, 2026-09-27; R2-15, R2-16).** The user uses the word family
**epistemologically only**, never in the narrow sense of "given before the utterance":

1. **A priori**: knowable independently of experience, suspending what prior knowledge supplies.
2. **"Priori"** in the user's paragraph ("the identity of x, which is priori"): **resolved against
   prior knowledge**, that is, dependent on experience. The standard Latin term for this is
   **a posteriori** (Kant, *Critique of Pure Reason*, B2–3).
3. **Bayesian prior**: a probability measure over the hypotheses before conditioning on the
   observation. A different notion again.

The user adds: depending on experience entails being **contextual, or antecedently given**.

**The Latin is kept (R2-15),** so the passage writes *a priori* and *a posteriori* in their
standard senses, opening with one sentence that fixes them, and never uses the bare "priori".
(Record: the agent first read "priori" as *antecedently given* and then as the Kantian term, and on
that basis charged step 2 with equivocation. The user's clarification, R2-16, shows neither reading
was meant: "priori" is the negation of *a priori*, which is why the user earlier glossed "not a
priori" as "priori". The equivocation charge is withdrawn below.)

**Which Stalnaker (Q15). The user: the context set (R2-13).** "Nearest possible world" belongs to Stalnaker's (1968) [verify] theory
of conditionals, where a selection function picks the nearest world at which the antecedent holds.
Presupposition belongs to his account of context, on which the **context set** is the set of worlds
compatible with what is presupposed (Stalnaker, 1974 [verify], 1978 [verify], 2002 [verify]). The
agent reads the point as being about the context set, since that is what S1-2's coherence check
consults, and proposes the 1968 selection function only if conditionals are meant.

**What makes the two distinct by definition (agent draft; the analysis is standard set and
measure theory, the literature it draws on is marked):**

- A **context set** is a set of worlds, \(C\subseteq W\). A **Bayesian prior** is a probability
  measure \(P\) on (a \(\sigma\)-algebra over) \(W\). They are different kinds of object, so by
  definition **neither is an instance of the other**.
- They are related by a many-to-one map. Every prior determines a set, its **support** (in a finite
  \(W\), the worlds with \(P(w)>0\)). A set determines only the family of priors supported on it,
  not one of them. The context set is thus the support-level **coarsening** of a prior, and a prior
  is a **refinement** of a context set by a measure. A uniform prior over \(C\) is one refinement
  among many, which the context set does not choose.
- **Update commutes with the map.** Stalnakerian update intersects: \(C\mapsto C\cap[\![p]\!]\).
  Bayesian conditioning gives \(P(\cdot\mid[\![p]\!])\), whose support is
  \(\operatorname{supp}P\cap[\![p]\!]\) whenever \(P([\![p]\!])>0\). Context-set update is the support
  of Bayesian conditioning. The two part where \(P([\![p]\!])=0\): conditioning is undefined, while
  the context set becomes empty, which is where presupposition failure and contradiction live.
- **What only the measure supplies is grading.** A context set ranks no world above another in it,
  so it cannot supply the **plausibility** that Chierchia et al. (2012, p. 2327) appeal to where
  logical strength does not decide (S1-2). The discussion therefore bears on S1-2's position:
  plausibility needs more than a context set.
- **Literature that joins the two:** RSA's literal listener,
  \(L_0(s\mid u)\propto[\![u]\!](s)\,P(s)\) (line 63), is exactly an intersection with a truth set
  followed by a measure (Goodman & Frank, 2016); probabilistic treatments of context take the
  context to be a measure rather than a set (Yalcin, 2012 [verify]; Lassiter, 2017 [verify]).

**Position (Q15).** The user's "that is right" is read as confirming both halves of Q15: the
context set, and the position that the two are distinct by kind and related as coarsening and
refinement, so that neither is an instance of the other. (If only the first half was meant, the
position reverts to open.)

**Integrity of the argument (the user's request, 2026-09-27).** The user's paragraph, step by
step:

| Step | The user's wording | Assessment |
|---|---|---|
| 1 | "The representation of possible worlds as defined by Stalnaker is not a priori." | **Holds of the context set.** The context set records what the interlocutors take for granted, which is learned, so it is a posteriori. The **space of worlds** \(W\) it is drawn from is a separate question, which Stalnaker addresses elsewhere (Stalnaker, 1976 [verify]); the claim should name the context set. |
| 2 | "Specifically, identifying a given presupposition x in the nearest possible world requires the identity of x, which is priori." | **Holds, and does specify step 1, on the user's meaning (R2-16):** the context set is a posteriori because identifying what it presupposes requires the identity of *x*, which is itself resolved against prior knowledge. The equivocation the agent first reported is withdrawn. One defect remains: **"nearest possible world"** belongs to the 1968 theory of conditionals; on the context-set account *x* is presupposed when every world in the context set is an *x*-world (\(C\subseteq[\![x]\!]\)), and no nearest world is selected. |
| 2′ | "the identity of x" | **Holds, stated as content.** For Stalnaker a proposition is a set of worlds, so the identity of *x* is its truth set \([\![x]\!]\), fixed by the semantics of a language that is learned: a posteriori, as the user says. |
| 2″ | "depending on experience entails that it is contextual, or antecedently given" | **Holds for "antecedently given"; needs one condition for "contextual".** What depends on experience must have been acquired before it is used, so it is antecedently given (though this does not set it apart from a priori knowledge, which is also available beforehand). It is **contextual** in Stalnaker's sense only if it is **mutually** taken for granted: one interlocutor's private experience is a posteriori but not in the common ground. For the context set the condition holds by definition, so the passage can say the context set is contextual because it is common ground, and a posteriori because it is learned. |
| 3 | "Nevertheless, being priori does not entail that this representation is a bayesian prior." | **Valid.** A context set (a set of worlds) and a Bayesian prior (a measure over them) are different kinds of object, so being a posteriori, contextual or antecedently given entails neither being a Bayesian prior nor the reverse. |
| 4 | "what makes the two distinct (or one an instance of the other) by definition" | **Answered by the analysis above.** Distinct by kind; related by the support map; neither an instance of the other when each is taken as primitive. Context probabilism takes the measure as primitive and recovers the context set as its support (Yalcin, 2012 [verify]); the context set is then **derived from**, but still not an instance of, a Bayesian prior. |

**Verdict (revised 2026-09-27 after R2-16).** The argument holds together, and its conclusion
(step 3) is sound. The wording fixes the verdict called for ("nearest possible world" replaced by
the context-set condition; "priori" not used) are both met by the user's text below.

**Text for the outline: the user's, 2026-09-27 (R2-17), verbatim, followed by the analysis above.**

> The context set by which Stalnaker (1978) represents the common ground is not a priori. To check
> that a proposition *x* is presupposed, that is, that every world in the context set is an
> *x*-world, the identity of *x*, its content, must be resolved against prior knowledge. That being
> said, that context must be resolved against some prior does not equate the context set with the
> Bayesian prior.
>
> A context set is a set of worlds, \(C\subseteq W\). A Bayesian prior is a probability measure
> \(P\) on (a \(\sigma\)-algebra over) \(W\). They are different kinds of object, so by definition
> neither is an instance of the other.
>
> - They are related by a many-to-one map. Every prior determines a set, its support (in a finite
>   \(W\), the worlds with \(P(w)>0\)). A set determines only the family of priors supported on it,
>   not one of them. The context set is thus the support-level coarsening of a prior, and a prior
>   is a refinement of a context set by a measure. A uniform prior over \(C\) is one refinement
>   among many, which the context set does not choose.
> - Update commutes with the map. Stalnakerian update intersects: \(C\mapsto C\cap[\![p]\!]\).
>   Bayesian conditioning gives \(P(\cdot\mid[\![p]\!])\), whose support is
>   \(\operatorname{supp}P\cap[\![p]\!]\) whenever \(P([\![p]\!])>0\). Context-set update is the
>   support of Bayesian conditioning. The two part where \(P([\![p]\!])=0\): conditioning is
>   undefined, while the context set becomes empty, which is where presupposition failure and
>   contradiction live.
> - What only the measure supplies is grading. A context set ranks no world above another in it,
>   so it cannot supply the plausibility that Chierchia et al. (2012, p. 2327) appeal to where
>   logical strength does not decide (see above in this section). The discussion therefore bears
>   on the position taken above: plausibility needs more than a context set.
> - Literature that joins the two: RSA's literal listener, \(L_0(s\mid u)\propto[\![u]\!](s)\,P(s)\)
>   (Section 1.2), is exactly an intersection with a truth set followed by a measure (Goodman &
>   Frank, 2016); probabilistic treatments of context take the context to be a measure rather than
>   a set (Yalcin, 2012 [verify]; Lassiter, 2017 [verify]).
>
> The context set and the Bayesian prior share the same kernel. The kernel of a map is the subset
> of its domain that it sends to zero: for the context set, read as its indicator function, the
> worlds outside it, \(W\setminus C\); for the
> prior, read as its mass function on a finite \(W\), the worlds it assigns probability zero. When
> the context set is the support of the prior, the two kernels coincide. The context set and the
> prior then exclude the same worlds and differ only on the worlds they admit, which the prior
> grades and the context set does not.

**The last paragraph (added 2026-09-27, R2-18).** Its first sentence is the user's, verbatim. The
rest is an agent draft, pending the user's check, for three reasons:

1. **The claim holds under one condition.** A context set and a prior in general need not share a
   kernel: a prior can put zero mass on a world inside \(C\), or positive mass outside it. The
   kernels coincide exactly when \(C=\operatorname{supp}P\), the relation the first bullet sets
   up. The draft states the condition.
2. **"Kernel" is the standard mathematical term (the user, R2-19):** the subset of the domain that
   a map sends to zero. It is defined in place by that one clause, with no pointer to the
   notebook. It agrees with the paper's later use in \(\{\chi,\ker\chi\}\) (Sections 4.2 and
   5.6).
3. **Finite \(W\) only, as in the first bullet.** On a continuous \(W\) every single world has
   probability zero, so the pointwise kernel of a prior would be all of \(W\). There the
   statement has to be made with null sets instead: the two share their null sets when the
   complement of \(C\) is \(P\)-null and a part of \(C\) is \(P\)-null only if it has measure
   zero under \(C\)'s own reference measure (that is, \(P\) and that measure restricted to \(C\)
   are mutually absolutely continuous). The draft keeps the finite case, which is the
   one the paragraph above uses.

The closing sentence ties the kernel back to the grading bullet: sharing a kernel leaves grading as
the one thing the prior adds.

**Agent adaptations, pending the user's check.** The inserted analysis was pasted from the rendered
page, so its notation is taken from this file's source, character for character, rather than from
the paste. Two internal references in it pointed into this file and would mean nothing in the
paper, so they became pointers under Entry 9: "(S1-2)" became "(see above in this section)", "S1-2's
position" became "the position taken above", and "(line 63)" became "(Section 1.2)". Nothing else
was changed. The Kant citation of the previous draft is no longer needed. Yalcin (2012) and Lassiter
(2017) still need checking before they enter the reference list.

**What the argument buys in Section 1.4.** It completes S1-2: the context against which the
grammatical view judges contradiction is a set, and a set grades nothing, so the plausibility
that Chierchia et al. (2012, p. 2327) invoke where logical strength does not decide requires
something the context set does not contain.

### S1-9. Section 1.4: a footnote on context-blindness and our present architecture (the user, 2026-09-27; R2-11)

Site: a footnote to S1-1's point 2 ("blind, but not independent of context").

**Proposed text** (the user's content, with R2-2's qualified terms and two calibrations marked
below):

> By this definition of context-blindness, \(\mu_u\), the terminating prior of the utility state in
> our present architecture, is also context-blind: it is a fixed value that no speaker intention
> or contextual knowledge sets (see Section 3.3; main.ipynb text cell 3 §3, item 5). Our present
> architecture therefore need not commit itself on whether the true process it represents is
> compositional or post-compositional. Moreover, the resolution of O's output against the context
> maps onto the feedback path between the lexical and situation levels, where the lexical entry
> meets the world prior in one residual (see Section 3.2; main.ipynb text cell 3 §4; appendix D
> §5). This returns us to the question whether the three properties above suffice to identify
> grammar.

**Calibrations (Q16), settled by the user 2026-09-27 (R2-14):** the first is approved; the second
is **not** adopted, for the reason recorded under it; the third was a note, not a proposal.

1. **Faithfulness (R2-1). Approved.** The user wrote that "the O operator resolves by taking context as
   input". In the chapter, O itself is blind; context enters through the values of contextual
   variables, the judgement of contradiction, and plausibility (S1-1, S1-2). The draft therefore
   says "the resolution of O's output against the context", not that O takes context as input.
2. **What the non-commitment rests on (Entry 2).** The context-blindness of \(\mu_u\) is one
   ground. The other is that our present architecture does not model composition at all: the
   lexical field is supplied per utterance and clamped (Section 3.3). Without that clause the
   footnote would rest the conclusion on \(\mu_u\) alone. Proposed addition after the second
   sentence: "and because the lexical field is supplied rather than composed (see Section 3.3)".
   **Not adopted (the user, R2-14):** the supplied lexical field belongs to a different level,
   the one at which the paper suspends the distinction between composition and post-composition
   altogether. The footnote stays with \(\mu_u\)'s context-blindness as its ground. Where that
   suspension is stated is Section 1.5's (lines 111–112) and question 2's (line 10) business, not
   this footnote's.
3. **Which parts are not blind.** Within a trial \(\theta_u\) is also fixed (it is learned across
   trials), so it is blind in the same sense; the world prior \(\ell_0\) is not, being world
   knowledge. The footnote need not list these, but the mapping in its third sentence depends on
   \(\ell_0\) being the one context-carrying input.

### S1-3. Section 1.5: the tension between grammatical accounts and standard RSA (user, 2026-09-27; revised after S1-8, R2-20)

Site: after line 110 (the contested classification of scalar implicature) and before line 111
("The dissertation does not decide…").

**Content: the tension stated point by point, read through Section 1.4's argument.** Section 1.5
has so far named the dispute abstractly. The tension between the two accounts is its concrete
instance. Each point refers back with a pointer rather than restating: to Section 1.2 for RSA, and
to Section 1.4 for the grammatical account and for S1-8's comparison of a context set with a
Bayesian prior, on which the last three rows now rest.

| | Standard RSA | Grammatical accounts |
|---|---|---|
| Locus | After composition: recursive reasoning over whole-utterance alternatives (Goodman & Frank, 2016) | Inside composition: the operator O at logical form (Chierchia et al., 2012) |
| Embedding | No embedded implicature without added machinery, such as lexical uncertainty (Potts et al., 2016; Bergen et al., 2016 [verify]) | Embedded implicature is predicted wherever O can be inserted |
| Alternatives | A set the modeller stipulates | Structurally generated (Katzir, 2007) |
| World knowledge | A **measure**, the prior \(P(s)\), entering \(L_0\) and \(L_1\) (Section 1.2). Its support plays the part of a context set | O consults none. Coherence consults the **context set**, a set; plausibility, where logical strength does not decide, needs **grading**, which only a measure supplies (Section 1.4) |
| What the implicature does to the kernel | **Leaves it unchanged.** The implicature lowers the all-state's probability but never to zero, so no world is excluded that the literal listener admits | **Enlarges it.** O(*some*) is false at the all-worlds, so updating the context set with it excludes them |
| Output | A graded posterior: a measure | A reading per insertion site: a set of worlds, which updates the context set by intersection |

**The kernel row (agent derivation, to be checked).** From Section 1.2's equations: wherever
\(L_0(s\mid u)>0\), \(\log L_0\) is finite, so for finite \(\alpha_{\mathrm{rsa}}\) and finite cost
\(S_1(u\mid s)>0\), and hence \(L_1(s\mid u)>0\) wherever \(P(s)>0\). Wherever \(L_0(s\mid u)=0\),
\(S_1(u\mid s)=0\) and \(L_1(s\mid u)=0\). So \(L_1(\cdot\mid u)\) and \(L_0(\cdot\mid u)\) have the
same kernel: the worlds \(P\) excludes together with those \(u\) is false at. Standard RSA's scalar
implicature is therefore a regrading within an unchanged kernel. It approaches exclusion only in the
limit \(\alpha_{\mathrm{rsa}}\to\infty\), which is not reached. Exhaustification with O changes the
truth set itself, \([\![O(\textit{some})]\!]=[\![\textit{some}]\!]\setminus[\![\textit{all}]\!]\), so
its implicature is a change of kernel.

**What S1-8 changes in the reading of the tension** (to follow the table, one short paragraph):

1. The tension over world knowledge is **narrower** than "prior-dependent versus prior-blind".
   When the context set is the support of RSA's prior, the two accounts exclude the same worlds
   before the utterance, since the context set and the prior share the same kernel (Section 1.4).
   They differ in what they do beyond the kernel: RSA grades the admitted worlds, and the
   grammatical account does not.
2. The two accounts implement scalar implicature at **different levels of the same object**:
   the grammatical account as a change of kernel, RSA as a regrading that leaves the kernel as it
   was. That is the precise sense of the *Output* row's contrast between discrete readings and a
   graded posterior.
3. At the one point where the grammatical account needs grading, plausibility, it needs what RSA's
   measure supplies (Section 1.4). The tension is therefore not symmetric at that point: the
   grammatical account appeals to something of the kind RSA already represents.

Then one sentence on attempts to **combine** the two, so the reader does not take the tension to be
an either–or choice: grammatically generated readings as the hypothesis space of a probabilistic
choice (Franke & Bergen, 2020 [verify]); RSA over exhaustified meanings (Champollion et al., 2019
[verify]). In S1-8's terms, both combine readings generated at the level of sets with a measure
over them; that characterization is the agent's and must be checked against the two works. The
paper takes no side in the dispute (line 111 stands) and reserves its position under Entry 3b.
Points 1–3 compare what each account does; they do not decide between them.

**Changes from the first version (R2-20).** The *World knowledge* row now names the kind of
object each account consults (a measure against a set) instead of "enters through the prior"
against "blind by design". The kernel row is new. The *Output* row is restated in S1-8's terms. The
three-point paragraph is new. The rows are reordered so that the three resting on S1-8 come
last.

### S1-4. Section 1.6: four questions about the alternatives set (user, 2026-09-27)

Site: lines 114–119. The subsection is **reorganized around the user's four questions**. Each
existing bullet is folded under the question it answers, so none is lost. The questions are posed
under the supposition the user states: *suppose scalar resolution involves an alternatives set*.

| Question | Existing bullets folded in | Proposals in the literature (candidates) |
|---|---|---|
| **(a)** Does the set have a minimum and a maximum cardinality? | Line 117 (Katzir; Fox & Spector) | Minimum: the prejacent and at least one stronger alternative, otherwise nothing is excluded; this is definitional for Horn (1972) and Gazdar (1979). Maximum: the agent knows of **no proposal that sets a numeric bound**. Katzir (2007) bounds the set by structural complexity: an alternative is at most as complex as the prejacent, obtained from it by deletion, contraction, or substitution from the lexicon and the prejacent's own constituents, which makes the set finite for a finite lexicon. The symmetry problem forces some restriction (Fox & Katzir, 2011 [verify]; Breheny et al., 2018 [verify]). Evidence that numerals compete with *some* (Degen & Tanenhaus, 2015 [verify]) shows sets larger than a two-member scale. In RSA the set is fixed by the modeller (Goodman & Frank, 2016). |
| **(b)** Does the set contain every lexical entry on the given scale? | — | On lexical-scale accounts every scale-mate is an alternative (Horn, 1972). Scalar diversity (van Tiel et al., 2016 [verify]) shows that implicature rates differ across scales, which is hard to reconcile with a uniform scale-wide set. On Katzir's (2007) account the answer is **no, in the other direction**: substitution admits any item of the same category (*some* → *all*, *no*, *most*, *many*), so the candidate set is broader than a Horn scale, and entailment narrows it only when exhaustification applies. (Corrected 2026-09-27: this cell said the question "lapses" on his account. The description of Katzir is from the agent's knowledge of the paper and is [verify] until checked against it.) |
| **(c)** If not, by what process are the members selected? | Lines 116 (Rooth; Kratzer & Shimoyama), 117, 118 (Ronai & Xiang) | Focus and context (Rooth, 1985, 1992); structural substitution and complexity generating candidates, which exhaustification and relevance then filter (Katzir, 2007); relevance (Fox & Katzir, 2011 [verify]); exposure-sensitive accessibility, as distinct from contextual relevance (Ronai & Xiang, 2024). |
| **(d)** Computing the set takes effort: what motivates a system to compute it? | Line 119 (Levinson) | Cooperation (Grice, 1975); speaker and hearer economy (Horn, 1984); defaults that spare recomputation (Levinson, 2000); an effort-and-effect trade-off, under which enrichment is derived only when relevant (Sperber & Wilson, 1995); processing cost measured for scalar implicature (Bott & Noveck, 2004 [verify]); resource-rational analysis (Lieder & Griffiths, 2020). |

**Section 1.6 says nothing about the proposal's answers, not even by pointer (the user,
2026-09-27; R2-21).** The alternatives proposal of Section 5.1 answers all four questions, not
only (c) and (d): on (a), exactly two members per level; on (b), no. The reader is not told so in
the background. Accordingly, line 118's second sentence ("The present model can encode exposure
across trials…") leaves Section 1.6 for §8 (K15), P1 rows 1-11 and 1-13 are withdrawn, and line
119's contrast with Levinson goes to §8 as before (K12). Where the proposal states its answers,
and how its asymmetry compares with Katzir's, is Section 5.1's business (§8, K16).

### S1-5. Section 1.7: what a scale is, formally (user, 2026-09-27)

Site: a new opening part of Section 1.7, before line 123 (degree semantics). Proposed retitle of
the subsection: *1.7 Scales: definition, structure, thresholds, and extreme-favouring
interpretation* (agent, pending).

**The two questions the user poses:**

1. **Category and identity.** What kind of object is a scale (a plain set, an ordered set, a field
   or an open subset of one, the real line, a Boolean structure), and what makes a scale one
   identifiable scale?
2. **Membership.** What makes a lexical item belong to a given, uniquely identifiable scale?

**Candidate literature, arranged by the category each proposal assigns (agent addition):**

| Category | Proposal | Identity and membership on that proposal |
|---|---|---|
| A **set** of alternatives, no order needed | Katzir (2007) | There is no scale as a primitive. Alternatives are generated structurally, so membership is derivability, not scale identity. |
| A **linear order** of expressions (an ordered *n*-tuple) | Horn (1972); Gazdar (1979) | Ordered by asymmetric entailment. Membership conditions: same semantic field, same degree of lexicalization, comparable brevity (Levinson, 2000; Matsumoto, 1995 [verify content; bibliographic details confirmed in CFS's reference list]). |
| A **partial order** (poset) of expressions or values | Hirschberg (1985) [verify] | Any partially ordered set can license a scalar inference; poset and lattice terms from Davey and Priestley (2002). |
| A **Boolean structure** of propositions | the entailment view underlying both of the above | Entailment is the order of the Boolean algebra of propositions; a scale is a chain within it. |
| A set of **degrees** with an order and a dimension, isomorphic to a real interval | Kennedy and McNally (2005) [verify]; Kennedy (2007) | A scale is a triple of degrees, ordering and dimension. **Open versus closed scales are the topology of the interval**, (0, 1) versus [0, 1], which is where the user's "open subset" question lands. Identity is the dimension; membership is lexical association with that dimension. |
| A **measurement scale** (ordinal, interval, ratio) | Krantz et al. (1971) [verify]; Sassoon (2010) [verify]; van Rooij (2011) [verify] | What operations the scale supports is fixed by its measurement type. An ordered **field**'s arithmetic is needed only where a ratio or interval structure is needed. |

Two distinctions the discussion needs (agent addition):

- **A scale of expressions** (Horn) and **a scale of values** (degrees, proportions) are different
  objects. Scalar implicature is usually stated over the first, threshold semantics over the second.
- For quantifiers over a **finite** domain of *n* individuals, the values of the proportion scale
  are the rationals *k/n*, a finite set. A dense scale is an idealization. (The pointer to the
  architecture's granularity *n* first proposed here, P1 row 1-14, is withdrawn under R2-21: it
  would tell the reader the proposal's answer.)

**Alignment with Kennedy and McNally (the user, 2026-09-27; R2-22).** The paper's proposal is most
aligned with Kennedy and McNally (2005) among the categories in the table. Under R2-21 this is
**not said in Section 1.7**: the subsection presents their proposal as one entry of the table,
with no word on the paper's choice. The alignment is stated in Section 3 (§8, K17), where the
architecture's scale is specified.

**Line 128, a question under R2-21 (Q17).** Line 128 closes Section 1.7 with "This common structure
motivates a continuous state representation rather than a finite set of categories." It is phrased
as a motivation, which Entry 8 allows, but it names the representation the proposal adopts, and so
answers the category question the subsection has just posed. **The user: move it (Q17, R2-24).**
Section 1.7 ends on the table and the two distinctions above; line 128 goes to §8 (K18), and P1 row
1-15 is withdrawn. The sentence is also **rewritten** on the way, because it over-attributes the
motivation (K18).

### S1-6. Section 1.8: rename and remove two items (user, 2026-09-27)

- Rename *1.8 Part I synthesis* to **1.8 Section 1 synthesis**.
- **Remove item 3** (line 134, "None of these approaches tests whether an explicit alternative set
  is required…"): the user rules it misleading if not inaccurate.
- **Remove item 4** (line 135, "Predictive coding provides an explicit implementation
  constraint…"): the user rules that it does not belong to Section 1.

**Consequence (agent addition).** After S1-1 to S1-5, the synthesis covers less than Section 1
does: nothing in items 1–2 summarizes the prior-independence question (S1-2), the tension (S1-3),
the four questions (S1-4) or the definition of a scale (S1-5). The synthesis should be re-derived
from the revised Section 1 once those blocks are approved. The agent will draft it then, not
before, so that it summarizes approved content only.

### S1-7. Pointers in Section 1

See P1, rows 1-1 to 1-15.

---

## 5. Section 2

### S2-0. Scope, and where the current content goes (user, 2026-09-27; Entry 8)

Every statement about the architecture's decisions leaves Section 2 for Section 3. Section 2 keeps
only how the literature motivates the proposal, under the five goals below (S2-1 to S2-5).

**Ruling R2-1 (user, 2026-09-27).** "The background section is about the literature, not our
proposal. Any divergence from the literature will be dealt with in Section 3, not here. The
background section needs to be faithful to the literature." Consequences applied in this file:
the Gaussian hazard note of S2-2 and the logit remark of S2-1 are withdrawn from the background and
parked in §8 (K13, K14); pointer rows 2-1 to 2-3 are withdrawn; Q6 is settled. The ruling is added
to Entry 8 of the composition guide (CG6).
Proposed retitle: *2. Predictive coding under the free-energy principle: foundations,
development, and evidence* (agent, pending). The current title names "the model".

**The map.** Every current bullet has one destination. "§8" means the Section 3 intake list, which
holds the text until Section 3's round places it.

| Line | Content (abridged) | Destination |
|---|---|---|
| 143 | FEP as a variational account; predictive coding as one process implementation | **2.3** |
| 144 | Observation, hidden cause, prior, likelihood, posterior; perception as inversion | **2.2**, in Bogacz's notation (*u*, *v*) |
| 145 | In the proposal the world state is latent and the utterance observed; not RSA's recursion | §8, K1 |
| 146 | The dissertation's level claim; Appendix E's relay as the exception | Delete: duplicates line 42, which stays in Section 0 (IN2) |
| 147 | FEP gives no lexical semantics, alternatives or communicative goals | **2.4** |
| 151–155 | Table: the three commitments. *Content* column | **2.2** (unified objective, Gaussian machinery), **2.3** (locality) |
| 151–155 | Table: *Role in the dissertation* column | §8, K2 |
| 157 | Commitments are methodological; models differ on locality; no evidence for Gaussian cortical representation | **2.4**; the middle clause **2.3** |
| 158 | Bogacz's delta approximation is not a consequence of Gaussianity; Laplace keeps a covariance | **2.2** |
| 159 | Keep three objects distinct: posterior, delta, \(q(\zeta)\) | §8, K3 |
| 163–170 | The two decompositions of free energy; the bound on surprisal | **2.2** (Bogacz Eqs. 31–35) |
| 171 | The sign convention | **2.2**; "and the implementation" becomes a pointer (P1 row 2-4) |
| 172 | Prediction error, surprisal and free energy distinguished | **2.2** |
| 173 | The hidden state is \((\varphi_S,\varphi_u)\) on a quadrature grid | §8, K4 |
| 174 | Why the variational formulation is used in a small state space | §8, K5 |
| 178 | Predictions descend, precision-weighted errors ascend | **2.3** |
| 179 | Locality is imposed before the architecture is built | §8, K6 |
| 180 | First sentence: the model follows Whittington and Bogacz | §8, K7 |
| 180 | Second sentence: canonical models lie on both sides of locality | **2.3** |
| 181 | Two-dimensional utility basis; the relay | Delete: duplicates §3.4 line 265 and §3.5 |
| 182 | Pressure toward the binary cascade | Delete: duplicates §5.1, lines 406–409 |
| 183 | First sentence: Bogacz has no separate read-out stage | **2.2** |
| 183 | Rest: a normalized posterior needs a global sum; whether a read-out must be local | Delete: duplicates §3.6 line 278 and §5.6 line 504 |
| 184 | Circuit proposals map feedforward and feedback pathways to errors and predictions | **2.4**; "the dissertation does not adopt" is the Section 0 level claim |
| 188 | Precision weighting is common | **2.2** (Bogacz's variance learning) and **2.4** |
| 188 | The present architecture fixes every variance at one | §8, K8 |
| 189 | The concern that predictive-coding models are over-accommodating | **2.4** |
| 189 | The restriction narrows the model | §8, K8 |
| 193–202 | §2.6 entire: timescales, damping bound, learning rate, \(\theta_u(0)=0\), joint settlement, concavity | §8, K9 (much of it duplicates §3.4, lines 260–265) |
| 206 | Predictive coding and FEP are contested | **2.4** |
| 207 | The negative-firing-rate problem | **2.4** |
| 208 | Connectome evidence does not reach language | **2.4** |
| 209 | The model presented as algorithmic; its substantive commitments listed | Level claim: Section 0 (IN2). Commitments: §8, K10 (cf. §5.6 *Stipulations*) |

### S2-1. Section 2.1: the Gaussian density and the Bayesian brain hypothesis (user's goal 1)

**Must cover:**

- **The standard definition.** The univariate Gaussian density
  \(f(x;\mu,\sigma^2)=(2\pi\sigma^2)^{-1/2}\exp\{-(x-\mu)^2/(2\sigma^2)\}\), with mean \(\mu\) and
  variance \(\sigma^2>0\). This is the form Bogacz writes as \(f(x;\mu,\Sigma)\) (his Eq. 2).
- **The space it lives in.** Its **support is the whole real line** \(\mathbb R\), and its
  parameters range over \(\mathbb R\times\mathbb R_{>0}\).
- **The family as a whole** (the user's choice, Q5). The univariate Gaussians form a
  two-parameter **exponential family**, with natural parameters \((\mu/\sigma^2,\,-1/(2\sigma^2))\)
  and sufficient statistics \((x, x^2)\). Taken as a space in its own right, the family is the
  half-plane of pairs \((\mu,\sigma)\) with \(\sigma>0\); under the Fisher information metric it
  is a space of constant negative curvature, a hyperbolic plane (Amari & Nagaoka, 2000 [verify];
  Amari, 2016 [verify]). The subsection reports this as the literature's; nothing in the
  background uses the geometry.
- Bogacz remarks on the support himself: a
  normal density for light intensity "includes negative numbers", and he keeps it for simplicity
  (Bogacz, 2017, §2). The remark is reported as his; how the architecture handles a bounded
  quantity is a Section 3 matter (R2-1; §8, K14).
- **The log-density is quadratic in \(x\).** This is the property S2-2 turns on, so it is stated
  here, where the density is defined.
- **The Bayesian brain hypothesis.** Perception as probabilistic inference, with the brain
  representing uncertainty and combining prior and likelihood (Knill & Pouget, 2004 [verify];
  Doya et al., 2007 [verify]; Friston, 2010). Aitchison and Lengyel (2017) separate the hypothesis
  from predictive coding: Bayesian inference does not require predictive coding, nor does
  predictive coding require Bayesian inference. That separation is why Section 2.2 is needed.

### S2-2. Section 2.2: Bogacz's construction in one dimension (user's goal 2)

**Sequence, following Bogacz (2017), all in his scalar notation, with no matrices:**

| Step | Bogacz | Content |
|---|---|---|
| 1 | §1 | His two constraints: **local computation** and **local plasticity**, stated as he states them. Section 2.3 returns to their place in the literature. |
| 2 | §2, Eqs. 1–3 | The problem: infer the size \(v\) from the light intensity \(u\); likelihood \(p(u\mid v)=f(u;g(v),\Sigma_u)\); prior \(p(v)=f(v;v_p,\Sigma_p)\). |
| 3 | §2.1, Eqs. 4–5 | The exact posterior needs the normalizing integral \(p(u)\), which is what makes exact inference hard. |
| 4 | §2.2, Eqs. 6–9 | The most likely value \(\phi\): maximize \(F=\ln p(\phi)+\ln p(u\mid\phi)\) by gradient ascent. The gradient (Eq. 8) is a sum of two terms weighted by the reliabilities of prior and input. |
| 5 | §2.3, Eqs. 10–14 | The two terms named as **prediction errors** \(\varepsilon_p,\varepsilon_u\) (Eqs. 10–11), and a network of nodes that computes them with local operations. |
| 6 | §2.4, Eqs. 15–21 | Learning \(v_p,\Sigma_p,\Sigma_u\) by ascending \(F\): Hebbian-form rules. This is where precision learning enters (S2-4). |
| 7 | §2.5, Eqs. 22–29 | Learning a relationship \(g(v)=\theta h(v)\) between levels. |
| 8 | §3, Eqs. 30–35 | Free energy: the approximate posterior \(q(v)\), taken to be a **delta** at \(\phi\); the Kullback–Leibler divergence; \(F\) as a lower bound on \(\ln p(u)\); the sign convention (Bogacz's \(F\) is *negative* free energy, maximized). The two decompositions (line 163–170) and the distinctions between prediction error, surprisal and free energy (line 172) belong here. Also here: the delta is Bogacz's further approximation, not a consequence of Gaussianity (line 158). |
| 9 | §4.2, scalar form only | A hierarchy stated with one scalar per level, each level predicting the one below. Bogacz writes §4 in vectors; the user's instruction excludes matrices, so only the scalar chain is given. |
| 10 | §5.1, Eqs. 57–66 | Learning the variance of a single prediction-error node with a local rule, the one part of §5 that is scalar. |
| — | Discussion | Bogacz's model has **no separate read-out stage**: the state units' activities are the represented quantities (line 183, first sentence). |

**The Gaussian assumption, and why the construction breaks without it.** Stated for Bogacz's
construction only, and faithfully to his text (R2-1). Each point below is anchored to the step of
his derivation it reads from; a point that goes beyond his text needs a source from the
literature before it enters the outline, or it is cut.

- **What is assumed Gaussian (fidelity to Bogacz).** In Bogacz the **prior over the hidden variable and the
  likelihood** are Gaussian (Eqs. 1–3). The **posterior need not be**: his own \(g(v)=v^2\) makes it
  non-Gaussian, which is why he approximates it (his §3, recalling §2.1, notes that it "may have a complicated shape").
  "Hidden states are represented in Gaussian form" should be written as "the generative model's
  densities over hidden states and inputs are Gaussian".
- **What breaks, step by step:**
  1. A Gaussian log-density is quadratic, so its gradient (Eq. 8) is **linear in a difference**
     between an activity and a prediction, divided by a variance. That difference is exactly what
     an error node computes by subtraction (Eqs. 10–11), and it is why each update reads only its
     own afferents. Under a non-Gaussian density, \(\partial\ln p/\partial\phi\) is in general
     **not** a scaled difference between a prediction and an activity, so no subtraction node
     computes it, and "prediction error" loses its canonical form. *Anchor: Eqs. 7–11, where the
     error terms are obtained by differentiating the Gaussian log-densities.*
  2. For the Gaussian, the log-normalizer depends on the variance only, not on the mean, so it
     drops out of the gradient in \(\phi\). In a family whose normalizer depends on the mean
     parameter, the gradient acquires a term involving that normalizer, which in general is an
     integral over the whole variable. **That quantity is not local to any unit**, so the failure
     is a failure of locality, not only of form. *Anchor: Eq. 7, where the normalizers collect into
     \(-\tfrac12\ln\Sigma\) terms and a constant. The non-locality claim goes beyond his text:
     source it or cut it.*
  3. The variance-learning rules (steps 6 and 10) are derived from the Gaussian's dependence on
     \(\Sigma\). Other families have other parameters and sufficient statistics, and nothing
     guarantees that their learning rules keep the Hebbian form. *Anchor: §2.4, Eqs. 15–21, and
     §5.1, Eqs. 57–66. The claim about other families goes beyond his text: source it or cut it.*
  4. The delta approximation keeps only a mode. For a Gaussian posterior the mode is also the mean;
     for a skewed or multimodal posterior gradient ascent returns a local mode, which need not
     summarize the posterior. *Anchor: §3, Eqs. 30–34, where the delta is introduced. The mode and
     mean comparison is general statistics, not his text: source it or cut it.*

### S2-3. Section 2.3: from Rao and Ballard to the free-energy principle (user's goal 3)

**Must cover, in this order:**

1. **Rao and Ballard (1999):** the canonical hierarchical network of visual cortex. Higher levels
   send predictions down, lower levels send residual errors up, and the network accounts for
   extra-classical receptive-field effects such as end-stopping. Earlier precursors are optional
   (Srinivasan et al., 1982 [verify]; Mumford, 1992 [verify]).
2. **What the free-energy principle adds** (Friston, 2005, 2008, 2010): a single variational
   objective for inference and learning; learned variances and covariances (**precision**),
   and attention cast as precision (Feldman & Friston, 2010); hierarchical dynamic models (Friston,
   2008); the extension to action as active inference (Friston et al., 2010 [verify]); the ambition
   of a unified brain theory (Friston, 2010).
3. **Reception.** The influence of the framework (Millidge et al., 2021, as a review) and the
   critiques: whether the principle is falsifiable or a modelling framework (Colombo & Wright, 2021;
   Gershman, 2019 [verify]; Bruineberg et al., 2022 [verify]); whether the theory is articulated
   enough to test (Kogo & Trengove, 2015); theory versus implementation (Spratling, 2013); the
   neurophysiological evidence (Walsh et al., 2020).
4. **Locality's role.** Bogacz states the two constraints as conditions of biological plausibility.
   **Rao and Ballard's model satisfied them fully and Friston's (2005) did not** (Bogacz, 2017, §1;
   his Appendix A gives the original). Locality also connects predictive coding to the credit
   assignment problem: predictive coding with local Hebbian plasticity approximates
   backpropagation (Whittington & Bogacz, 2017), against the weight-transport problem of
   backpropagation (Lillicrap et al., 2016). Canonical models lie on both sides of the constraint
   (line 180, second sentence).
5. **Where Bogacz stands.** Bogacz (2017) is a tutorial restatement of Friston (2005) in minimal
   form, modified and extended so that it satisfies both locality constraints. It is therefore
   the locality-satisfying presentation of free-energy predictive coding, and the reference the
   paper builds against (pointer to the notebook's definition of "the construction"; P1
   row 2-5).

### S2-4. Section 2.4: the challenges (user's goal 4)

**Must cover the user's three challenges, each with the current lines folded in:**

1. **No implementation-level specification.** The negative-firing-rate problem (line 207); which
   populations carry predictions and errors (Bastos et al., 2012; Keller & Mrsic-Flogel, 2018;
   Furutachi & Hofer, 2026), and the circuit proposals of line 184; connectomes do not reach a
   language system (line 208, rewritten below as S2-4a); the gap between theory and implementation (Spratling, 2013). Also
   line 147: the free-energy principle supplies no lexical semantics, alternatives or
   communicative goals, so a linguistic application has to supply them.
2. **Underconstrained precision learning.** Precision is learned (S2-2, steps 6 and 10) and can be
   assigned per level and per population, so a model can accommodate an observation after the fact
   (line 189). Candidates: Litwin and Miłkowski (2020) [verify]; Colombo and Wright (2021); Walsh et
   al. (2020).
3. **No empirical evidence for the Gaussian and locality stipulations.** The Gaussian: no
   independent evidence establishes Gaussian cortical representations (line 157). Locality
   (agent addition): **three-factor learning rules**, in which a global neuromodulatory signal gates
   plasticity (Frémaux & Gerstner, 2016 [verify]), show that biological plasticity is not confined
   to the two-factor locality Bogacz stipulates. The locality constraint is therefore a stipulation
   and not an established fact, which is the user's point.

Line 206 (the frameworks are contested) opens the subsection.

**S2-4a. The connectome sentence (approved by the user, 2026-09-27; R2-26).** Line 208 is replaced
by the text below, which separates three claims the line ran together: that no current connectome
covers a language network (a fact about the datasets); that no circuit is known to implement
scalar resolution (so there is nothing to check a circuit-level claim against); and that coverage
alone would not settle the question. The older background outline's "in any organism" is dropped,
since a fragment of human cortex has been reconstructed. At the user's instruction the text says
*scalar resolution*, not *scalar implicature*.

> Synapse-resolved connectomes now exist for the whole adult fly brain (Schlegel et al., 2024),
> for a cubic millimetre of mouse visual cortex with functional recordings (MICrONS Consortium,
> 2025), and for a cubic millimetre of human temporal cortex without them (Shapson-Coe et al.,
> 2024 [verify]). None covers a language network, and no circuit is known to implement scalar
> resolution, so there is nothing yet to check a circuit-level claim against. Even complete
> coverage would not settle the matter by itself, since a wiring diagram underdetermines the
> computation it supports (Bargmann & Marder, 2013 [verify]).

The two new works are described from the agent's knowledge and enter the reference list only after
they are checked against the papers.

### S2-5. Section 2.5: elicitation, falsifiability, and stipulations (user's goal 5)

**The user's three questions, and what the literature offers on each:**

1. **Is elicitation a good choice for learning what happened during inference?** The available
   data are offline elicitation (truth-value judgements, slider ratings; e.g. Degen et al., 2015;
   Xiang et al., 2022) and online measures (response times: Bott & Noveck, 2004 [verify];
   visual-world eye-tracking: Huang & Snedeker, 2009 [verify]; event-related potentials:
   Nieuwland et al., 2010 [verify]; mouse-tracking: Tomlinson et al., 2013 [verify]). An elicited
   response reports the **outcome** of inference, filtered through a response process, and not its
   **trajectory**. It bears on where inference settles and not on the order in which
   representations are computed, which is what question 2 asks. (The forward pointer to Section 4
   first proposed here is withdrawn under R2-29; Section 4 points back instead, §8 K19.)

   **1a. Does an elicited prior match the prior used in inference? (the user, 2026-09-27; R2-27)**
   The user's suspicion: offline elicitation of a prior invites conscious decision-making, which
   makes the elicited belief depart from the one used during automatic inference. The subsection
   gives a summary of the evidence **in at most three sentences** and **suspends its stance**
   (Entry 3b). Proposed text (agent draft):

   > Priors given to an observer explicitly are weighted less, and enter different computations,
   > than priors learned implicitly (Bévalot & Meyniel, 2024; Thakur et al., 2021), and the same
   > probabilities are weighted differently when they are described than when they are experienced
   > (Hertwig et al., 2004; Wu et al., 2009). A reported belief is the output of a second-order
   > readout, not the first-order state it reports on (Fleming & Daw, 2017), and an elicited prior
   > varies with the method that elicits it (Franke et al., 2016). Whether an offline elicitation,
   > by inviting deliberate judgement, yields a prior that departs from the one used in automatic
   > inference has not, to our knowledge, been tested, and this paper suspends its stance on it.

   Sources and caveats are in the agent's report of 2026-09-27: "explicit" in Bévalot and Meyniel
   (2024) and Thakur et al. (2021) means a prior *given to* the observer, not one *elicited from*
   them; part of the description–experience gap has been attributed to sampling error (Fox &
   Hadar, 2006). Every work here except Degen et al. (2015) is [verify] until read in full, and
   none is yet in the reference list. Degen et al.'s (2015) weaker-than-predicted prior effect
   is a case the suspended question bears on, but the text does not say so, since that would
   take the stance it suspends.
2. **What philosophy of falsifiability, given the observations available?** Falsifiability
   (Popper, 1959 [verify]); underdetermination of theory by evidence (Duhem, 1954 [verify]; Quine,
   1951 [verify]); **mimicry of representation and process**: for a given behavioural record,
   different pairs of representation and process can predict the same data (Anderson, 1978
   [verify]); a good fit is not by itself evidence (Roberts & Pashler, 2000 [verify]; Pitt & Myung,
   2002 [verify]); the flexibility of Bayesian models (Jones & Love, 2011 [verify]; Bowers & Davis,
   2012 [verify]). On these grounds the empiricist assumption that **a unique interpretation
   follows from an observation** fails whenever several constructions predict the same
   observation.
3. **How should stipulations be treated when judging whether a construction represents
   appropriately?** Stipulations are **auxiliary hypotheses** in the sense of Lakatos (1970)
   [verify], a protective belt around a hard core. Three practices follow from treating them so:
   stipulations are **declared**; they are **varied** where they can be; and each result is stated
   **with the stipulations it depends on**. The subsection states the three practices without
   forward pointers to where the paper applies them (R2-29); those sections point back here (§8,
   K19).

**Position (the user's instruction to take one, Q4, 2026-09-27; revised with R2-27 and R2-28;
wording is an agent draft).**
This paper does not accept the empiricist assumption that a unique interpretation follows
from an observation: an elicited outcome is compatible with several constructions, and a good fit
does not select among them. The suspended question of point 1a is enough on its own to support
this: while it is open, an elicited prior does not fix which prior an inference used. Rejecting
the assumption is not rejecting observation. It acknowledges that inquiry is bounded by
observability, and that any standard of falsifiability beyond this bound is made null by the bound
(cf. Section 0, where Marr's levels are adopted as a conjecture that works around the same bound). Stipulations are therefore treated as auxiliary hypotheses. A
construction is judged representationally appropriate only relative to its declared stipulations,
each result is reported with the stipulations it depends on, and a stipulation is varied wherever
it can be. Elicitation is taken as evidence about where inference settles, not about how it gets
there.

### S2-6. The footnote on four terms, at the end of Section 2 (user, 2026-09-27)

**Proposed footnote text** (the user's definitions, in Entry 6 form):

> In this paper, "the simulation", "the architecture" and "the model" are not used
> interchangeably. All three are part of the paper's proposal, and they differ in
> generality. *The simulation* is the Python implementation of the architecture in `main.ipynb`
> and `appendix_E.ipynb`. *The architecture* is the mathematical model as presently specified and
> defined; it comprises the simulation together with every convergence and identifiability claim
> that does not depend on the simulation. Appendix E's relay belongs to both. *The model* is the
> collection of all mechanisms this paper proposes, whether specified or underspecified.
> *The construction* is used in the notebook's sense: the general constraints that the
> free-energy principle imposes on a predictive-coding network, as explicated by Bogacz (2017)
> (main.ipynb text cell 3, preamble item 4). Each narrower term is an instantiation of the
> broader: the simulation instantiates the architecture, the architecture instantiates the model,
> and the model instantiates the construction. *The process*, finally, is the true process of
> scalar resolution that the proposal is about, and it is not part of the proposal. The
> architecture is an algorithm claimed to represent the process, and the simulation, as an
> instantiation of the architecture, represents the process through it. Neither representation is
> unique: the simulation is not the only possible instantiation of the architecture, nor is the
> architecture the only possible representation of the process.

**Ruling R2-2 (user, 2026-09-27).** The footnote stays **at the end of Section 2**. Any mention
of the four terms before it is qualified instead: "the simulation" becomes **"our simulation"**,
"the architecture" becomes **"our present architecture"**, "the model" becomes **"our proposed
model"**, and "the construction" becomes **"Bogacz's construction"**. The qualified forms carry
their sense without the definition, so Entry 5 is satisfied before the footnote; task L4 applies
them.

**Settled by the user, 2026-09-27 (R2-3):** the ordering is right (simulation, architecture,
model, construction, with "the construction" not part of the proposal), and **Appendix E's relay
belongs to both "the architecture" and "the simulation"**. The footnote draft above already
covers `appendix_E.ipynb` under "the simulation"; when applied, it names the relay under "the
architecture" too.

**Points still to settle (Q7):**

**Settled by the user, 2026-09-27 (R2-4):** the footnote also names **"the process"**, as defined
on 2026-09-24 (decision I14's finding; `agent/history.md` §19): the true process, which the
architecture is an algorithm claimed to represent. The process stands outside the instantiation
chain; it is related to the architecture by *representation*, not *instantiation*. The draft above
carries it, with the 2026-09-24 non-uniqueness clause.

**Settled by the user, 2026-09-27 (R2-5):** point 1 below, as proposed, and every term chosen at
L4's sites. **S2-6 is approved in full**; it is applied with Section 2's block.

**Former open points (Q7), now settled:**

1. **"Process" before the footnote.** R2-2's qualified forms cover four terms; the process was
   named afterwards. Before the footnote the outline uses the word generically, not for the true
   process: line 21, "a process operating under resource constraints" (the definition of
   algorithmic-level theories), and line 10, "human processing". Neither is a mention of *the*
   process, so the agent proposes leaving both as they are; if a mention of the true process is
   added before the footnote, it would be written "the true process", following the 2026-09-24
   wording.
2. **A sweep follows (L3).** After the footnote, the outline uses "the model" where the
   architecture is meant (e.g. line 328 "before the model runs", line 493 "The model does not
   learn Λ…"). Once the footnote is approved, every occurrence after it needs checking against the
   defined senses.

## 6. Pointers

### P1. Pointers to add in Sections 0–2 (user's rule, Entry 9)

Each row is a mention of the proposal that **survives** §§3–5, with the place that **first
formally describes** it. "Text cell 3 §n" means `main.ipynb` Text cell 3, section *n*. Section 3
numbers are the outline's current ones and **must be re-checked after Section 3's round** (§1.3).
Rows marked *check* need confirmation that the target is the first formal description and not a
later restatement.

| Row | Site (line) | Mention | Pointer |
|---|---|---|---|
| 0-1 | 10 | The utterance clamps the lexical state; situation and utility settle jointly | (see Section 3.4; main.ipynb text cell 3 §§4, 8.1) |
| 0-2 | 10 | The lexical representation is supplied, not inferred | (see Section 3.3; main.ipynb text cell 3 §4) |
| 0-3 | 11 | The even, width-sensitive coordinate of the utility basis | (see Sections 3.5 and 4.2.4; main.ipynb appendix C §8) |
| 0-4 | 18 | The *all* region | (see Section 4.1.2; main.ipynb text cell 4, Part C) |
| 0-5 | 42 | Appendix E's relay as the one circuit-level exception | (see Section 3.4; appendix_E.ipynb, E.2) |
| 0-6 | 11 | Algorithmic-level questions of representation, time and halting | (see Section 5.5) |
| 1-1 | 57 | The two evaluation criteria | (see Section 4.1.2; main.ipynb text cell 4, Part C); reformat the existing reference |
| 1-2 | 67 | The architecture has no within-trial dependency on unobserved utterances | (see Section 5.1, *Status of the present gain*; main.ipynb appendix B, *Alternative spaces*) *check* |
| 1-3 | 78 | A minimum lexical strength that rises with prior concentration | (see Section 4.1.5; main.ipynb text cell 6) |
| 1-4 | 86 | Finite lexical strength Λ makes the entry defeasible | (see Section 3.2; main.ipynb text cell 3 §4) |
| 1-5 | 87 | The hard limit Λ → ∞ recovers RSA's literal listener | (see Section 3.2; main.ipynb text cell 4, Part B) |
| 1-6 | 87 | The override law, \(\Lambda_{\mathrm{crit}}\approx\alpha\log 2n\) | (see Section 4.1.5; main.ipynb text cell 6, Eq. (41)) |
| 1-7 | 88 | The utility level reads a linear projection of \(\log L_0\) | (see Section 3.3; main.ipynb appendix D §5) *check* |
| 1-8 | 94 | The parallel anti-exhaustive direction | (see Section 4.1.4; main.ipynb text cell 4b); reformat the existing reference |
| 1-9 | S1-2 | Prior and entry in one residual | (see Section 3.2; main.ipynb appendix D §5) |
| 1-10 | 112 | The architecture does not stage the interpretation; the lexical entry is clamped | (see Section 3.4; main.ipynb text cell 3 §8) |
| 1-12 | 127 | Sections 4.2 and 5.2 examine endpoint orientation | (see Sections 4.2 and 5.2; main.ipynb appendix F); reformat |
| 2-4 | 171 | The implementation's sign convention | (main.ipynb text cell 3, preamble item 4) |
| 2-5 | S2-3 | Bogacz as the reference construction | (see Section 3; main.ipynb text cell 3, preamble item 4) |

---

## 7. Language sweep (Entry 6), applied last

### L1. British spelling

Measured on 2026-09-27. The outline mixes the two standards: British *favouring* (×2) and *centre*
sit beside American **behavior** (line 311), **behavioral** (line 429), **favors** (line 521) and
**neighbor**/**neighboring** (lines 505–506). These five are unambiguous and are corrected to
*behaviour*, *behavioural*, *favours*, *neighbour* and *neighbouring*.

The outline spells *-ize* throughout (*normalization* ×10, *maximizer*, *formalizes*,
*conventionalized*, …). *-ize* is standard British usage in Oxford spelling, and *-ise* is also
standard British usage, so the rule does not decide between them (Q8).

### L2. APA 7th in-text citations

- Three or more authors take "et al." from the first citation: line 77 "Degen, Tessler, and
  Goodman (2015)" → "Degen et al. (2015)"; line 92 "Cremers, Wilcox, and Spector (2023)" →
  "Cremers et al. (2023)".
- Every citation carries a year: line 180 "Whittington and Bogacz's standard" has none, but that
  sentence moves to §8 (K7), so the fix travels with it.
- Parenthetical citations use "&", narrative citations "and"; the sweep checks every citation in
  the revised Sections 0–2, including those added by §§3–5.

### L3. Complete sentences, and the four terms after the footnote

- Every outline bullet is a complete sentence (Entry 6). Directive bullets such as "Cite Marr
  (1982)…" are complete imperative sentences and comply.
- After S2-6 is approved, every occurrence of *the simulation*, *the architecture*, *the model*
  and *the construction* after the footnote is checked against its senses (S2-6, point 2). Before
  the footnote, L4 applies. *The process* is swept too: after the footnote, the generic
  "a running process" (line 462) and "a process to be priced" (line 469) must not be read as the
  true process.

### L4. The four terms before the footnote (user's ruling R2-2)

**Status: Approved by the user, 2026-09-27 (R2-5), every row as proposed.** Applied after
§§3–5, with the rest of §7.

Every mention before the end of Section 2 takes the qualified form. Measured on the baseline
(7ecc834), over the lines that stay in Sections 0–2. The term at each site was proposed by the
agent and approved by the user.

| Line | Now | Becomes | Why this term |
|---|---|---|---|
| 10 | "In this architecture, it is not." | "In our present architecture, it is not." | Joint settlement is proved of the specified architecture |
| 10 | "The model therefore does not first settle…" | "Our present architecture therefore does not first settle…" | Same claim |
| 10 | "This conclusion concerns the present architecture" | "…concerns our present architecture" | Same claim |
| 11 | "The model supports two qualified claims." | "Our present architecture supports two qualified claims." | Both claims rest on the specified architecture and its evaluation |
| 11 | "the model links extreme-favouring interpretations…" | "our present architecture links…" | The utility basis is specified |
| 42 | "The present model makes claims at both the free-energy-normative and… algorithmic levels" | "Our proposed model makes claims at both…" | The level claim covers every proposed mechanism, the alternatives level included |
| 67 | "The present architecture removes this within-trial dependency" | "Our present architecture removes…" | The objective is specified |
| 78 | "In the present model, retaining a not-all majority… requires a minimum lexical strength" | "In our present architecture, retaining…" | The override law is stated of the specified architecture (Eq. (41)) |
| 86 | "The present architecture makes the lexical entry defeasible" | "Our present architecture makes…" | Finite Λ is specified |
| 87 | "the model recovers the field…"; "the model's override law" | "our present architecture recovers…"; "our present architecture's override law" | Same |
| 88 | "The model's utility level reads a linear projection…" | "The utility level of our present architecture reads…" | Same |
| 94 | "the present model's normalized read-out" | "the normalized read-out of our present architecture" | The read-out is defined in the architecture (Section 3.6) |
| 112 | "The proposed model does not stage the downstream interpretation" | "Our present architecture does not stage…" | Joint settlement is the architecture's; "proposed model" would claim it of the unspecified alternatives level too |
| 118 | "The present model can encode exposure across trials" | "Our present architecture can encode…" | The learned gain is specified (the sentence becomes a pointer under S1-4) |

Also in this file's own drafts: IN3's thesis sentence says "the structure of the architecture",
which becomes "the structure of our present architecture"; S2-2 already writes "Bogacz's
construction". Any sentence added by §§3–5 is checked the same way when applied. Section and
table titles ("Proposed architecture", line 29 and the Section 3 heading) are titles, not
mentions, and are left as they are unless the user says otherwise.

### L5. "This paper", never "this dissertation" (the user's rule, 2026-09-27; R2-7)

Now in Entry 6 of the composition guide. Sites on the baseline, in the paper's own voice:
lines 7, 41, 56, 102, 111, 184, 218, 280, 303, 449 and 513 take *this paper* or *the paper*. Line
146 is deleted (S2-0) and line 151's column moves to §8 (K2), so each is fixed where it lands.
**Not changed:** the file's title (line 1, outline metadata, not the paper's text; the user may
rename it), the heading at line 5 (dissolved into Section 0 by IN1), and the genre labels
"[Doctoral dissertation]" and "[Unpublished doctoral dissertation]" in reference entries, which
APA 7th requires. The drafts in this file have already been changed.

---

## 8. Section 3 intake: content moved out of Section 2

A holding list. Each item is placed during Section 3's round, not in this one. Where an item
repeats content Section 3 already has, it is merged there rather than added again.

| Item | From line | Content | Suggested home |
|---|---|---|---|
| K1 | 145 | The world state is latent and the utterance observed; interpretation is listener-side inversion, not RSA's recursion | 3.1 or 3.2 |
| K2 | 151–155 | The *Role in the dissertation* column of the commitments table | Section 3 opening, *Section strategy* |
| K3 | 159 | Three objects kept distinct: posterior over field configurations, delta, \(q(\zeta)\) | 3.6 |
| K4 | 173 | The hidden state \((\varphi_S,\varphi_u)\); the quadrature grid approximates an integral and does not make the state categorical | 3.2 |
| K5 | 174 | Why the variational formulation is used although exact computation is possible | *Section strategy* (determinacy) or 3.1 |
| K6 | 179 | Locality is imposed before the architecture is built and fixes what is admissible | 3.1, requirement 3 |
| K7 | 180 | The architecture follows Whittington and Bogacz's (2017) standard of local Hebbian plasticity | 3.1 or 3.4 |
| K8 | 188–189 | Every variance fixed at one; no precision learning; the restriction narrows the architecture | 3.2 or a new "excluded machinery" item |
| K9 | 193–202 | Timescales and the damping bound; learning rate as \(\tau_\varphi/\tau_\theta\); \(\theta_u(0)=0\) at the tempered control; joint settlement; concavity not a proof against staged algorithms | 3.4 (merge with lines 260–265) |
| K10 | 209 | The architecture's substantive commitments: log-odds coordinate, exclusion-set entries, utility as the final level, unit variances, two-dimensional utility basis | Section 3 opening; cf. 5.6 *Stipulations* |
| K11 | 146, 209 | Appendix E's relay as a limited circuit-level proposal | 3.4 |
| K12 | 119 | The contrast between Levinson's defaults and the present proposal | 5.1, *Status of the present gain* |
| K13 | S2-2 (R2-1) | **Divergence from Bogacz on the Gaussian assumption.** Bogacz's prior and likelihood are Gaussian; the architecture's world priors are not (Beta and delta-like priors over \(s\)). It places its Gaussian assumption on the residuals of the field-valued levels over \(\mathbb R^K\) and represents the world prior as a fixed field \(\ell_0\) (main.ipynb text cell 3 §4). Section 3 states this divergence and why the construction's derivation survives it | 3.2 |
| K14 | S2-1 (R2-1) | The bounded proportion is carried in logit coordinates, so the field levels live on \(\mathbb R\) (main.ipynb text cell 3 §1, Eq. (1)); cf. Bogacz's remark on negative light intensities | 3.2 |
| K15 | 118 (R2-21) | The present architecture can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial | 5.1, *Status of the present gain* |
| K16 | S1-4 (R2-21) | **Section 5.1 states the alternatives proposal's answers to Section 1.6's four questions**: (a) exactly two members per level, (b) no, and its answers to (c) and (d), with a pointer back to Section 1.6. It also compares **how the proposal reaches its asymmetry with how Katzir (2007) reaches his**: the user notes elements of Section 5.1 that are quite similar to Katzir's proposal on this point. For Section 5.1's round, not this one | 5.1 |
| K17 | S1-5 (R2-22, corrected by R2-23) | **The architecture's scale is most aligned with Kennedy and McNally (2005)** (the user): a set of degrees with an ordering and a dimension, isomorphic to a real interval. Two points for Section 3 to state with it: (i) **the complete scale is initialized as the closed interval [0, 1]**, a totally closed scale in their typology: every entry is a subset of it, and *no* and *all* are anchored at its endpoints (Eq. (5), main.ipynb text cell 3 §3, item 2: \(E_{\textit{no}}=(0,1]\), \(E_{\textit{some}}=\{0\}\), \(E_{\textit{all}}=[0,1)\)). The mapping to \(\zeta\) comes **afterwards** (Eq. (1), §1; appendix A): the logit is a bijection only on (0, 1), so the endpoints have no \(\zeta\) coordinate, and the threshold \(\theta_L\) realizes them on the grid. The open interval belongs to the coordinate realization, not to the scale. (ii) Their dimension \(\delta\), what a predicate's scale measures, corresponds to the one world quantity a configuration represents, the proportion \(s\) (agent, pending) | 3.2 |
| K18 | 128 (R2-24) | **Why the state is continuous, without over-attributing the motivation** (the user): the scale is represented as a continuous state mainly because, given the predictive-coding framework, it could not have been otherwise. Line 128's "this common structure motivates a continuous state representation" credits the shared scale structure of quantifiers and adjectives with a choice the construction forced, which Entry 2 counts as overstating. Proposed text for Section 3.2 (agent draft): "The state is represented as continuous because Bogacz's construction requires it: its densities are Gaussian, and a Gaussian lives on the real line (see Section 2.1). That quantifiers and gradable adjectives both organize meaning over scales (Section 1.7) means that one representation serves both; it is not why the representation was chosen." Placed with K14 (the logit carries the proportion onto the real line), since the two sentences explain each other. **Scope (Q18, settled by the user, R2-25):** the claim holds within the construction. The earlier discrete-state notebook (Gu, 2026b) **failed the construction's constraints**; that *s* must be defined on a continuous scale is exactly why it was abandoned and everything rebuilt from scratch. The notebook is therefore evidence for the claim, not a counterexample to it. Section 3 is past the terms footnote, so the draft may say "the construction" in its defined sense | 3.2 |
| K19 | S2-5 (R2-29) | **Pointers back to Section 2.5**, added where the paper applies what Section 2.5 sets out, in place of forward pointers from Section 2.5: where Section 4 compares settled read-outs (elicitation as evidence about where inference settles, point 1); where Section 4.1.2 states that every verdict is conditional on the all-cell's boundaries (line 305: results stated with their stipulations, point 3); where Section 4.1.3 varies the grid parameters (stipulations varied where they can be, point 3). Form: (cf. Section 2.5) | 4.1, 4.1.2, 4.1.3 |


### 8.1 Verbatim text of lines leaving Sections 0–2 (baseline 7ecc834)

The intake table above abridges; the text as it stood is kept here so that nothing moved is lost. Section 2's lines follow the list, in full.

- **Line 118** → K15 (second sentence only): Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024). The present model can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial.
- **Line 119** → K12: Levinson's (2000) default generalized conversational implicatures are the nearest precedent for an inference that is not recomputed from scratch. They still differ from the present proposal because they remain keyed to an alternative set at the utterance and defeasible within the trial.
- **Line 128** → K18 (to be rewritten there): Quantifiers and gradable adjectives both organize meanings over scales. This common structure motivates a continuous state representation rather than a finite set of categories.
- **Line 134** → deleted (S1-6): None of these approaches tests whether an explicit alternative set is required for the effect, what algorithm fixes the scale's structure, or whether the standard two-stage division is appropriate.
- **Line 135** → deleted (S1-6): Predictive coding provides an explicit implementation constraint under which the prior and lexical entry can compete in one density and downstream representations can settle jointly.

**Section 2 as it stood (baseline lines 139–209), verbatim.** Its destinations are the S2-0 map; the lines bound for Section 3 are K1–K11.

````markdown
# 2. Predictive coding and the constraint that structures the model

## 2.1 Free energy, generative models, and model inversion

- The free-energy principle provides a variational account of how an adaptive system may maintain a generative model and infer hidden causes of observations. Predictive coding is one proposed process implementation (Friston, 2008, 2010; Bogacz, 2017).
- Define the observation \(u\), hidden cause \(s\), prior \(p(s)\), likelihood \(p(u\mid s)\), and posterior \(p(s\mid u)\). A generative model describes how hidden causes produce observations; perception inverts that mapping.
- In the proposal, the world state is latent, the utterance is observed, and interpretation consists of listener-side model inversion. This bidirectional inference should not be equated with RSA's recursive social reasoning.
- The dissertation makes a free-energy-normative claim and a predictive-coding-style algorithmic claim. It does not generally claim that a particular neural circuit implements the model. Appendix E's relay is the limited exception.
- The free-energy principle constrains inference and learning but does not provide lexical semantics, scalar alternatives, or communicative goals.

## 2.2 Three commitments of the canonical framework

| Commitment | Content | Role in the dissertation |
|---|---|---|
| **Unified objective** | Perception and learning minimize one variational free-energy functional. | It places state inference and parameter learning under one objective and makes the model's concavity and closed forms theoretically meaningful. |
| **Local computation and plasticity** | Units use their afferents, and synapses use the activities they connect. | It is the model's main design constraint and the answer to the first dissertation question. |
| **Gaussian machinery** | Densities are Gaussian or treated under a Laplace approximation. | It yields linear, precision-weighted errors and a quadratic objective. The model inherits this machinery while fixing all variances at one. |

- These commitments are methodological, not established facts about cortex. Canonical models differ in how strictly they satisfy locality, and no independent evidence establishes Gaussian cortical representations.
- Bogacz adds a further approximation: the posterior over hidden variables is represented by a delta at its most likely value. This is not a consequence of Gaussianity. A Laplace approximation can retain both a mode and covariance.
- Keep three objects distinct: the posterior over field configurations, the delta approximation at the settled field configuration, and the normalized read-out \(q(\zeta)\) over the world coordinate.

## 2.3 Variational free energy

- Present both standard decompositions:
  \[
  \mathcal F(q)=D_{KL}[q(v)\|p(v)]-\mathbb E_q[\log p(u\mid v)],
  \]
  \[
  \mathcal F(q)=D_{KL}[q(v)\|p(v\mid u)]-\log p(u).
  \]
  Free energy therefore upper-bounds surprisal.
- Clarify the sign convention. This background quantity is minimized; Bogacz and the implementation use its negative, also denoted \(\mathcal F\), and maximize it.
- Distinguish prediction error, surprisal, and variational free energy. Prediction error is a mismatch; surprisal is \(-\log p(u)\); free energy is an optimizable bound on surprisal.
- The hidden state is the pair of fields \(x=(\varphi_S,\varphi_u)\). The situation field \(\varphi_S\) is sampled on a fixed quadrature grid over \(\zeta=\operatorname{logit}(s)\). The grid approximates an integral over \(\zeta\); it does not turn the hidden state into a categorical variable.
- In a small state space, exact Bayesian computation would be possible. The variational formulation is used because it defines explicit recurrent dynamics whose implementation properties can be tested.

## 2.4 Local, error-driven message passing

- Higher levels send predictions downward through generative mappings. Lower levels compute prediction errors, and precision-weighted errors travel upward to update latent-state estimates.
- Locality is imposed before the architecture is built. It determines which messages and plasticity rules are admissible.
- The model follows Whittington and Bogacz's standard of local Hebbian plasticity. The broader literature contains canonical models on both sides of the locality constraint, which shows that locality is a substantive choice rather than a definitional property of predictive coding.
- The utility basis has two dimensions for tilt and width. At more than one utility dimension, a shared scalar weight is not locally learnable without additional machinery. Appendix E restores locality with a relay that sums the utility profiles in one dendrite, at the cost of another timescale.
- This pressure motivates the binary cascade proposed in Section 5.1. One complementary opposition per level requires only one utility dimension and therefore avoids the relay.
- Bogacz's model has no separate read-out stage. His state-unit activities are the represented quantities. A normalized posterior would require a global integral or sum; whether a read-out must itself satisfy locality remains open.
- Circuit-level proposals associate feedforward and feedback pathways with error and prediction signals, but the dissertation does not adopt those circuit identifications.

## 2.5 Excluded machinery

- Predictive-coding models commonly use precision weighting to modulate the influence of priors and errors. The present architecture does not. Every variance is fixed at one, so there is no precision learning.
- This restriction narrows the model and avoids one source of post hoc flexibility. It does not resolve the broader concern that predictive-coding models can be made overly accommodating through unconstrained precision and population assignments.

## 2.6 Timescales, recurrence, and joint settlement

- The model assumes
  \[
  \tau_\varepsilon\le \frac{\tau_\varphi}{4\lambda_{\max}(H)}\ll \tau_\varphi\ll \tau_\theta.
  \]
  Error units relax toward residuals, state units ascend the objective, and the slow parameter follows its learning rule.
- The critical-damping bound is a commitment of this architecture, not Bogacz's. It tightens as \(\theta_u^2\) and secures monotonic ascent under the implemented initial conditions, not convergence by itself.
- The learning rate is the ratio \(\tau_\varphi/\tau_\theta\). The model does not introduce a separate step-size parameter, although the ratio performs the same function.
- Learning begins at \(\theta_u(0)=0\), where the network equals the tempered control. This makes the reported utility effects displacements from a state the model passes through.
- Predictions descend and errors ascend, but bidirectionality alone does not rule out staged processing. The stronger result is joint settlement: given the clamped lexical field, \(\varphi_S\) and \(\varphi_u\) are inferred together as the unique maximizer of an objective strictly concave in both.
- Concavity ensures a unique solution but does not prove that no staged algorithm could reach the same solution. The claim concerns how this architecture computes the interpretation.

## 2.7 Limits of the framework and the level of the claim

- Predictive coding and the free-energy principle are influential but contested frameworks rather than established descriptions of cortical computation.
- The negative-firing-rate problem illustrates the gap between an algorithmic error signal and a neural circuit. Gaussian subtraction produces signed errors, whereas spiking neurons cannot represent negative firing rates directly. Proposed solutions use separate signed populations or alternative normalization schemes.
- Connectome-scale evidence does not bridge this gap for language. Existing synapse-resolved connectomes do not cover a system known to implement scalar implicature or vagueness resolution.
- The model is therefore presented as an algorithmic predictive-coding architecture. Appendix E's relay is a limited circuit-level proposal. The model's substantive commitments include the continuous log-odds coordinate, exclusion-set lexical representation, utility as the final level, unit variances, and a two-dimensional utility basis.
````

---

## 9. Questions for the user

All thirteen answered by 2026-09-27. Kept as the record.

- **Q1. The composition guide as applied.** *Confirmed by the user:* Entry numbers run on (1–9);
  Entry 6 sits in Section 1; the how-to-apply paragraphs stay. Entry 5b's `(c.f. "work")` is now
  `(cf. "work")` (applied 2026-09-27).
- **Q2. The thesis sentence (IN3), and "algorithmic specification" for "algorithmic goal"
  (IN4).** *Approved by the user.*
- **Q3. Chierchia, Fox and Spector (2012).** *The user added the chapter as
  `agent/literature/Chierchia_scalarimplicature_2012.pdf`.* S1-1 and S1-2 are now checked against it, with
  page references; three corrections to the agent's first reading are listed in S1-1.
- **Q4. Stance in S1-2 and S2-5.** *The user: take a position.* Both positions are drafted in
  place.
- **Q5. The space of the Gaussian (S2-1).** *The user: the family as a whole.* Added to S2-1.
- **Q6. The Gaussian hazard (S2-2).** *Settled by the user (R2-1).*
- **Q7. The four-term footnote (S2-6).** *Settled by the user (R2-2 to R2-5).*
- **Q8. Spelling.** *Confirmed: Oxford spelling* (*-ize*, with British *-our*, *-re*, *-yse*).
  Entry 6 of the composition guide now says so.
- **Q9. Section titles.** *Confirmed* (IN1, S1-5, S2-0).
- **Q10. Word allocation.** *Confirmed:* outline metadata outside Section 0, re-derived after this
  round.
- **Q11. The outlines.** *The user:* `integrated_outline.md` is the outline now maintained;
  `background_sections.md` and `sections_3-6.md` are kept as reference in case anything is needed
  from them. Added to `agent/agent.md` §1 on 2026-09-27, with this file and the chapter. The
  reference list then moved into the integrated outline (R2-6).
- **Q12. Baseline commit.** *Settled:* 7ecc834.
- **Q13. Scope of this round.** *Confirmed:* the round ends with the approval of §§3–7; Section
  1.8's synthesis (S1-6) and the placing of §8's intake follow.
- **Q14. Chomskian locality (S1-1).** *The user: yes (R2-12).* Should the "local" footnote also say that the scope sense of
  local implicature differs from Chomskian locality, not only from Bogacz's?
- **Q15. Stalnaker (S1-8).** *The user: the context set (R2-13); the argument's integrity examined
  in S1-8.* Is the context set (Stalnaker, 1974, 1978, 2002) the representation
  meant, or the 1968 selection function of conditionals? And is the proposed position (distinct by
  kind; coarsening and refinement; neither an instance of the other) the one to take?
- **Q16. The context-blind footnote (S1-9).** *The user: first calibration approved, second not
  adopted (R2-14).* Accept the two calibrations: "the resolution of O's
  output against the context" for "O takes context as input", and the added clause that the
  lexical field is supplied rather than composed?

- **Q17. Line 128 (S1-5).** *The user: move it, and do not over-attribute the motivation (R2-24;
  §8, K18).*
- **Q18. Scope of "could not have been otherwise" (K18).** *The user: within the construction; the
  discrete-state notebook (Gu, 2026b) failed its constraints and was abandoned for that reason
  (R2-25).*
---

## 10. Rulings

The user's rulings in this revision, in order. Each is recorded in full at the site named.

| Ruling | Date | Content | Site |
|---|---|---|---|
| R2-1 | 2026-09-27 | The background is about the literature and faithful to it; divergences go to Section 3 | S2-0; Entry 8 |
| R2-2 | 2026-09-27 | The four-term footnote stays at the end of Section 2; qualified forms before it | S2-6; L4 |
| R2-3 | 2026-09-27 | The order simulation, architecture, model, construction; Appendix E's relay in both the architecture and the simulation | S2-6 |
| R2-4 | 2026-09-27 | The footnote names "the process" | S2-6 |
| R2-5 | 2026-09-27 | L4's terms and the generic "process" before the footnote approved | S2-6; L4 |
| R2-6 | 2026-09-27 | **Applied.** The reference list moved from `background_sections.md` to the end of `integrated_outline.md`, unchanged but for its scope paragraph; outline line 3 and `agent/agent.md` (file map, coupling 11) updated; `background_sections.md` keeps a one-line note. Checkpoint 054d7e4; commit 5bb5c22 | §1.1 |
| R2-7 | 2026-09-27 | "This paper", never "this dissertation" | Entry 6; L5 |
| R2-8 | 2026-09-27 | "Local" in the grammatical sense is kept, with a footnote separating it from the locality argued for | S1-1 |
| R2-9 | 2026-09-27 | The thesis statement in the user's revised wording | IN3 |
| R2-10 | 2026-09-27 | Stalnaker's possible worlds: not a priori, antecedently given, not a Bayesian prior | S1-8 |
| R2-11 | 2026-09-27 | A footnote: μ_u is context-blind, so our present architecture need not commit on compositionality; O's resolution against context maps to the L–S path | S1-9 |
| R2-12 | 2026-09-27 | The "local" footnote also separates the scope sense from Chomskian locality | S1-1 |
| R2-13 | 2026-09-27 | S1-8 concerns Stalnaker's context set; the argument's integrity examined there | S1-8 |
| R2-14 | 2026-09-27 | S1-9: "the resolution of O's output against the context" approved; the supplied-lexical-field clause not added, since the composition distinction is suspended at a different level | S1-9 |
| R2-15 | 2026-09-27 | S1-8 keeps the Latin, in the standard senses, fixed by one opening sentence | S1-8 |
| R2-16 | 2026-09-27 | The user's "priori" is epistemological (resolved against prior knowledge, i.e. a posteriori), never "antecedently given"; depending on experience entails being contextual or antecedently given. The agent's equivocation charge withdrawn | S1-8 |
| R2-17 | 2026-09-27 | S1-8's outline text: the user's paragraph verbatim, followed by the set-versus-measure analysis | S1-8 |
| R2-18 | 2026-09-27 | S1-8 ends: "The context set and the Bayesian prior share the same kernel", with the condition and the definition of kernel drafted | S1-8 |
| R2-19 | 2026-09-27 | "Kernel" in S1-8 is the standard mathematical definition, stated in place; no notebook pointer | S1-8 |
| R2-20 | 2026-09-27 | S1-3 revised in the light of S1-8: the tension read at the level of kernel and measure | S1-3 |
| R2-21 | 2026-09-27 | The background does not tell the reader the alternatives proposal's answers to S1-4's questions ((a) two and only two; (b) no); line 118's sentence and pointer rows 1-11, 1-13 withdrawn; Section 5.1 states them and compares with Katzir (K16) | S1-4; §8 |
| R2-22 | 2026-09-27 | The proposal is most aligned with Kennedy and McNally (2005); stated in Section 3, not in Section 1.7 (R2-21); pointer row 1-14 withdrawn | S1-5; §8 K17 |
| R2-23 | 2026-09-27 | Correction: the architecture initializes the complete scale as the closed interval [0, 1] (Eq. (5)); the logit mapping and \(\theta_L\) come afterwards. The agent's first K17, which called the scale open with approximated closed ends, was wrong | §8 K17 |
| R2-24 | 2026-09-27 | Line 128 moves out of Section 1.7 (Q17); in Section 3 the continuous state is attributed mainly to the framework's requirement, not to the shared scale structure | S1-5; §8 K18 |
| R2-25 | 2026-09-27 | The continuous state is required by the construction: the discrete-state notebook (Gu, 2026b) failed its constraints and was abandoned for that reason | §8 K18 |
| R2-26 | 2026-09-27 | Line 208's connectome sentence replaced by S2-4a, approved, with "scalar resolution" | S2-4a |
| R2-27 | 2026-09-27 | S2-5 gains point 1a: at most three sentences of evidence on whether an elicited prior matches the prior used in inference, with the stance suspended | S2-5 |
| R2-28 | 2026-09-27 | The suspension suffices to support rejecting the empiricist assumption; rejecting it means inquiry is bounded by observability, and any standard of falsifiability beyond this bound is made null by the bound | S2-5 |
| R2-29 | 2026-09-27 | S2-5 carries no forward pointers to the paper's own method; the later sections point back to Section 2.5 instead (K19). P1 row 2-6 withdrawn | S2-5; §8 K19 |
| R2-30 | 2026-09-28 | ER1 approved: the classification does not fix the processing architecture; our recurrence is one implementation and does not adjudicate it | §12 ER1 |
| R2-31 | 2026-09-28 | ER5 approved: plausibility needs a grading, of which a measure is one kind; the \(\alpha_{\mathrm{rsa}}\) limit carries its condition | §12 ER5 |
| R2-32 | 2026-09-28 | Point 4 held for a closer look this round, as task T-ER4 | §12 ER4 |
| R2-33 | 2026-09-28 | ER7 approved: identifiability relative to observations and auxiliary assumptions; whether the assumption is empiricism's is task T-ER7 | §12 ER7 |
| R2-34 | 2026-09-28 | ER8 approved: three kinds of prior kept apart; the evidence motivates testing the link | §12 ER8 |
| R2-35 | 2026-09-28 | ER12 approved: Bogacz's constraints are necessary conditions; §2.4's headings, connectome and three-factor sentences narrowed | §12 ER12 |
| R2-36 | 2026-09-28 | ER13 and ER14 approved as the agent recommended | §12 ER13, ER14 |
| R2-37 | 2026-09-28 | ER2, ER3, ER6, ER9, ER10 and ER11 are fixed as is accurate to the literature and to fact; the agent checks each against its source before applying | §12 |
| R2-38 | 2026-09-28 | T-ER4 items 1–3: "kernel" is the kernel of a homomorphism on propositions (restriction; the prior's null ideal), the Boolean version in the text and the linear version as a footnote under it; the agent to inspect the consequence for {χ, ker χ} | §12 ER4 |
| R2-39 | 2026-09-28 | T-ER4 item 4: the condition \(C=\operatorname{supp}P\) carried into the synthesis; the Eq. (6) \(\chi_y\) problem and its fix recorded under T-ER4 | §12 ER4 |
| R2-40 | 2026-09-28 | T-ER7 option (A): the assumption is named as the idea of a crucial experiment (Bacon, 1620), which Duhem (1954) rejects; "empiricist" dropped | §12 ER7 |
| R2-41 | 2026-09-28 | Q24: the Voronoi cell is part of the stipulation, not a consequence: \(\theta_L\) is defined through \(n\) so that the all-region is the Voronoi cell of *all* given \(n\), which is why Eq. (A5) has its form | §13 S3-3, S3-6, S3-9 |
| R2-42 | 2026-09-28 | Q19: Bogacz footnotes cite sections and equations, not pages | §13 S3-R4 |
| R2-43 | 2026-09-28 | Q21: the outline uses the notebook's "base world prior" | §13 S3-R5, S3-2 |
| R2-44 | 2026-09-28 | Q22: the relay moves from 3.0's costs to 3.4 with its attribution; a free matrix's unidentifiability is written into appendix B, and the relay's introduction points there | §13 S3-0, S3-4, S3-10 |
| R2-45 | 2026-09-28 | Q23: *Stipulations* removed from 5.6 with no pointer; the O corner moves to 5.2 | §13 S3-7 |
| R2-46 | 2026-09-28 | Q25: some unbounded coordinate is forced; choosing logit is the stipulation, named in Section 3; matching notebook fix | §13 S3-2, S3-11 |
| R2-47 | 2026-09-28 | Q26: \(m=2\) is stipulated, motivated by independent tilt and width | §13 S3-5 |
| R2-48 | 2026-09-28 | Q27: K17 (ii), Kennedy and McNally's dimension as the proportion \(s\), is included | §13 S3-2 |
| R2-49 | 2026-09-28 | Q28: K12, K15, K16 and K19 wait for the Section 5.1 and Section 4 rounds | §13 S3-8 |
| R2-50 | 2026-09-28 | Q29: the motivation for choosing logit confirmed (log-gain threshold; reflection symmetry; the standard coordinate for a proportion) | §13 S3-2, S3-11 |
| R2-51 | 2026-09-28 | Q20: the framing of \(\varphi_S\) confirmed (a variational belief, not a prior; \(\ell_0\) plays RSA's \(P(s)\) only in the literal-listener limit) | §13 S3-2 |
| R2-52 | 2026-09-28 | Section 3 as applied at efa2ba3 approved, apart from the seven points of §14; the earlier notebook is never mentioned in main or the paper (point 1) | §14 |
| R2-53 | 2026-09-28 | Q30: "§" for every reference to a paper section, inside sentences too | §14.3 F2 |
| R2-54 | 2026-09-28 | Q31: main.ipynb's appendices are "nb appdx. X", declared at first mention; text cells "nbtc N" | §14.3 F3 |
| R2-55 | 2026-09-28 | Q32: both read-outs reported (confirmed); the mode position criterion is the headline and the q criteria are auxiliary, for comparison with RSA, across Sections 3–6; 3.6 now, Sections 4–6 as tasks T4-1 to T6-1 | §14.3 F7 |
| R2-56 | 2026-09-28 | Q33: the "§" and nbtc / nb appdx. rules enter the composition guide's Entry 9 | §14.3 CG7 |
| R2-57 | 2026-09-28 | No citation of Gu anywhere in the paper; *Project materials consulted* removed with its last entry | §14.5 |
| R2-58 | 2026-09-29 | Q34: the state variables are real-valued (forced); the continuity of the world scale is stipulated, motivated by §1.7; logit is stipulated. Corrects R2-46 | §15 S3R1 |
| R2-59 | 2026-09-29 | Q35: the reflection-symmetry motivation for logit is dropped (amends R2-50); two motivations remain | §15 S3R1 |
| R2-60 | 2026-09-29 | Q37: the coupling condition \(\langle\mu_u,\sum_yc_y\rangle\neq0\) is a stipulated restriction, not forced; the Bogacz attribution is narrowed in the outline and the notebook | §15 S3R3 |
| R2-61 | 2026-09-29 | Q40: the stipulated rule is that the inventory contains *at least one* entry together with its kernel, not every entry with its kernel; *all* is not an exception. Under the proposed alternatives level, each level contains a pair and only a pair of entries, each the kernel of the other | §15 S3R11(c) |
| R2-62 | 2026-09-29 | Q41: the objective and the two conditions on \(B\) enter 3.3; 3.5 stays where it is | §15 S3R12 |
| R2-63 | 2026-09-29 | Q37, reconfirmed: the coupling condition is marked as a stipulation, and the Bogacz attribution is narrowed | §15 S3R3 |
| R2-64 | 2026-09-29 | Q38: appendix A's sentence reads "exact zero is not distinguished from proportions below half an atom; if the language user's resolution is the architecture's, natural language shares that limit" (applied) | §15 S3R6 |
| R2-65 | 2026-09-29 | The relay finding moves to `revision 3.md`, which lists what is known; S3R7 and Q39 are superseded there; the plan is set later | §15 S3R7; revision 3 |
| R2-66 | 2026-09-29 | Q36: the default base world prior's motivation confirmed as proposed (symmetric about the midpoint; unimodal; positive at every node, so \(\ell_0\) is finite); applied to 3.2 and text cell 3 §3 item 4 (S3R-NB2) |
| R2-67 | 2026-09-30 | Round S4 opened: carried tasks (T4-1 to T4-4, K19, R3-T5), the agent's review items recorded as tasks S4-a to S4-c, and the user's ten points S4-1 to S4-10; Q42–Q50 open | §16 |
| R2-68 | 2026-09-30 | Q42: mass criteria renamed in main.ipynb markdown and comments; print labels and outputs later (S4-T1) | §16.5 |
| R2-69 | 2026-09-30 | Q43: peak→mode and no bare criterion applied to §3 in this round; §§5–6 sites are T5-3, T6-2 | §16.5 |
| R2-70 | 2026-09-30 | Q44: §4.1's hypothesis concerns implicature, stated globally; strengthening is an additional finding stated as a directional prediction; the agent's change-against-baseline H1 withdrawn | §16.5 |
| R2-71 | 2026-09-30 | Q45: "extreme-favouring" is reading (iii), movement toward the upper extreme relative to the elicited prior; checked against our data and Xiang et al. | §16.5 |
| R2-72 | 2026-09-30 | Q46: rows named Beta(1,1) and N(0,1) in ζ | §16.5 |
| R2-73 | 2026-09-30 | Q47: §3.2 names the finite-Λ stipulation the override stipulation | §16.5 |
| R2-74 | 2026-09-30 | Q48: "empirically" kept for simulation results, with a footnote: empirical = not knowable by reasoning alone, human data and simulation alike | §16.5 |
| R2-75 | 2026-09-30 | Q49 suspended for further examination | §16.5 |
| R2-76 | 2026-09-30 | Q50: composition guide Entry 2c as proposed | §16.5 |
| R2-77 | 2026-09-30 | Q51: §4.1's domain is where the lexical entries hold (above the override threshold) | §16.7 |
| R2-78 | 2026-09-30 | Q53 (second item): H1/H2 become Conjectures I and II in nb appdx. F now and in §5 as T5-4 | §16.7 |
| R2-79 | 2026-09-30 | Q52: the (256, 2048) check run; at Z=6 the counterexample is a resolution effect (H1 holds over the whole domain at K≥201), and from Z=7 H1 fails over most of the domain; §4.1.0 states H1's support conditional on Z | §16.7 |
| R2-80 | 2026-09-30 | Q55: §4.2's H1 is judged against the elicited prior with the literal listener as the model quantity (a qualitative decision); Appendix F to sweep n and Λ (S4-11); no statistic compared with LG/QF (S4-13); the endpoint convention is the architecture's scale structure (S4-14); flip probe recorded; Q56–Q58 open | §16.9 |
| R2-81 | 2026-09-30 | Candidate (b) corrected: it asks where a mechanism not yet in the architecture would act (at the flip); (a) may instantiate it; presented to the reader as a conjecture (T5-7) | §16.11 |
| R2-82 | 2026-09-30 | Q56: no principled answer on whether Experiment 3 is literal; §4.2 reports a fixed-θ_u result and the full network's | §16.11 |
| R2-83 | 2026-09-30 | Q57: n and Λ swept on the same powers of two, 2^2 to 2^10; the fit located between the plane's points and stated apart from it | §16.11 |
| R2-84 | 2026-09-30 | Q58: the flip findings belong in §4.2; held in the audit for now | §16.11 |
| R2-85 | 2026-09-30 | Q59: §4.2 reports the literal listener beside the full network | §16.13 |
| R2-86 | 2026-09-30 | Q60: the fit located between the plane's neighbouring points, reported apart from the plane | §16.13 |
| R2-87 | 2026-09-30 | Q61: n from 2^2 to 2^7 at Z=6 (θ_L < Z), Λ from 2^2 to 2^10 | §16.13 |
| R2-88 | 2026-09-30 | Q54 run: θ_u's growth does not move the mode (the field is at Eq. 24's limit); the utility field's re-projection on the wider grid does, through the basis's centring from Z=7 and the wider domain from Z=8 | §16.13 |
| R2-89 | 2026-09-30 | Q62: the degree-zero endpoint image takes its endpoint count's Voronoi cell at the given n; the other four positions are equally spaced (R1/R2 reading open, Q64) | §16.15 |
| R2-90 | 2026-09-30 | Note: the striped/spotted sets are count scales, carrying an atomicity of their own; recorded for when the sweep is read | §16.15 |
| R2-91 | 2026-09-30 | Q64: partition R1 (endpoint cell at n, four equal-width cells over the rest), in both roles, for the n × Λ sweep | §16.17 |
| R2-92 | 2026-09-30 | Q65: the elicited prior stays uniform in s within each cell; round S4 fully specified, awaiting the word to apply | §16.17 |
| R2-93 | 2026-09-30 | S4-F4 held as an open task until a code change; §4.2 states every new result and the pooled figure (Q49 resolved: stated with the results); §4.2.1 describes the set-up (S4-15 to S4-22) | §16.18 |
| R2-94 | 2026-09-30 | Point 7 needs numbers only the flip audit printed, so Code Cell F gains block F.12 (the antonym relation); S4-F4 is fixed in the same change; the flip audit's F2 and F5 move to §4.2 and nb appdx. F §8, F3 and F4 stay held (Q58) | §16.18 |
| R2-95 | 2026-09-30 | §4.1.1 becomes the set-up: roles of q_lit and the tempered control, both baseline choices as stipulations, the name 'literal listener', the five priors (Gaussian as stipulated default, §3.2), why not Degen et al.'s priors; §4.1.4's set-up bullets move there (S4-25 to S4-30); Q66 open | §16.19 |
| R2-96 | 2026-09-30 | Q66: the principled reason is how Degen et al.'s prior is collected (one slider response per participant; §2.5), so §4.1 is a model-primitive evaluation; R2 goes into the paper, in §1.3's wonky-world background, citing their repository, and §4.1.1 points there; numbers computed from another source's data need no notebook print (agent.md rule exception) | §16.19 |
| R2-97 | 2026-09-30 | Q67: §4.2.1's stipulation (a) carries the caveat that Xiang et al.'s prior is also pooled from single responses; §4.2's results conditional on it | §16.19 |
| R2-98 | 2026-09-30 | Q58 settled: the flip findings go to §4.2 now; §4.2.6 *The antonym flip* added (F1, F3, F4; F2 and F5 already in §4.2.1), pointer in §4.2.1 (S5-1); the notebook prints them under open task S5-2 (block F.13, nb appdx. F §9); R2-96's exception does not apply | §17.1 |
| R2-99 | 2026-09-30 | The agent's eight findings from reading §§5–6 as they stand are recorded as tasks S5-3 to S5-10 (the user: "yes, record those as tasks") | §17.2 |
| R2-100 | 2026-09-30 | The new discussion is §5.0, *Locating the asymmetry between zero and one by elimination*, so §§5.1–5.7 keep their numbers (S5-12 withdrawn); both candidates listed, no position; Q72 confirmed (one candidate suffices, with the width qualification); Q74 confirmed and the two citations verified; Q71 agreed (the O-corner sentence sits beside the μ_u sentence); §5.1 introduces the alternatives level as one resolution (S5-13) | §§17.5–17.6 |
| R2-101 | 2026-09-30 | Q68: §5.2 reports the difference between the classes and reads it neither way, mentions §5.0's observation on the minimum adjective's cut with a pointer, and suspends a conclusion until φ_L is unclamped and the difference is viewed with the relative class. Q69: option (c), the pattern by image type, the prior named as the suspect, and no causal claim, the evidence being insufficient | §17.8 |
| R2-102 | 2026-10-01 | §5.1's primary motivation is both locality and the asymmetry between antonyms (the user); §5.1 specified on that basis; the agent's observation on the reference point c is withdrawn as stated; Q75–Q78 open | §17.9 |
| R2-103 | 2026-10-01 | Q75 approved (item 7). Q76: one cut per level and one gain for the architecture; two options for θ_A are left open, each with its consequence stated. Q77: the four motivations are stated together, each with its ground and the robustness of that ground, with no primary/secondary split. Q78: the Katzir comparison is to be looked into further (findings in §17.11) | §17.11 |
| R2-104 | 2026-10-01 | Q80 confirmed. Q81/Q84: the precedent for locality as a bound on computation goes in a footnote to §5.1, referring to two lines of literature, syntax and cognitive science; whether to promote it to text in Section 2 is decided later (S5-15) | §§17.13–17.14 |
| R2-105 | 2026-10-01 | The footnote also carries the probabilistic-inference line; it no longer says the cited senses of 'local' differ from Bogacz's, because the user's intuition is that several are the same sense or its predecessors; the concept of locality across these papers is examined later (S5-17) | §17.15 |
| R2-106 | 2026-10-01 | No derivation of θ_A's dynamics: outside this paper's scope. §5 states the conjecture on θ_A as it is, with what remains to be derived listed explicitly. On affirmability the paper makes no causal claim and no claim of its absence; that could be established only after the dynamics are derived in full and compared with Vickers; the suspension is stated explicitly. The probe of §17.17 is not used in the paper | §17.18 |
| R2-107 | 2026-10-01 | Zero and one in §5.0's title are the two endpoints of a scale: a minimum-class adjective is truer towards zero, a maximum-class adjective truer towards one; the agent's gloss (one endpoint taken as false and as true) is withdrawn. The point about Vickers is not whether affirmability causes the asymmetry but whether §5.0's two candidates are essentially the same solution; R2-106's sentence on a causal claim is replaced, the rest of R2-106 stands | §17.19 |
| R2-108 | 2026-10-01 | Q88: antonyms share one scale, whose two endpoints are zero and one; sharing does not make the pair a partition, which always rests on an entry and its kernel, not on antonymy; the user's conjecture is that the pair shares the scale without partitioning it; sharing is defined on the scale's identity, not on the pair's presence in one ensemble during inference. Q89: 'What the conjecture connects' stays. Q87: the conjecture is its own subsection of §5.1 | §17.20 |
| R2-109 | 2026-10-01 | Q90: in §5.0 'scale' means the degrees and the dimension under one order, orientation belonging to the entry; the well-definedness of that identity is to be examined (S5-24). Q92: the conjecture that an antonym pair shares a scale without partitioning it carries a number; its wording waits on S5-24 | §17.21 |
| R2-110 | 2026-10-01 | Degree semantics is a source of inspiration, not the ground of scale identity: well-definedness is an algebraic property, and several definitions of identity can each be well defined (S5-24 restated). The user rejects 'not open' = 'closed': a half-shut door is neither. Affirmability is the user's own notion: not being false does not suffice to affirm as true; it maps to Boolean logic and is not reduced to it; Vickers is a comparison, not the definition (S5-26). The user: affirming *empty* rests on affirming absence, the zero of the scale | §17.22 |
| R2-111 | 2026-10-01 | The user withdraws R2-107's sentence on the classes (a misremembered meaning of minimum-class); the rest of R2-107 stands. Full and empty occupy the same scale and have different orderings: the scale is the degrees and the dimension, the ordering belongs to the adjective (corrects R2-109's 'under one order'). S5-22 is withdrawn, so §4.2's 'degree zero' stands. Q97: S5-26 approved | §17.23 |
| R2-112 | 2026-10-01 | Q98: in §5.0's title zero and one are the minimum and maximum of an adjective's own ordering. Q96: the table of identities is the examination of well-definedness, and §5.0 states at which level its notions are defined (S5-28; S5-24 closed). Q94: Rotstein and Winter (2004) cited in a footnote as a precedent (S5-27) | §17.24 |
| R2-113 | 2026-10-01 | Q83 (a): reading A, the second interpretation of *some* is the whole domain its entry leaves open. Q83 (b): all three reasons accepted (cardinality, kernel, affirmability). A third solution: the negation takes in both *all* and *not all*, θ_A sits at −θ_L and the resolved region is false everywhere; the user's conjecture is that utility resists it, to be verified when the dynamics are derived. Q82, Q79 (c), Q79 (d) approved | §17.25 |
| R2-114 | 2026-10-01 | A θ_A at −θ_L is not contradictory: the structure forbids the region below −θ_L from being readmitted at the alternatives level, whatever the solution of θ_A; this is where the proposal differs from Katzir. §17.25's 'contradictory outcome' is withdrawn; §17.26 amended in place | §17.27 |
| R2-115 | 2026-10-01 | No readmission holds at high lexical strength, where the framing denies a crossing of −θ_L; at soft lexical strength a crossing may still happen. Answers Q100; §17.26 amended in place | §17.28 |
| R2-116 | 2026-10-01 | Q99: the upper bound is answered as the lower. The proposal is that at high lexical strength a crossing of either lexical cut is resisted, and at low lexical strength it is possible; the bound stays ±θ_L. §17.26 amended in place | §17.30 |
| R2-117 | 2026-10-01 | θ_A is inclusive: the resolved region contains the degree at which the cut sits, so at +θ_L it admits the *all* reading. §17.30's consequence (all excluded at high lexical strength) is withdrawn; the user's [−θ_L, θ_L] is restored; §17.26 amended in place | §17.31 |
| R2-118 | 2026-10-01 | The point of the flip: a minimum adjective is evaluated as true on [θ_A, θ_L], the alternative cut at its zero end and the lexical cut at the other. It had not been framed so; §17.26's conjecture bullet, first placement and *some* bullet are amended in place | §17.32 |
| R2-119 | 2026-10-01 | Q101: the flip is the difference at the alternatives level between *some*, [−θ_L, θ_A], and a minimum adjective, [θ_A, θ_L]. Conjecture II is to be revised: a minimum-class adjective is comparable to a flipped *some*, a maximum-class adjective to *some*, a relative adjective probably to *most* | §17.33 |
| R2-120 | 2026-10-01 | Conjecture II takes §17.34's wording: in its own ordering an adjective of any class is true from a cut up to the top, the form [θ_A, θ_L] of a flipped *some*; the cut lies just above zero (minimum), in the interior, probably as *most* (relative), at one, coinciding with *all* (maximum); on a shared scale the minimum adjective has the form of a flipped *some* and its maximum antonym that of *some*. Relocation to Section 5 under consideration | §17.35 |
| R2-121 | 2026-10-01 | Q103: the map §4.2 ran is the case of Conjecture II in which each class's cut rests on a lexical cut. Q105: Conjecture II is stated without figures. Notebook appendix F: not 'the data show' but 'what the data also suggest'. The split of §17.35 (map as a stipulation in §4.2.1; conjectures in Section 5) is the specification | §17.36 |
| R2-122 | 2026-10-01 | The O corner enters Section 5 as a conjecture (Conjecture IV, §5.1): an entry whose literal reading requires the alternative cut to rest on zero is not lexicalized; *some* reaches its literal reading at +θ_L, *not all* would need −θ_L. What remains to be derived for it is stated with it | §17.41 |
| R2-123 | 2026-10-01 | What separates *not all* from a minimum adjective is the type, not an observation at zero: an entry of the type of quantification requires a settled literal reading to be lexicalized; an adjective does not. §17.41's sentence on the minimum adjective is withdrawn; §17.26 amended in place | §17.42 |
| R2-124 | 2026-10-01 | The pointer from Conjecture IV's open point to Conjecture I is kept. Chierchia (2010) is read for comparison; five points of comparison found, none specified (Q106) | §17.43 |
| R2-125 | 2026-10-01 | Conjecture I is taken from Chierchia (2010) and cites it where it is stated (S5-34). Of §17.43's candidates: (b) the counting precedent is a footnote to Conjecture IV's open point; (c) is not carried; (d) supervaluation is a footnote in §5.0 (S5-35) | §17.44 |
| R2-126 | 2026-10-01 | Conjecture I's citation is worded "Atomicity here follows the definition by Chierchia (2010, pp. 120–122)"; §17.44's draft amended in place | §17.45 |
| R2-127 | 2026-10-01 | The present Section 5 is broken into two sections. Section 5 keeps §§5.0–5.2. From *Realizability, halting, and plausibility* on, the subsections belong to Section 6: §§5.3–5.7 become §§6.1–6.5, and the Conclusion becomes §6.6, the last subsection of Section 6. The two section titles are open (Q107) | §17.46 |
| R2-128 | 2026-10-01 | Section 5 is named "Conjectures regarding an additional level" and Section 6 "Limitations and conclusion" (Q107 closed). The subsections of Section 5 as drafted are too long and are to be reorganized; a structure is proposed in §17.47 and awaits the user (Q108–Q110) | §17.47 |
| R2-129 | 2026-10-01 | Q108: the gathered structure is taken (§5.0 the conjectures; §5.1 the problem; §5.2 the proposal; §5.3 the four conjectures; §5.4 what remains). Q109: the part of the old §5.2 that is not Conjecture I goes to Section 6 as its first subsection, so §§6.1–6.6 of R2-127 become §§6.2–6.7. Q110: §5.1 is "The problem of asymmetry between zero and one" and §5.2 is "The proposal: an additional level representing alternatives" | §17.48 |
| R2-130 | 2026-10-01 | The user has nothing in particular to change in §§6.2–6.7; they are brought into line with Sections 1–5 and nothing else is changed. The aligned text and the list of every change are §17.49 | §17.49 |
| R2-131 | 2026-10-01 | The user: "apply the section 4 changes and reference-list entries first." Applied at commit e281ddc: S5-30 with S5-34's clause, Section 4's pointers into Sections 5–6, and four reference-list entries. Sections 5 and 6, S5-25, S5-10, S5-37, the thesis's half of S4-e and the notebook's prose are not applied | §17.50 |
| R2-132 | 2026-10-01 | The user: "Update the setion 2 and 3.2 things." S5-25 applied at commit 18a7bd0: §2's row cites Kennedy and McNally (2005, pp. 351, 354) and §3.2 cites (2005, p. 354), both without the mark | §17.51 |
| R2-133 | 2026-10-01 | The user: "now go ahead with the Section 5 and 6 text with its headings and remaining pointers", in academic English, complete sentences, concise and without redundancy. §17.48's and §17.49's text applied after a language pass of 49 listed edits, none changing a claim; S5-36's headings, seven pointers in Sections 0–3, R3-T7's pointers and the word table applied (commit 70c030d). S5-10, S5-37, the thesis's half of S4-e and the notebook's prose are not applied | §17.52 |
| R2-134 | 2026-10-01 | The user: "Now apply the four items left"; the notebook carries different information than the paper, its conjectures are pointers to the paper, and it holds implementation specifications and mathematical details the paper leaves out. S5-10, S5-37 and the thesis's half of S4-e applied to the outline; the notebook's prose applied with S5-32 and S5-34 revised under the rule (appendix F no longer states a conjecture) | §17.53 |
| R2-135 | 2026-10-01 | The user: "can you review the indicative word allocation and update it?" The table is re-derived, one row per section: the outline's present words (30,751), each section's share, and a target that applies the share to the previous total of 11,045. The previous targets predate revision 2 and total 36 per cent of the outline's length. The total itself is left to the user (Q111) | §17.54 |
| R2-136 | 2026-10-01 | The user: "its unlikely that we can fit all these content into a 10000ish words paper. So let's aim at 20000 words for now." Q111 answered for now: the allocation is each section's share applied to 20,000 words (530, 3,400, 1,830, 3,100, 5,140, 4,310, 1,690). §0, item 3 declares the appendix acronym with the file's name | §17.55 |
| R2-137 | 2026-10-01 | The user: "now verify the citations that need to be verified." 61 marks on 56 works checked against each work's registration record and its own text. 31 works verified: 33 marks removed, 31 entries added. 25 works keep 28 marks: 22 whose text could not be read, and three findings awaiting a ruling (Franke et al., 2016, concludes the reverse of what it is cited for; Spohn's 1988 term; Bruineberg et al., 2022) | §17.56 |
| R2-138 | 2026-10-01 | The user supplied the sources of §1.4 except Stalnaker (1978). Kratzer (1981, pp. 47–48) and Spohn (1988, p. 115) verified and applied; Spohn's term is "ordinal conditional functions". The Yalcin file is "Bayesian expressivism" and carries the claim more exactly than the outline states it; Lassiter's chapter 4 does not concern the context; the Rizzi file is the 2001 handbook chapter (Q112, Q113 open) | §17.57 |
| R2-139 | 2026-10-01 | The user: "all approved. Suspend Stalnaker's [verify]. I will try to find it later." Q112: §1.4's sentence on context and measure reworded to Yalcin's text, cited with pages; Lassiter (2017) dropped. Q113: the locality footnote cites Rizzi (2001, p. 89). Stalnaker (1978) keeps its mark, suspended. 23 marks stand on 20 works | §17.58 |
| R2-140 | 2026-10-01 | The user: "drop Franke." Franke et al. (2016) removed from §§1.3 and 2.5; §2.5's clause now rests on §1.3's computation and is limited to the one set of items (the agent's wording, open to the user). 21 marks stand on 19 works | §17.59 |
| R2-141 | 2026-10-01 | The user: "drop Bruineberg then. I added Bott and Hirschbeg but I can't find Krantz DH." Bruineberg et al. (2022) dropped from §2.3. Bott and Noveck (2004) verified, both marks removed. Hirschberg (1985, p. 125) verified in the ProQuest scan. Krantz et al. (1971) cannot be found by the user; its mark stands (Q114). 17 marks on 16 works | §17.60 |
| R2-142 | 2026-10-01 | The user: "drop Krantz(1971) then. For the section 2.5 citations, I can't find Duhem." Krantz et al. (1971) dropped. Tomlinson et al. (2013), Anderson (1978, p. 263), Popper (1959/2002, p. 18) and Lakatos (1970) verified in the user's files. Duhem (1954) cannot be found; two marks stand (Q115). 12 marks on 11 works | §17.61 |
| R2-143 | 2026-10-02 | The user supplied the sources of the footnote of §5.2.4. Chomsky (2008, pp. 138, 143), Fodor (1983, p. 70), Simon (1962, p. 474) and Pearl (1988, pp. 145–146) verified. The Berwick and Weinberg file is Smith's (1986) review, so that claim is cited at second hand. Chomsky's sentence on binary Merge takes his hedge. 7 marks on 6 works | §17.62 |
| R2-144 | 2026-10-02 | The user supplied the sources of §§2.1–2.3 except Doya et al. (2007). Amari and Nagaoka (1993/2000, p. vii), Amari (2016, p. vi) and Gershman (2019) verified. The file named for Richmond is the *Encyclopedia of computational neuroscience* (2nd ed., 2022); Doya et al. is cited as reported by Wimmer (2022, p. 163), or may be dropped (Q116). 3 marks on 2 works | §17.63 |
| R2-145 | 2026-10-02 | Stalnaker's "Assertion" found by the user in its 1999 reprint and verified: "Stalnaker (1978/1999, p. 84)"; the suspension is lifted. The user's paper on Duhem (Maiocchi, 1990) supports the citation on the crucial experiment (p. 392) and tells against citing Duhem for underdetermination (pp. 385, 395). Q115 restated; 2 marks stand, both on Duhem | §17.64 |
| R2-146 | 2026-10-02 | The user: "Do as you recommended. Also, you can drop Doya." Q115: underdetermination cited to Quine (1951) alone; Duhem's rejection of the crucial experiment cited as reported by Popper (1959/2002, p. 58). Q116: Doya et al. (2007) and the entry for Wimmer (2022) dropped. No [verify] mark remains in the outline; the check of §17.56 is closed | §17.65 |
| R2-147 | 2026-10-02 | The user: "now check the notebook citations." `main.ipynb`'s 21 reference entries and the citations of its text checked against Crossref, PubMed, Bogacz's tutorial and the sources held. Nothing applied to the notebook; thirteen findings and a list of sources wanted are in §17.66 (Q117). Three qualified marks the check of §17.56 had missed in the outline's list are cleared at 733cc46 | §17.66 |
| R2-148 | 2026-10-02 | The user supplied Xiang et al. (2022), Sauerland (2004), Levinson (2000, ch. 1), MacKay (1998), Bogacz (2017) in the journal's pagination, Friston (2005), Salinas & Thier (2000), and Stalnaker's (1980) review in place of Gazdar (1979). All eight are the works named. N5 is closed (the pages stand); N11 is confirmed (Gazdar's implicature is the strong one); N8 and N13 are narrowed. Fourteen edits to the notebook and six to the outline's list are specified in §17.67 and await the user's word (Q117) | §17.67 |
| R2-149 | 2026-10-02 | The user supplied Frank & Goodman (2012), Goodman & Frank (2016), Geurts (2010, ch. 1), Davey & Priestley (2002, ch. 1) and Danskin (1967); Grice (1975) is not supplied. Two new findings: Frank & Goodman (2012) has no literal listener (N14); the result used from Danskin is his Theorem II, whose standing hypothesis is a compact set (N15). S2 is revised and S15–S17 added; the user will look at all the changes together (Q117) | §17.68 |
| R2-150 | 2026-10-02 | The user: "Grice is added. Now check it. S9 and S13 are approved. Double check your S2 addition. If it is correct, then apply it." Grice (1975) read in full: S15 keeps its Gricean clause with p. 44, and S18 is added (N16). S2 checked and correct. Asked which edits to apply, the user chose all. Q117 closed: S1–S18 applied to `main.ipynb` at 74ba898, the outline's six at 3d16f25 | §17.69 |
| R2-151 | 2026-10-02 | The user opens a new task: review §§3–6 for background literature that is introduced on the point and should be declared in the background sections. A review, not an edit: fifteen findings (BL-1 to BL-15) in three groups, with what was checked and left; nothing is applied (Q118–Q121) | §18.1 |
| R2-152 | 2026-10-02 | The user rules on §18.1. Q118: Vickers's account goes to the background with supervaluation, in a new subsection after §1.7. Q119: §1.7 is divided into subsections, and so are §1.3 (three, by its sub-headings), §1.4 and §1.5 (two: the first four entries, and the rest). Q121 approved. BL-10 to BL-15 are to be addressed; BL-14 and BL-15 are tasks to look into, since they may need no citation. §§1.1–1.2 need citations (open task). §1.1 is to be reworked for the widened explanandum, with a §1.0 if needed. Section 1's word budget may be raised. Q120 is asked to be explained. Fifty-three edits are specified in §18.2; nothing is applied (Q120, Q122–Q124) | §18.2 |
| R2-153 | 2026-10-02 | The user: "Q120: restore. Q122: approved. Q123: approved. Q124: approved." The division of §1.4 and the placing of atomicity in §1.8 stand as specified. BL-13 (the citations of §§6.3–6.4 restored, seven of them marked [verify] until their sources are supplied), BL-16 (citations for §§1.1–1.2) and BL-17 (a new §1.0, §1.1 retitled and reworked) are specified as nineteen further edits in §18.3. Seventy-two edits now stand specified; nothing is applied | §18.3 |
| R2-154 | 2026-10-02 | The user: "Before you apply, list Franke(2016) which we dropped earlier for the elicitation point as an open task. We want to look more closely at what he claimed and see if we want to incorporate the claim into section 2." Task BL-20 opened. "Before you apply" is taken as the word to apply: the seventy-two edits of §§18.2–18.3 are applied to `integrated_outline.md` at fb3c3a2, with the table of word allocation re-derived (Section 1's target rises from 3,400 to 4,280 words) | §18.4 |
| R2-155 | 2026-10-02 | The user asks for the agent's view on whether BL-14 and BL-15 need citations. The agent's view: neither needs a citation for the argument it makes. One clause of §3.2 is not an argument but an appeal to practice, unsupported and at odds with the one held source, and should be reworded; §6.5 uses an undefined term and should say what it means. Four edits proposed in §18.5, two of them optional; nothing is applied (Q125) | §18.5 |

---

## 11. Application log

| Date | Blocks applied to `integrated_outline.md` | Commit | Notes |
|---|---|---|---|
| 2026-09-27 | R2-6 (reference list moved) | 5bb5c22 | Outside the approval cycle, at the user's instruction |
| 2026-09-27 | **Section 0** (IN1–IN5) and **Section 1** (S1-1 to S1-9), with P1's pointer rows, L2's et al. fixes, L4's qualified terms and L5's "this paper" on every line of Sections 0–1 | see git log | Checks below |

**Checks run on the Sections 0–1 application.** Every line of the old Sections 0–1 that is not carried
verbatim was listed and each accounted for (edited under a named task, moved to §8, or deleted
under S1-6); the moved and deleted lines are kept verbatim in §8.1. Katzir (2007) was checked
against `agent/literature/katzir07.pdf` before §1.6 was written: the operations and substitution source
((18)–(20), pp. 678–679; final version (41), p. 685), the conversational principle ((21), p. 679),
and Matsumoto's (1995) scalarity condition as he quotes it (p. 676). Two British spellings outside
L1's list were fixed on the way (*artefacts*, *judgements*, §1.7); L1's full sweep is still to run.

**Agent choices made at application (confirmed by the user, 2026-09-27):**

1. **Order within Section 0.** The Opening's bullets come first and the thesis block follows, as
   the user instructed (IN1). The Opening's line 41 is dropped (IN2) and its definition of a single
   feedforward pass is now the first sentence of question 2.
2. **The thesis** is set as a paragraph headed **Thesis.**, between the three questions and the
   standing qualification.
3. **Section 1.8's synthesis** keeps its first two items and gains two, drafted from the approved
   content (S1-6 said the agent would draft it once the blocks were approved): the context-blindness
   and kernel result (S1-1 to S1-3, S1-8), and the four open questions on alternatives and on scales
   (S1-4, S1-5). It previews none of the proposal's answers (R2-21).
4. **Footnotes** use Markdown footnote syntax (`[^local]`, `[^contextblind]`), with their text at
   the end of Section 1.4.
5. **Section 1.4's order**: the definition of "grammatical" (S1-1) follows the opening bullet and
   precedes the formal definition of \(\mathsf{Exh}\); the question, the position (S1-2) and the
   context-set comparison (S1-8) follow the property bullet (baseline line 102) and precede the
   empirical record.
| 2026-09-27 | **Section 2** (S2-0 to S2-6, S2-4a), then **L1** and **L5** across the whole outline body | see git log | Checks below |

**Checks run on the Section 2 application.** Old Section 2 (baseline lines 139–209) is archived verbatim
in §8.1; every line of it has the destination the S2-0 map gives it. Bogacz's equation and section
numbers cited in Section 2.2 were checked against `agent/Bogacz_2017_Free_Energy_Tutorial.md`
(Eqs. 1–3, 6–14, 15–21, 22–29, 30–35, 57–66; §1's two constraints and its note on Rao and Ballard and
on Friston, 2005; §2's remark on negative light intensities; §3's "complicated shape").

**What Section 2.2 carries of S2-2's breakage points.** Only what reads off Bogacz's text: point 1
in full (Eqs. 7–11), and the anchored halves of points 2–4 (Eq. 7's normalizers; the variance rules'
derivation; the delta keeping a mode). The three claims the spec marked "source it or cut it" (the
non-locality of a mean-dependent normalizer, the Hebbian form failing for other families, the mode
and mean of a skewed posterior) are **cut**, pending a source (R2-1).

**L1 and L5 across the outline body (Sections 0–6; the reference list untouched).** L1: *artefacts*
(×2), *behaviour*, *behavioural*, *favours*, *judgement(s)* (×5), *neighbour*, *neighbouring*, and,
beyond L1's list (agent choice, confirmed), *towards* (×2) for *toward*. L5: the five remaining
"dissertation" sentences in Sections 3–5 now say "this paper"; the file's title is unchanged (L5).

**Agent choices made at application (confirmed by the user, 2026-09-27):**

1. **Section 2.2 is written as ten numbered steps** following Bogacz's order, with the
   decompositions, sign convention, distinctions, delta note and read-out note after them, and the
   Gaussian assumption last.
2. **The terms footnote** (`[^terms]`) is attached to the last sentence of Section 2.5, the end of
   Section 2.
3. **Every new citation** outside the three sources in `agent/` carries a visible **[verify]** (§1.6 as
   amended); none has entered the reference list.

**2026-09-27:** the user moved the source PDFs to `agent/literature/`, which git ignores: every file there stays untracked. All agent choices in this log are confirmed.

---

## 12. Review round ER: an external review of Sections 1–2 (2026-09-28)

On 2026-09-28 the user pasted another agent's review of the applied Sections 1–2 (twelve points,
two extras). The agent checked each point against the sources before advising: Bogacz's Eq. 8 and
Eq. 34 with the text after it (`agent/Bogacz_2017_Free_Energy_Tutorial.md`, lines 116–122, 331–347);
Chierchia et al. (2012), (53), pp. 2314–2315; Katzir (2007), (18)–(20), pp. 678, and (41) with
the sentence before it, p. 685; `main.ipynb` text cell 4, Parts B and C. Blocks are prefixed **ER**
and numbered by the review's points. Line numbers cite the outline at c7efc81.

**Status at a glance.**

| Block | Point | Status |
|---|---|---|
| ER1 | 1, staged architecture | **Approved** (R2-30); applied |
| ER2 | 2, the delta and the bound | **Approved** (R2-37); applied |
| ER3 | 3, the literal-listener limit | **Approved** (R2-37); applied |
| ER4 | 4, context set and prior | **Task T-ER4** (R2-32), resolved (R2-38, R2-39); applied |
| ER5 | 5, grading without a measure | **Approved** (R2-31); applied |
| ER6 | 6, Gaussianity and the score | **Approved** (R2-37); applied |
| ER7 | 7, identifiability and falsifiability | **Approved** (R2-33); applied, except the attribution to empiricism: **task T-ER7**, decided (A) (R2-40); applied |
| ER8 | 8, elicitation | **Approved** (R2-34); applied |
| ER9 | 9, innocent exclusion | **Approved** (R2-37); applied |
| ER10 | 10, Degen et al. and Cremers et al. | **Approved** (R2-37); checked against Cremers et al.; applied |
| ER11 | 11, alternatives and scales | **Approved** (R2-37); checked against Katzir and Kennedy and McNally; applied |
| ER12 | 12, biological plausibility | **Approved** (R2-35); applied |
| ER13 | extra, line 59 | **Approved as recommended** (R2-36); applied |
| ER14 | extra, line 126 | **Approved as recommended** (R2-36); applied |

*Reading of "Point 12: approved" (agent, to confirm):* the approval is read as covering the whole
of point 12 (step 1's necessary condition, the two §2.4 headings, three-factor rules), not only the
connectome sentence the agent listed among the points needing a ruling.

### ER1. Section 1.5: the classification does not fix the architecture (approved, R2-30)

*Finding.* Line 150 infers a staged architecture from the two-way classification. A distinction
between kinds of content, or a functional dependency such as RSA's \(L_0\to S_1\to L_1\), does not
fix whether the dependency is computed in successive stages.

*Change.* Lines 150–151 become:

> - This paper does not decide which classification is correct. It isolates what the classification
>   leaves open. Assigning a pattern to semantics or to pragmatics classifies kinds of content and
>   states that a pragmatic value depends on a semantic one, as RSA's \(L_1\) depends on \(L_0\)
>   through \(S_1\). The classification does not by itself determine the processing architecture: in
>   particular, it does not determine whether that dependency is computed in successive stages.
> - Our present architecture is one recurrent implementation of downstream interpretation, which it
>   does not stage (see Section 3.4; main.ipynb text cell 3 §8). Its recurrence cannot by itself
>   adjudicate the classification. Moreover, because the lexical entry is clamped before recurrent
>   inference begins, the full semantic–pragmatic question cannot be resolved until the lexical level
>   is itself inferred.

Section 0's question 2 already confines its claim to our present architecture and is unchanged.

### ER2. Section 2.2: the delta approximation and the bound (specified)

*Finding.* For a continuous posterior, \(D_{KL}(\delta_\phi\|p(v\mid u))=\infty\). Bogacz drops
\(-\int q\ln q\) as a constant independent of \(\phi\) (his Eq. 34 and the text after it); for a delta
that term is not finite, so the finite \(F=\ln p(u,\phi)\) is not itself the lower bound his next
paragraph states. With a nonlinear \(g\), gradient ascent reaches a stationary point, not necessarily
the global maximum.

*Change.* Step 4 (line 210): "The estimate \(\phi\) is found by gradient ascent on
\(F=\ln p(\phi)+\ln p(u\mid\phi)\), which moves it towards a maximum of \(F\); with a nonlinear \(g\),
the ascent can stop at a local maximum." Step 8 (line 214):

> 8. **Free energy** (§3, Eqs. 30–35). The posterior is approximated by a distribution \(q(v)\) chosen
>    to minimize the Kullback–Leibler divergence from the true posterior. Since the divergence is
>    non-negative, the negative free energy of a suitable \(q\) is a lower bound on \(\ln p(u)\), so
>    maximizing it both fits \(q\) and learns the parameters: one objective serves inference and
>    learning. Bogacz then takes \(q\) to be a delta at \(\phi\) and drops the term \(-\int q\ln q\),
>    which does not depend on \(\phi\) (his Eq. 34). For a delta the dropped term is not finite, so
>    what remains, the \(F\) of step 4, is not itself the bound: the reduction yields the objective of
>    maximum a posteriori inference, whose gradient in \(\phi\) is the limit of the bound's gradient in
>    the centre of a Gaussian \(q\) whose width tends to zero.

### ER3. Section 1.3: what the limits recover (specified)

*Finding.* Text cell 4 Part B shows the hard lexical constraint recovered as \(\Lambda\to\infty\). Part C
defines \(q_{\mathrm{lit}}\) as the field \(\ell_0-\varphi_L\), with read-out \(p_0e^{-\Lambda\chi_y}\),
which Eq. (15) returns as \(\sigma_S\to\infty\) at \(\theta_u=0\). At \(\theta_u=0\) and the unit
variances, the field is the tempered \(\tfrac12(\ell_0-\varphi_L)\), whatever \(\Lambda\) is.

*Change.* The first sentence of line 89 becomes: "With the utility level disconnected and the
situation level keeping no prior of its own (\(\theta_u=0\), \(\sigma_S\to\infty\)), the settled field
of our present architecture is a literal listener whose read-out is the prior softened by the lexical
entry, \(p_0e^{-\Lambda\chi_y}\), normalized; as \(\Lambda\to\infty\) it recovers the hard exclusion of
RSA's literal listener (see Section 3.2; main.ipynb text cell 4, Parts B and C)." The rest of the
bullet is unchanged.

### ER4. Section 1.4: the context set and the prior (task T-ER4, held for this round)

The user holds the whole of point 4 for a closer look in this round (R2-32). **Nothing in lines
114–120, the row at line 140–141, items 1–2 at line 146–147, or the synthesis at line 185 changes
until T-ER4 is closed.** The task collects:

1. **"Kernel" or "zero set"** (R2-18, R2-19). "Kernel" is defined where it is used, so Entry 5a is
   met; in standard usage the word names the preimage of the identity under a homomorphism, and
   "zero set" names the preimage of zero under an arbitrary real-valued function. An indicator
   function and a mass function are not homomorphisms of any structure the section defines.
2. **Finite \(W\).** The update identity \(\operatorname{supp}P(\cdot\mid[\![p]\!])=\operatorname{supp}P\cap[\![p]\!]\)
   and the claim that \(P([\![p]\!])=0\) exactly when \(C\cap[\![p]\!]=\emptyset\) hold on a finite
   \(W\) with \(C=\operatorname{supp}P\); for topological support on a continuous space neither is
   general. Line 117 does not state the restriction (line 116 states it only for the support).
3. **Presupposition failure.** A presupposition fails when \(C\not\subseteq[\![p]\!]\), with worlds
   still in \(C\); an empty context is where contradiction lives, not presupposition failure (line 117).
4. **The alignment \(C=\operatorname{supp}P\)** is a modelling assumption: a common-ground context set
   is not automatically the support of a listener's private prior. Line 120 and item 1 at line 146
   state the condition; the synthesis at line 185 drops it.
5. **\(0<\alpha_{\mathrm{rsa}}<\infty\) and well-defined normalizers** in the derivation at line 144
   (\(P([\![u]\!])>0\), so that \(L_0\) exists). *(Also carried by ER5's change to line 144, which is
   approved; the two are applied together.)*

**Resolution of items 1–3, agreed by the user 2026-09-28 (R2-38): "kernel" is the kernel of a
homomorphism, on propositions.** The indicator and the mass function are maps on the bare set \(W\),
which has no operations, so neither is a homomorphism, and what line 120 calls a kernel is only a
zero set. Taken on the propositions of \(W\) (its subsets), both maps become homomorphisms, and the
kernel is then the standard one. The Boolean version goes in the text; the linear version goes in a
footnote under it (the user's instruction). *Specified; not applied.* Proposed text for line 120:

> - The context set and the Bayesian prior share the same kernel. The kernel of a homomorphism is
>   the part of its domain that it sends to zero, and both objects act as homomorphisms on
>   propositions, the subsets of \(W\). The context set acts by restriction, \(h_C(A)=A\cap C\), a
>   homomorphism of Boolean algebras from the propositions of \(W\) onto those of \(C\), and \(h_C\) is
>   Stalnakerian update itself. Its kernel is the propositions it sends to \(\varnothing\), those
>   incompatible with \(C\): the subsets of \(W\setminus C\), an ideal generated by \(W\setminus C\). A
>   probability measure is not itself a Boolean homomorphism, but the propositions it sends to zero,
>   those with \(P(A)=0\), form an ideal, which is the kernel of the quotient homomorphism onto the
>   measure algebra of \(P\) (Givant & Halmos, 2009 [verify]). On a finite \(W\) that homomorphism is
>   restriction to the support, \(h_{\operatorname{supp}P}\), so its kernel is generated by the worlds
>   \(P\) assigns probability zero. When the context set is the support of the prior,
>   \(C=\operatorname{supp}P\), the two kernels are one ideal.[^linear] The context set and the prior
>   then exclude the same propositions and differ only on the worlds they admit, which the prior
>   grades and the context set does not. On a continuous space the null ideal need not be generated
>   by a single set of worlds: under a uniform density on \([0,1]\) every world is null but \([0,1]\) is
>   not. The comparison is therefore stated for a finite \(W\).

> [^linear]: The same holds in linear algebra. On the real-valued functions on a finite \(W\), read the
> context set as multiplication by its indicator, \(f\mapsto\mathbf 1_C f\), and the prior as
> multiplication by its mass function, \(f\mapsto Pf\). Both maps are linear. The kernel of the first
> is the functions that vanish on \(C\); the kernel of the second is the functions that vanish wherever
> \(P>0\). When \(C=\operatorname{supp}P\), both kernels are the subspace of functions supported on
> \(W\setminus C\).

Consequential edits, same status:

- **Line 117 (items 2 and 3).** Open with "On a finite \(W\), update commutes with the map." Replace
  "which is where presupposition failure and contradiction live" with "that is, where \([\![p]\!]\) lies
  in the shared kernel, and updating the context set with \(p\) empties it, which is where contradiction
  lives. Presupposition failure is different: \(p\) is presupposed when \(C\subseteq[\![p]\!]\), and the
  presupposition fails when that inclusion fails while worlds remain in \(C\)."
- **Rows at lines 141 and 147, and line 144.** Their "kernel" now names the kernel ideal: a
  posterior's is its null ideal, and the grammatical account's is the kernel of restriction to the
  updated context. What the rows say stays true: RSA leaves the ideal unchanged, and O(*some*) enlarges
  it by adding the all-worlds to its generator. No wording change is proposed unless the user wants the
  generator named.
- Givant and Halmos (2009) is a new citation under §1.6. It is proposed for two standard facts: the
  kernel of a Boolean homomorphism is an ideal, and a measure algebra is the quotient by the null ideal.

Item 5 was applied with ER5. **Item 4, approved by the user 2026-09-28 (R2-39):** the condition
\(C=\operatorname{supp}P\) is carried into the synthesis. *Specified; not applied.* The third bullet
of Section 1.8 (line 185) becomes:

> - Grammatical accounts are blind to context at the operator, but world knowledge enters them where
>   readings are chosen and judged. When a context set is the support of a Bayesian prior, which is a
>   modelling assumption rather than a given, the two share a kernel and differ in grading, so RSA's
>   implicature regrades within an unchanged kernel while exhaustification changes the kernel.

6. **Consequence for our own \(\{\chi,\ker\chi\}\)** (the user asked for the inspection, 2026-09-28;
   main.ipynb, outside this revision's scope, so recorded and not edited):
   - **The definition in Appendix D §1 fails at the state \(0\).** It reads a set as a mask on
     states, "the map \([0,1]\to[0,1]\) acting as the identity on that set and sending everything else
     to \(0\)", and takes the kernel to be what the mask destroys. Wherever the set contains the state
     \(0\), the identity sends \(0\) to \(0\), so \(0\) falls into the kernel as well. Read literally,
     \(\ker T_{\textit{no}}=[0,1]\), \(\ker E_{\textit{some}}=[0,1]\) and \(\ker E_{\textit{all}}=\{0,1\}\).
     These should be \((0,1]\), \((0,1]\) and \(\{1\}\), which is what Eq. (D2) and the §2 table state.
     The other three sets are unaffected. The values the appendix reports are the complements, which is
     what the homomorphism definition gives, so **no number, table, code path or result changes**. Only
     the defining sentence is wrong. It is the same fault as line 120's: a map on bare states, where the
     state \(0\) and the zero of the codomain coincide.
   - **Fix: the same two readings as T-ER4.** On \([0,1]\), the Boolean reading
     \(h_T(A)=A\cap T\) on subsets of \([0,1]\) has kernel generated by \([0,1]\setminus T\) whether or
     not \(0\in T\). It needs no finiteness, since no measure is involved. On the grid, the linear reading
     is exact: \(\operatorname{diag}(\chi_y)\) on \(\mathbb R^K\) has kernel the fields vanishing where
     \(\chi_y=1\). Its orthogonal projector, under \(W\)'s inner product as well since \(W\) is diagonal,
     is \(\operatorname{diag}(\mathbf 1-\chi_y)\).
   - **The type needs one sentence.** A kernel is an ideal or a subspace, but the notebook uses
     \(\ker\chi\) as an entry and a field: \(\{\chi,\ker\chi\}\) in Appendices B, D and F, and
     outline lines 423, 443 and 553; \(\chi+\ker\chi=\mathbf 1\) in Appendix F. A convention makes this
     exact: \(\ker\chi\) names the entry whose indicator generates the kernel, \(\mathbf 1-\chi\). Under
     it, "\(\ker\) is an involution" (Appendix D §1) holds, since \(\mathbf 1-(\mathbf 1-\chi)=\chi\), and
     \(\chi+\ker\chi=\mathbf 1\) holds by definition.
   - **The grid agrees.** (A1) makes \(\chi_{\textit{no}}\) and \(\chi_{\textit{some}}\) exact complements,
     \(\zeta>-\theta_L\) against \(\zeta\le-\theta_L\), and Code Cell C builds
     \(\ker\chi_{\textit{all}}\) as `zeta >= theta_L`, the complement of \(\zeta<\theta_L\). So the code
     already computes the homomorphism kernel.
   - **One construction for both.** Under the resolution, §1.4's kernel of a context set and Appendix
     D's kernel of an entry are one construction, the kernel of restriction, generated by what is
     excluded. Eq. (5) then fixes each entry by the generator of its truth set's kernel,
     \(E_y=[0,1]\setminus T_y\). Per R2-21 the background does not say so. Section 3 may point back to
     §1.4 for the definition (Entry 9); that belongs to Section 3's round.
   - **The related problem, recorded here at the user's instruction (R2-39).** Text cell 3's Eq. (6) preamble defines
     \(\chi_{y,k}=\mathbb 1[\varsigma(\zeta_k)\in E_y]\). Read literally, this makes \(\chi_{\textit{some}}\)
     the zero vector, since no node has \(\varsigma(\zeta_k)=0\). The same sentence points to Appendix A,
     whose (A1) is what the code implements. The cause is Appendix A's own: logit has no coordinate at
     \(s=0\) or \(s=1\), so \(E_{\textit{some}}=\{0\}\) has no node. The closed ends of Eq. (5) reach the
     grid only through \(\theta_L\) (R2-23). **Fix:** define \(\chi_y\) as the indicator of the region that
     (A1) assigns to \(E_y\), for example "\(E_y\)'s indicator on the grid is \(\chi_{y,k}=\mathbb 1[\zeta_k\in
     R_y]\), where \(R_y\) is the region Eq. (A1) assigns to \(E_y\) through the threshold \(\theta_L\)". This
     is what `exclusion_indicator` computes, so no code, number or result changes. Under the same
     convention, \(\ker\chi_y=\mathbf 1-\chi_y\) is the indicator of the complementary region. For
     *some* and *no*, (A1) already makes the two regions exact complements. main.ipynb is not edited
     under this revision.

### ER5. Sections 1.4–1.5: grading without a measure (approved, R2-31)

*Finding.* A context set grades nothing, but a probability measure is not the only grading: an
ordering of worlds, a ranking function or a preference relation grades without additive
probabilities. Ranking readings by plausibility needs, in addition, a rule from a grading of worlds
to a ranking of readings.

*Change.*

- Line 118 becomes: "What the measure supplies beyond the set is grading. A context set ranks no
  world above another in it, so it cannot by itself supply the plausibility that Chierchia et al.
  (2012, p. 2327) appeal to where logical strength does not decide (see above in this section). A
  probability measure is one way to supply a grading; an ordering of worlds that assigns no
  probabilities is another, as with Kratzer's (1981) [verify] ordering source or Spohn's (1988)
  [verify] ranking functions. Ranking readings by plausibility needs, in addition, a rule that lifts a
  grading of worlds to a ranking of readings. The discussion therefore bears on the position taken
  above: plausibility needs more than a context set, though not necessarily a measure."
- Line 140, grammatical cell: "O consults none. Coherence consults the context set, a set;
  plausibility, where logical strength does not decide, needs a grading, which the context set alone
  does not supply (Section 1.4)".
- Line 148, item 3: "At the one point where the grammatical account needs grading, plausibility, it
  needs something the context set alone does not supply. RSA's measure is one grading that would
  serve, and the chapter does not say which kind it appeals to. The tension is therefore not
  symmetric at that point: the grammatical account appeals to a grading, and RSA already represents
  one."
- Line 144, the derivation: state \(0<\alpha_{\mathrm{rsa}}<\infty\), finite costs and
  \(P([\![u]\!])>0\) at the start, and end the limit clause "approaching exclusion only in the limit
  \(\alpha_{\mathrm{rsa}}\to\infty\), and there only where *all* is the speaker's optimal utterance at the
  all-state, given the costs."

Kratzer (1981) and Spohn (1988) are new citations under §1.6.

### ER6. Section 2.2: what Gaussianity supplies (specified)

*Finding.* For a Gaussian likelihood with nonlinear \(g\), the log-likelihood is quadratic in the
residual, not in \(\phi\), and Bogacz's Eq. 8 carries \(g'(\phi)\). A non-Gaussian family can still
give a difference: in an exponential family the score in the natural parameter is \(T(u)-\mathbb E[T]\)
(Poisson with log-rate \(\phi\): \(u-e^\phi\)). Line 231's "no subtraction node computes it" has no
source in Bogacz and is false in general, the same class as the three claims cut at application (§11).

*Change.* Line 231 becomes: "A Gaussian log-density is quadratic in the difference between an
activity and its prediction, so the gradient (Eq. 8) is a sum of such differences, each divided by a
variance, the likelihood's term multiplied by \(g'(\phi)\). Each difference is what an error node
computes by subtraction (Eqs. 10–11), and it is why each update reads only its own afferents
(Eqs. 7–11). Under another family the score, and with it the rules that learn the variances,
generally changes, so Bogacz's displayed equations would have to be re-derived." Line 201 ("quadratic
in \(x\)") is correct and unchanged.

### ER7. Section 2.5: identifiability relative to observations (approved, R2-33; task T-ER7)

*Finding.* Non-uniqueness of the mechanism, a fit that does not discriminate, and indistinguishability
under the available measurements do not amount to untestability: observations can reject a
construction, and can favour one over a rival that predicts them less well, without identifying a
unique one. The user's sentence on the bound (R2-28) does not claim untestability and is kept.

*Change.* Line 261 becomes:

> - State the position. This paper does not accept the empiricist assumption that a unique
>   interpretation follows from an observation: an elicited outcome is compatible with several
>   constructions, and a good fit does not by itself select among them. The distinction that matters
>   is between a construction the available data do not discriminate from its rivals and a
>   construction that is not empirically testable: observations can reject a construction, and can
>   favour it over a rival that predicts them less well, without identifying a unique one.
>   Identifiability is therefore judged relative to specified observations and to the auxiliary
>   assumptions that link them to a construction. The suspended question above is enough on its own
>   to support the rejection for elicited priors: while it is open, an elicited prior does not fix
>   which prior an inference used. Rejecting the assumption is not rejecting observation. It
>   acknowledges that inquiry is bounded by observability, and that any standard of falsifiability
>   beyond this bound is made null by the bound (cf. Section 0, where Marr's levels are adopted as a
>   conjecture that works around the same bound). Stipulations are therefore treated as auxiliary
>   hypotheses. A construction is judged representationally appropriate only relative to its declared
>   stipulations, each result is reported with the stipulations it depends on, and a stipulation is
>   varied wherever it can be. Elicitation is taken as evidence about the state inference has reached
>   when the response is made, not about how it got there.[^terms]

(The last sentence follows ER8.) **"Empiricist" stays in lines 259 and 261 until T-ER7 is closed.**

**Task T-ER7. Is the assumption empiricism's?** The phrase "the empiricist assumption that a unique
interpretation follows from an observation" carries no source, and the review holds that empiricism
generally does not require unique interpretation. To settle: whether any empiricist position (for
example logical empiricism's verification or confirmation theory, or van Fraassen's constructive
empiricism, which asks only empirical adequacy) holds the assumption as stated; if one does, cite it
there; if none does, name the assumption without the attribution. Sources to be checked, not yet
read in this session.

**Inspection, 2026-09-28 (agent).** The sources below come from the agent's knowledge, with the
standard positions cross-checked against the Stanford Encyclopedia entry "Underdetermination of
Scientific Theory". None has been read in this session, so each carries [verify].

1. **Empiricism generally does not hold the assumption; the main empiricist positions deny it.**
   - *Constructive empiricism* (van Fraassen, 1980) accepts that empirically equivalent theories exist.
     It uses that fact against scientific realism: acceptance of a theory requires belief only in its
     empirical adequacy, so evidence is not expected to single out one theory. Underdetermination is,
     if anything, an empiricist's argument, and the realist is the one who looks for a unique
     theory, by inference to the best explanation.
   - *Logical empiricism* accepted empirically equivalent descriptions as a matter of convention, as in
     Reichenbach's (1958) equivalent geometries, after Poincaré. This is from the agent's knowledge
     only; the Stanford entry does not cover it.
   - The review's objection therefore holds as stated: the label attributes to empiricism a view its
     central positions reject.
2. **Where the assumption does have a source, the source is not "empiricism" as such.**
   - *The crucial experiment.* The claim that an observation singles out one hypothesis among rivals
     is Bacon's "instance of the fingerpost" (*instantia crucis*; Bacon, 1620, Book II, aphorism 36).
     Duhem (1954) rejects it by name: a "crucial experiment" is impossible in physics, because an
     experiment condemns only a whole group of hypotheses, never an isolated one (Part II, ch. 6). The
     outline already cites Duhem for underdetermination. This is the closest match to the assumption
     as the outline states it: a unique interpretation follows from an observation.
   - *Quine's second dogma.* Quine (1951) does attribute a related assumption to empiricism, by name:
     reductionism, the dogma that each statement, taken in isolation, can be confirmed or disconfirmed
     by experience. His target is logical empiricism (Carnap's *Aufbau*). The assumption differs from
     the outline's: it concerns isolation from auxiliary assumptions, not uniqueness. It does match the
     paper's position that identifiability is relative to auxiliary assumptions (ER7) and that
     stipulations are auxiliary hypotheses (Lakatos, 1970).
   - *Operationalism* (Bridgman, 1927) holds that a concept is synonymous with its set of measuring
     operations, so a measurement fixes what the concept is. It is sometimes grouped with empiricism,
     but it concerns meaning, not the choice among constructions.
3. **"Empiricist" is ambiguous in cognitive science.** There it usually names the position that
   knowledge is learned from experience, against nativism. A reader of this paper, which concerns
   learned priors and exposure statistics (\\(\\theta_u\\)), may read "the empiricist assumption" in that
   sense.

**Options for the user.**

- **(A) Keep the content and give it its actual source.** "…the assumption that an observation can
  single out one construction among its rivals, the assumption behind the idea of a crucial experiment
  (Bacon, 1620 [verify]), which Duhem (1954 [verify]) rejects…"; "empiricist" dropped.
- **(B) Keep the word "empiricist" and change the content to the dogma Quine names.** "…the assumption
  that an observation bears on a construction in isolation from the auxiliary assumptions that link
  them, what Quine (1951) calls the dogma of reductionism…". This moves the claim from uniqueness to
  isolation.
- **(C) Drop the label and add no source.** "…the assumption that a unique interpretation follows
  from an observation…".
- **Agent's recommendation: (A)**, with Quine (1951) kept where line 259 already cites him. (A)
  preserves the user's content (R2-28), gives it a source that holds it and one that rejects it, and
  avoids both the misattribution and the cognitive-science reading of "empiricist". Under (A), R2-28's
  "rejection of the empiricist assumption" is renamed in the outline only; the ruling's content is
  unchanged.

**Decision, the user 2026-09-28 (R2-40): option (A).** *Specified; not applied.*

- Line 259, last sentence: "On these grounds the empiricist assumption that a unique interpretation
  follows from an observation fails whenever several constructions predict the same observation."
  becomes "The assumption that an observation can single out one construction among its rivals is the
  assumption behind the idea of a crucial experiment (Bacon, 1620 [verify]), which Duhem (1954)
  [verify] rejects. On these grounds it fails whenever several constructions predict the same
  observation."
- Line 261: "This paper does not accept the empiricist assumption that a unique interpretation follows
  from an observation:" becomes "This paper does not accept the assumption of a crucial experiment,
  that an observation can single out one construction among its rivals:". The rest of the bullet is as
  ER7 applied it.
- "Empiricist" then appears nowhere in the outline. Bacon (1620) is a new citation under §1.6. Under
  APA 7th, a classic work in translation is cited with both dates (e.g. Bacon, 1620/2000), so the
  check of Bacon and of Duhem (whose 1954 edition translates the 1914 second edition) settles the form
  of both.
- New citations under §1.6 by option: Bacon (1620) under (A); van Fraassen (1980), if the paper
  states point 1; Reichenbach (1958) and Bridgman (1927) only if used.

### ER8. Section 2.5: elicitation (approved, R2-34)

*Finding.* Offline responses do not directly reveal a trajectory, but constrain process models
through predicted outcome differences, and they need not reveal an equilibrium, since a response can
precede settling. Three things are grouped at line 258: a prior given explicitly, a prior belief
reported, and the prior used in interpretation. The evidence bears on the first two; Fleming and Daw
(2017) model confidence as a second-order readout, not every report.

*Change.*

- Line 257, the last two sentences become: "An elicited response reports the state of inference at
  the time of response, filtered through a decision and response process, and not its trajectory. It
  bears on where inference stands when the response is made, which is where it settles only if it has
  settled by then; it bears on the order in which representations are computed, which is what
  question 2 asks, only through the differences in outcome that competing orders predict."
- Line 258 becomes: "**Does an elicited prior match the prior used in inference?** Three things are
  kept apart here: a prior given to an observer explicitly, a prior belief the observer reports, and
  the prior the observer uses in interpretation. Explicitly given priors are weighted less, and enter
  different computations, than priors learned implicitly (Bévalot & Meyniel, 2024 [verify]; Thakur et
  al., 2021 [verify]), and the same probabilities are weighted differently when described than when
  experienced (Hertwig et al., 2004 [verify]; Wu et al., 2009 [verify]). Reported confidence has been
  modelled as a second-order readout of the first-order state it concerns (Fleming & Daw, 2017
  [verify]), and an elicited prior varies with the method that elicits it (Franke et al., 2016
  [verify]). This evidence motivates testing the link between a reported prior and the prior used in
  interpretation, but does not establish that they differ. Whether a prior reported offline for a set
  of items departs from the prior operative in online interpretation of the same items has not, to
  our knowledge, been tested, and this paper suspends its stance on it."

R2-27's limit of three sentences of evidence holds: the evidence is the second and third sentences.

### ER9. Section 1.4: innocent exclusion (specified)

*Finding.* Chierchia et al. present (15) as a first definition. With symmetric alternatives, as the
disjuncts of *p or q*, negating every non-entailed alternative is contradictory, and they redefine O by
innocent exclusion ((53), pp. 2314–2315); where the first definition gives a consistent result, the
two coincide and they keep it (p. 2315).

*Change.* In line 102, after "(their (15), p. 2304).": "The chapter gives this definition first.
Where alternatives are symmetric, as the disjuncts of *p or q* are, negating every non-entailed
alternative yields a contradiction, and the chapter redefines O to negate only the innocently
excludable alternatives: those in every maximal set of alternatives that can be denied consistently
with \(S\) (their (53), pp. 2314–2315). Where the first definition gives a consistent result, the two
coincide (p. 2315)." In the table (line 138): "Embedded implicature is available wherever O can be
inserted; which insertion site is chosen is decided as Section 1.4 describes".

### ER10. Section 1.3: the evidence tied to its tasks (specified)

*Change.*

- Line 80, first sentence becomes: "In Degen et al.'s (2015) task, the tested baseline overpredicted the
  influence of the elicited priors. Wonky-world RSA, below, is the authors' own response to that
  mismatch: it lets the listener set the elicited prior aside. The mismatch therefore bears on the
  baseline taken together with the assumption that the elicited prior is the prior used in
  interpretation (cf. Section 2.5)." The sentence on our present architecture is unchanged.
- Line 94: name the effect and its contrast after Cremers et al. (2023): a pragmatic listener more
  confident in the excluded state than the literal listener is *anti-exhaustive*, distinct from a
  posterior that is merely less exhaustive than expected. **To be checked against the paper before
  application**, including what their experiments tested (the review says exhaustivity more broadly
  than *some*/*all*).

### ER11. Sections 1.6–1.7: alternatives and scales (specified)

- **(a) Finiteness, line 156.** Replace "an alternative is at most as complex … (pp. 678–679, 685).
  The set is therefore finite for a finite lexicon." with: "an alternative is obtained from the
  prejacent by a finite series of deletions, contractions, and replacements of constituents with
  constituents of the same category from the substitution source ((19)–(20), p. 678). With the
  lexicon as the source (his first version, (18)), no alternative is more complex than the prejacent,
  and the set is finite for a finite lexicon. The final version adds the prejacent's own subtrees to
  the source ((41), p. 685), which admits an alternative 'even though it is strictly more complex'
  than the prejacent (p. 685); the definition then no longer bounds an alternative by the prejacent's
  size."
- **(b) Scalar diversity, line 157.** Replace "which is hard to reconcile with a uniform scale-wide
  set" with: "The difference need not come from which alternatives a set contains: differences in
  accessibility, relevance, cost or lexical semantics could produce it under one membership rule."
- **(c) The categories, line 163.** After "by the category each proposal assigns": "The categories
  answer different questions (how alternatives are generated, how expressions are ordered, how
  degrees are structured, which operations a measurement supports), so they are largely compatible
  rather than competing answers to one question:"
- **(d) Endpoints and arithmetic, lines 171–172.** Kennedy and McNally row: "A scale is a triple of
  degrees, ordering, and dimension. Scales differ in whether they have a minimum and a maximum:
  totally open, lower closed, upper closed, and totally closed, like the intervals (0, 1), [0, 1),
  (0, 1] and [0, 1]. A scale is identified by the triple; lexical association with a dimension fixes
  membership." Measurement row, last sentence: "Interval and ratio measurement are represented in the
  reals, but do not require the degrees themselves to form an ordered field." Kennedy and McNally
  (2005) is to be checked against the paper for the four types before application (it carries
  [verify]). None of this mentions the architecture's entries (R2-21, R2-22).

### ER12. Sections 2.2–2.4: biological plausibility (approved, R2-35)

*Change.*

- Line 207, step 1: "**Two constraints.** Bogacz states two constraints that a model would need to
  satisfy to be considered biologically plausible: local computation, …; and local plasticity, …
  (Bogacz, 2017, §1)." (His wording is a necessary condition; the definitions are unchanged.)
- Line 241: "as conditions of biological plausibility" becomes "as necessary conditions of biological
  plausibility".
- Line 247, heading: "**Incomplete implementation-level validation.**"
- Line 250: "so there is nothing yet to check a circuit-level claim against" becomes "so no wiring
  diagram yet exists against which a circuit-level claim about scalar resolution could be checked".
- Line 253: "- **Limited empirical support for the Gaussian and locality stipulations.** No
  independent evidence establishes Gaussian cortical representations. Locality is stipulated rather
  than established. Three-factor learning rules, in which a neuromodulatory signal broadcast to many
  synapses gates plasticity, show that biological plasticity is not confined to strictly two-factor
  rules (Frémaux & Gerstner, 2016 [verify]). A broadcast signal can nonetheless be physically present
  at the synapse, so the evidence bears on the universality of Bogacz's two-factor form and leaves
  open whether a locality constraint of some form holds."

### ER13. Section 1.1: the criteria are an operational signature (approved as recommended, R2-36)

Line 59, last sentence becomes: "Their conjunction is the operational signature by which this paper
identifies an implicature reached through strengthening; it does not by itself establish the
mechanism or the trajectory by which the implicature was reached."

### ER14. Footnote [^contextblind]: an analogy (approved as recommended, R2-36)

Line 126: "maps onto the feedback path" becomes "is analogous to the feedback path". The review's
other half (that a fixed \(\mu_u\) does not establish compositionality) misreads the footnote, which
says our present architecture "need not commit itself", and is not acted on.

### ER application (2026-09-28)

The user ruled (R2-37) that ER2, ER3, ER6, ER9, ER10 and ER11 are fixed as is accurate to the
literature and to fact. All approved blocks were then applied together; T-ER4 and T-ER7 are open and
nothing under them changed. **Checks against sources before application:**

- **ER10, Cremers et al. (2023)**, read in the arXiv version (2202.07023). Listener-side
  anti-exhaustivity is \(L_1(w_{ab}\mid A)>P(w_{ab})\), a posterior above the prior (their (6-b)).
  They call the Degen et al. (2015) case, where baseline RSA leaves *all* too probable after *some*,
  not "genuine anti-exhaustivity" (§4.1). Their experiment tested *the sandwich* against *the sandwich
  and the soup*, not *some*/*all* (§5). They found no anti-exhaustivity; message choice was sensitive
  to priors; the best-fitting models include an encapsulated exhaustivity mechanism (abstract). The
  applied text says each of these. Line 80's opening sentence was drafted anew, since line 79 already
  reports Degen et al.'s finding: "The finding is tied to Degen et al.'s task and to the baseline they
  tested."
- **ER11(d), Kennedy and McNally**, read in the 2004 draft (the published 2005 version not read, so
  **[verify] stays**). A scale has three parameters, degrees, dimension and ordering relation, and
  scales can be distinguished by any of the three: *tall* and *short* share degrees and dimension and
  differ in ordering (§3). So the old "identity is the dimension" was also wrong, and the applied row
  says the scale is identified by the triple. The four types are their (22). They assume degrees
  isomorphic to the reals in [0, 1] without requiring them to be numbers, which fits the measurement
  row's fix.
- **ER11(a), Katzir (2007)**: the quoted phrase is on p. 685, just before (41).
- **ER11(b), van Tiel et al. (2016)**: the paper was not read in this session. Its attribution of
  diversity to boundedness and semantic distance is from the agent's knowledge, so [verify] stays.
- **ER3**: written without \(\theta_u\), \(\sigma_S\), \(p_0\) or \(\chi_y\), none of which Section 1
  has defined (Entry 5c). Their content is given in words, with the pointer to text cell 4 Parts B
  and C.
- **ER5**: Kratzer (1981) and Spohn (1988) enter with [verify] (§1.6).

| Date | Blocks applied to `integrated_outline.md` | Commit | Notes |
|---|---|---|---|
| 2026-09-28 | ER1, ER2, ER3, ER5, ER6, ER7 (not T-ER7), ER8, ER9, ER10, ER11, ER12, ER13, ER14 | see git log | T-ER4 and T-ER7 open |

### T-ER4 and T-ER7 application (2026-09-28)

Applied together, as the user instructed: T-ER4 items 1–4 (lines 117 and 120, the footnote
`[^linear]` placed after `[^contextblind]` at the end of Section 1.4, and the synthesis at line 185)
and T-ER7 option (A) (lines 259 and 261). Two details at application:

- **Line 117.** The line sits above the definition of the kernel, so it names the kernel as "the
  kernel the two share when \(C=\operatorname{supp}P\) (defined below)", which carries item 4's
  condition to that line too.
- **Line 141, the row about what the implicature does to the kernel, and line 144, the kernel
  derivation.** Neither is reworded (T-ER4, "Consequential edits"): what they say holds under the
  ideal reading.

T-ER4 item 6 (main.ipynb Appendix D §1, the \(\ker\chi\) convention, the Eq. (6) preamble) is recorded
only; the notebook is untouched. "Empiricist" no longer occurs in the outline. New [verify]
citations: Givant and Halmos (2009); Bacon (1620).

| Date | Blocks applied to `integrated_outline.md` | Commit | Notes |
|---|---|---|---|
| 2026-09-28 | T-ER4 (items 1–4), T-ER7 (A) | see git log | Review round ER closed in the outline; T-ER4 item 6 open in main.ipynb |

### T-ER4 item 6 in main.ipynb (2026-09-28)

The user instructed the open main.ipynb items addressed. Checkpoint: clean tree at **66158fd**
(`agent/agent.md` §4.2). Markdown only, in two cells, validate-then-mutate with read-back (§4.3);
no code cell touched and no re-execution.

- **Appendix D §1** (cell index 20). The mask now acts on propositions, \(h_X(A)=A\cap X\), and its
  kernel is the ideal generated by \([0,1]\setminus X\), with \(\ker X\) written for the generator.
  One parenthesis says why the mask cannot act on states (the state \(0\)). A new paragraph before "What
  the inventory contains" gives the grid's linear form and the convention
  \(\ker\chi_y=\mathbf 1-\chi_y\), so \(\chi+\ker\chi=\mathbf 1\).
- **Text cell 3, Eq. (6) preamble** (cell index 4). \(\chi_{y,k}=1\) exactly where \(\zeta_k\) lies in the
  region that Eq. (A1) assigns to \(E_y\). No new symbol was introduced, since \(R\) already names regions
  (Eq. 27).
- `agent/decisions.md` A18 gains a dated finding: nothing in the decision moves.
- No other live site carries the old wording; `backups/` snapshots are left as they are.

**Observation, not acted on.** Appendix A's first paragraph says "\(s\) therefore lives on an open
scale". That is a statement about \(s\)'s logit coordinate, but it reads against R2-23 (the
architecture initializes the complete scale as the closed [0, 1]; the mapping comes afterwards).
Raised with the user.

### The two new citations verified (2026-09-28, the user's instruction)

- **Givant and Halmos (2009).** Checked against Crossref's record of the book
  (10.1007/978-0-387-68436-9: Springer, *Undergraduate Texts in Mathematics*, 2009) and of its chapters.
  The chapter records list Givant first, so the entry reads "Givant, S., & Halmos, P.", as the outline
  already cited it. The two claims the outline cites the book for sit in its chapters 18 "Ideals and
  Filters" (pp. 149–163), 21 "Homomorphism and Isomorphism Theorems" (pp. 178–187) and 31 "Measure
  Algebras" (pp. 288–299); chapter 17, "Congruences and Quotients", is also relevant. The claims are
  that the kernel of a Boolean homomorphism is an ideal, and that a measure algebra is the quotient by
  the ideal of null sets. **Springer's chapter text could not be read** (the pages require
  authentication), so the check is of the record and chapter placement, not of the wording. The
  in-text citation now carries the chapters: "(Givant & Halmos, 2009, chaps. 18, 21, and 31)".
- **Bacon (1620).** Checked against the full text of Joseph Devey's edition (New York: P. F. Collier &
  Son, 1902; Project Gutenberg eBook 45988). Book II, aphorism XXXVI describes the fourteenth rank of
  prerogative instances, the "instances of the cross" (elsewhere translated "of the fingerpost";
  Latin *instantiae crucis*). When the understanding is uncertain to which of two or more natures a
  cause should be assigned, the instance decides the question: one is received as the cause, the other
  rejected. The outline's "the idea of a crucial experiment" is faithful to it. APA 7th cites a classic
  work in a later edition with both dates: in-text "(Bacon, 1620/1902, Book II, aphorism 36)".
- Both **[verify]** marks removed. Both entries added to the reference list in alphabetical order:
  "Bacon, F. (1902). *Novum organum* (J. Devey, Ed.). P. F. Collier & Son. (Original work published
  1620)" and "Givant, S., & Halmos, P. (2009). *Introduction to Boolean algebras*. Springer.
  https://doi.org/10.1007/978-0-387-68436-9".
- Duhem (1954) keeps its [verify]; it was not part of this check.

### Givant and Halmos (2009) checked against the text; Appendix A reworded (2026-09-28)

- **Givant and Halmos (2009)**, read in `agent/literature/Halmos&Givant_2009.pdf` (added by the user).
  The title page lists Steven Givant first, confirming the entry. Both claims are in the text:
  - the kernel of a Boolean homomorphism is the set of elements it maps to 0, and "is always an
    ideal" (chap. 21, p. 178);
  - the projection of \(B\) onto \(B/M\) has kernel exactly \(M\) (chap. 18, p. 153);
  - the elements of measure zero form a σ-ideal, and passing to the quotient modulo that ideal yields
    a unique positive measure (chap. 31, pp. 291–292, Lemma 1); a measure algebra is a σ-algebra with
    a positive measure (p. 294).

  The in-text citation now carries pages: "(Givant & Halmos, 2009, pp. 153, 178, 291–292)". The
  earlier caveat (text unreadable) is withdrawn.
- **main.ipynb, Appendix A's first paragraph** (the user's instruction; R2-23). "\(s\) therefore lives on
  an open scale" conflated the scale with the state's coordinates. It now says: the scale on which Eq. (5)
  defines the entries is the closed interval \([0,1]\); the network carries the state in logit
  coordinates (Eq. 1), a bijection only on the open \((0,1)\), so the endpoints have no \(\zeta\) coordinate.
  The paragraph heading "Realizing \(E_y\) on the open scale" is now "Realizing \(E_y\) on the grid". Two
  cells made the same slip, and the same wording was applied there, so that no half of the coupling is
  left: text cell 4 ("which the open scale excludes" becomes "which the logit coordinates exclude") and
  Appendix C §3 ("the scale is **open**, its two endpoints…" becomes "the scale's two endpoints…").
  Statements that the *state* lies in the open interval (Text cell 1; text cell 3 §1; Appendix B's
  motivating case; Code Cell 9's comment) are correct and unchanged. Markdown only; no re-execution.
  Checkpoint: clean tree at 16eede3.

---

## 13. Section 3 round (opened 2026-09-28)

### 13.0 The user's instructions (verbatim, 2026-09-28)

> Good. Let's now start Section 3 revision. Besides the K* tasks I have some questions/points to address for the Section 3 outline in its current form:
>
> 1. Section strategy should be numbered section 3.0. Now the current outline says that a resulting cost is it needs a relay for local learning at m>1. Why is this a result of the strategy? If the reason is not covered in the paper, then a pointer should guide the reader to a more comprehensive explanation of the atrribution.
> 2. section 3.1: this section should be named Desing commitments. The word "requirements" is inappropriate because they are not requirements that are forced by any known fact. This section should also clarify the motivation of these commitments by pointer/citations or by words.
> 3. section 3.2: refrain from referring to ell_0 as "the prior". There are multiple priors (variational and fixed) in the architecture. Beyond the background sections, do not refer to any priors bare. Refer to "ell_0" as the world state prior. Then clarify that the position it occupies in this architecture is the constant of the generative function g_L that maps world state phi_S to lexical state phi_L. Then note that the Bayesian prior in question here is not ell_0 but the variational phi_S. Compare this framing with the RSA/wRSA positioning of world state prior. For the framing of theta_L, instead of "the lexical threshold has a semantic interpretation", say "As phi_L is clamped, the lexical threshold is define as a function of n, where n is ...". Then clarify that this definition of theta_L and n as functions of each other is a stipulation that introduces a claim on the dependency between number of atoms and the gradable adjective threshold.
> 4. section 3.6: the delta readout entry currently claims it is local; is this true? Also, my understanding is that this readout is still different from Bogacz's readout; if this is right, then clarify. Also, I don't understand what is intended by the sentence "its nearest scalar statistic is the Voronoi cell ...". Again, the Voronoi cell is our stipulation, and it needs to be charactized as so and given the motivation by pointer and/or by words.
> 5. the first three entries of section 5.6 stipulations should move to their relevant subsections in section 3. The uniform exposure and the inventory containing at least one entry and its kernel are stipulations. That absolute 0 and absolute 1 are unrepresentable is not a stipulation, but a prediction that follows from specific choices that the architecture makes. A primitive choice may be a stipulation on our part or a choice forced by construction. But anything that follows from a choice should not be named a stipulation. Hence, these three should not be conflated: a choice forced by construction and constitutes a stipulation on the process; a stipulated choice that is not forced by construction that also constitutes a stipulation on the process; a prediction, or consequence, that either follows from some upstream stipulations or the architecture in general.
> 6. All design specifications and dynamics claims in section 3 should point to a corresponding text cell in notebook that carries the more rigorous definition. All stipulations that does not follow from the construction or from known fact should be clearly declared as such and given some motivation for stipulating so by pointer and/or words. All design choices that is directly forced by the construction should also be declared so when they are first introduced. Footnotes should be added to design choices that diverge from Bogacz's own instantiation, with cf. Bogacz pp. Important divergence that the reader should note can be stated in the passage instead.

Line numbers below cite the outline at 196a8bf (Section 3 = lines 270–341; Section 5.6 = lines 528–564).

### 13.1 Rules of this round (the user's points 5 and 6)

- **S3-R1. Three statuses, never conflated** (point 5). Every design element of Section 3 carries one:
  - **(F) forced by the construction**: a primitive choice the construction leaves no alternative
    to; it is still a stipulation on the process, since the construction is.
  - **(S) stipulated**: a primitive choice this paper makes and the construction does not force; a
    stipulation on the process.
  - **(C) consequence**: a prediction or property that follows from upstream (F) or (S) choices, or
    from the architecture in general. **Never called a stipulation.**
- **S3-R2. Pointers** (point 6). Every design specification and dynamics claim in Section 3 points
  to the notebook text cell that carries its rigorous definition (Entry 9's form).
- **S3-R3. Declaration** (point 6). Each (S) is declared as such where first introduced, with its
  motivation (words, pointer or citation). Each (F) is declared as forced where first introduced.
- **S3-R4. Divergence from Bogacz** (point 6). A design choice that diverges from Bogacz's own
  instantiation gets a footnote "cf. Bogacz (2017, §x, Eq. y)"; a divergence the reader must weigh is
  stated in the passage instead. The source is `agent/decisions.md` §D (the Bogacz divergence
  register, D1–D12) and the "Bogacz status" field of each A entry. **Section and equation pinpoints,
  not page numbers** (the user, Q19, R2-42): the tutorial in `agent/` is the unpaginated PMC version.
- **S3-R5. No bare "prior" outside the background** (point 3). In Sections 3–6 every "prior" is
  qualified: *the base world prior* \(p_0\) (with \(\ell_0=\log p_0\) its log on the grid; the
  notebook's name, kept by the user, Q21, R2-43), *the
  terminating prior* \(\mu_u\), *the prior of the situation field* (the Gaussian centred on
  \(g_S(\varphi_u)\)), or a named family of base world priors (*flat*, *Gaussian*, *Beta*,
  *delta-like*). About 30 occurrences in Sections 3–6 (count of 2026-09-28); swept at application as
  task **L6**, with L3's four-term sweep.

### 13.2 Status ledger of Section 3's design elements

Each row is placed where the "Home" column says, with its status declared (S3-R3), its pointer
(S3-R2) and, where the last column says so, a Bogacz footnote or a sentence in the passage (S3-R4).

| # | Element | Status | Home | Notebook pointer | Bogacz (S3-R4) |
|---|---|---|---|---|---|
| 1 | One objective for inference and learning | F | 3.1 | text cell 3 §§5, 7 | instance |
| 2 | Local computation and local plasticity | F | 3.1 | text cell 3 §7; appendix B *Locality* | instance (his §1) |
| 3 | Gaussian generative densities, so a continuous state on \(\mathbb R\) (K18) | F | 3.1, 3.2 | text cell 3 §1 | instance |
| 4 | An unbounded coordinate for the proportion (F); that it is logit, \(\zeta=\operatorname{logit}s\) (S) (K14; R2-46) | F / S | 3.2 | text cell 3 §1, Eq. (1) | cf. his remark on negative light intensities (§2) |
| 5 | Complete scale is the closed \([0,1]\); entries defined on it (K17) | S | 3.2 | text cell 3 §3 item 2, Eq. (5); appendix A | none |
| 6 | Grid truncation \(Z\) (\(K\) is an accuracy parameter, not a commitment) | S | 3.2 | text cell 3 §1 | none |
| 7 | Situation level field-valued (log-weights over \(\zeta\)) | S | 3.2 | text cell 3 §1 | **footnote**: his state node estimates the world quantity (A21) |
| 8 | Levels \(y\leftarrow L\leftarrow S\leftarrow u\leftarrow1\); utility the final level (K10) | S | 3.3 | text cell 3 preamble 1, §4 Eq. (7) | instance (hierarchy, his §4.2) |
| 9 | \(\varphi_L\) clamped by the utterance | S | 3.3 | text cell 3 §4 item 1 | instance (D8) |
| 10 | \(\varepsilon_y\equiv0\); \(\theta_L\) not learned | C (of 9) | 3.3 | Eq. (8); appendix A, Eq. (A4) | — |
| 11 | Exclusion-set entries | S | 3.2 | text cell 3 §3 item 2; appendix D §3 | no counterpart (input encoding) |
| 12 | Finite lexical strength \(\Lambda\) (value 8) | S | 3.2 | text cell 3 §3 item 6; text cell 6 | none |
| 13 | \(\ell_0\) the constant of \(g_L\) | S (A3: a commitment) | 3.2 | text cell 3 §4 item 2, Eq. (9); appendix D §5 | **footnote**: \(\ell_0\) fixed where his \(v_p\) learns (D3) |
| 14 | Default base world prior \(\mathcal N(0,1)\) in \(\zeta\) | S | 3.2 | text cell 3 §3 item 4 | none |
| 15 | Base world priors need not be Gaussian (K13) | C (of 7, 13) | 3.2 | text cell 3 §3 item 4 | **footnote**: his world-quantity prior is Gaussian (§2, Eq. 3) |
| 16 | Every \(\sigma=1\); no precision inference (K8) | S | 3.1 | text cell 3 §3 item 1 | **footnote**: he learns \(\Sigma\) (§2.4, Eqs. 20–21; §5) |
| 17 | Linear maps, \(h=\mathrm{id}\) | S (determinacy) | 3.0, 3.3 | text cell 3 §4, §8.1 | instance (his Eq. 42) |
| 18 | \(g_S=\theta_uB\varphi_u\), \(\theta_u\) scalar, \(B\) one fixed projection | S | 3.3 | text cell 3 §4 item 3; appendix B *Locality* | **in the passage**: weight sharing (D1) |
| 19 | \(\mu_u\neq0\) | F | 3.3 | text cell 3 §3 item 5; appendix B | cf. his Eq. (25) at \(v_p=0\) |
| 20 | \(\mu_u=\mathbf 1\) | S | 3.3 | text cell 3 §3 item 5 | **footnote**: fixed where his \(v_p\) learns |
| 21 | \(\theta_u\) learned by the Hebbian gradient (Eq. 20) | F | 3.4 | text cell 3 §7, Eq. (20) | instance (his Eqs. 25, 29) |
| 22 | Results at \(\theta_u^\ast\), the asymptote | S (determinacy) | 3.0, 3.4 | text cell 3 §8.5; appendix B, Eq. (B2) | **footnote**: his parameters never converge (§2.4) (D12) |
| 23 | \(\theta_u(0)=0\) | S | 3.4 | text cell 3 §7 | no counterpart (A10) |
| 24 | Uniform exposure \(p(y)\) (from 5.6) | S | 3.4 | appendix B; text cell 3 preamble 3 | none |
| 25 | Inventory \(\supseteq\{\chi,\ker\chi\}\) (from 5.6) | S | 3.4 | appendix D §1; appendix B | none |
| 26 | Timescale commitment \(\tau_\varepsilon\le\tau_\varphi/4\lambda_{\max}(H)\) | S | 3.4 | text cell 3 preamble 7, §8.3 | **footnote**: his assumption is qualitative (§5.1; Discussion) (D4) |
| 27 | Strict concavity, unique fixed point, closed forms | C (of 7, 9, 16, 17) | 3.4 | text cell 3 §§6, 8.1, 8.6 | — |
| 28 | Stiffness grows as \(\theta_u^2\) | C | 3.4 | text cell 3 §8.3 | — |
| 29 | \(m=2\) | S (R2-47) | 3.5 | text cell 5 Part A; appendix C | none |
| 30 | Relay at \(m>1\) | C (of 2, 18, 29) | 3.4 | appendix B, Eq. (B4); appendix_E.ipynb E.1–E.2 | **footnote**: not his §5 interneuron (D5) |
| 31 | \(\theta_L\) defined through \(n\) so that the region each entry leaves open is the Voronoi cell of the count it anchors; Eq. (A5) is the closed form this fixes (R2-41) | S | 3.3 | appendix A, Eq. (A5) | none |
| 32 | \(n=10\) | S | 3.3 | appendix A | none |
| 33 | Voronoi cells of the \(n+1\) counts | part of the stipulation of row 31 (R2-41) | 3.3 | appendix A | — |
| 34 | Exact 0 and exact 1 unrepresentable (from 5.6) | C (of 4, 31) | 3.3 | appendix A | — |
| 35 | Delta read-out | F, applied to a field (C of 7) | 3.6 | text cell 3 §4 item 5 | **in the passage**: differs from his (D9, A21) |
| 36 | Normalized read-out \(q\) | S (for comparison) | 3.6 | text cell 3 §4 item 5, Eq. (12) | **footnote**: outside his construction (D9) |
| 37 | Mode read over \(\zeta\) | S | 3.6 | text cell 4 Part D | none |

### 13.3 Blocks

#### S3-0. Section 3.0: the strategy, and what the relay is a cost of (the user's point 1)

- Heading becomes **"## 3.0 Section strategy: determinacy"**.
- **Why the relay is not a cost of the strategy.** The relay follows from two commitments meeting under
  locality: \(\theta_u\) is **one scalar** gaining the fixed profile \(B\) (row 18), and \(m=2\)
  (row 29). At \(m>1\) the scalar's gradient is a sum of \(m\) Hebbian products formed at \(m\)
  synapses (appendix B, Eq. B4), which no synapse can read. Neither commitment is one of the
  strategy's three choices. The scalar was chosen so that \(B\) could be read as one projection,
  which is what keeps Eq. (20) local at \(m=1\) (appendix B *Locality*; `agent/decisions.md` A4).
  A4 records a determinacy-related reason too: a free matrix of weights is local but **unidentified**,
  since \(\mu_u\) anchors one direction and the others diverge. That analysis is **in scratch only, not
  in the notebook** (A4, "Evidence"), so the paper cannot point to it (Q22).
- **Change (approved by the user, Q22 option a, R2-44).** The costs bullet becomes: "The strategy's costs are explicit.
  The field-valued situation level (choice 2) makes the network represent a value at every grid node
  (main.ipynb text cell 3 §1). Reporting at \(\theta_u^\ast\) (choice 3) means reading configurations
  whose stiffness grows as \(\theta_u^2\), so the separation of timescales the dynamics assert grows
  with it (text cell 3 §8.3). The flow that learns \(\theta_u\) has no principled halting rule, which is
  why its asymptote rather than a halted value is reported (text cell 3 §8.5)." The relay moves to 3.4
  with its actual attribution (S3-4).
- **K5** joins 3.0: "In a small state space, exact Bayesian computation would be possible. The
  variational formulation is used because it defines explicit recurrent dynamics whose implementation
  properties can be tested, and the closed forms make that test exact (text cell 3 §8.6)."

#### S3-1. Section 3.1: design commitments (the user's point 2)

- Heading becomes **"## 3.1 Design commitments"**. "Requirement" is not used for any of them.
- Proposed text:
  - "The architecture rests on commitments of two kinds, and each is declared where it is introduced:
    those the construction forces, and those this paper stipulates without the construction forcing
    them. Both kinds are stipulations about the process (cf. Section 2.5). What follows from them is
    stated as a consequence, never as a stipulation."
  - "Interpretation is listener-side model inversion: the world state is latent and the utterance is
    observed. This bidirectional inference is not RSA's recursive social reasoning (cf. Section 1.2)."
    (K1)
  - "Forced by the construction. (i) One objective serves inference and learning: state units ascend
    \(\mathcal F\), and the one plastic parameter follows its gradient (Section 2.2, step 8; main.ipynb
    text cell 3 §§5, 7). This is what gives the concavity and closed forms below their meaning (K2).
    (ii) Computation and plasticity are local in Bogacz's two senses (Section 2.2, step 1). Locality is
    imposed before the architecture is built and fixes which messages and plasticity rules are
    admissible (K6); the architecture follows Whittington and Bogacz's (2017) standard of local Hebbian
    plasticity (K7). (iii) The generative densities are Gaussian, so the state is continuous (Section
    3.2)."
  - "Stipulated. (i) World knowledge constrains interpretation without making lexical meaning
    indefeasible; the evidence of Section 1.3 motivates it, and finite lexical strength implements it
    (Section 3.2). (ii) The stationary point is available in closed form, so that the recurrent
    dynamics can be tested rather than assumed to converge (Section 3.0; text cell 3 §8.6). (iii) This
    phase performs no precision inference: every variance is fixed at one, which narrows the
    architecture and removes one source of post hoc flexibility without answering the wider concern of
    Section 2.4 (text cell 3 §3, item 1).[^sigma] (iv) The remaining commitments are declared in the
    subsections that introduce them: the log-odds coordinate, exclusion-set entries, utility as the
    final level, and a two-dimensional utility basis (K10)."
  - `[^sigma]`: "Bogacz learns the variances, by the rules of his §2.4 (Eqs. 20–21) and, with an
    interneuron, §5 (cf. Bogacz, 2017, §2.4, Eqs. 20–21; §5)."
- The old requirement 1 splits: continuity is (F) and goes to 3.2 with K18; the field-valued situation
  level is (S) and goes to 3.2 with its reasons (row 7).

#### S3-2. Section 3.2: continuous state, the base world prior, and the soft lexical field (the user's point 3)

- **Opening (K18, K14, K17, K4).** "The state is continuous because the construction requires it: its
  densities are Gaussian, and a Gaussian lives on the real line (Section 2.1). That quantifiers and
  gradable adjectives both organize meaning over scales (Section 1.7) means that one representation
  serves both; it is not why the representation was chosen. The earlier discrete-state notebook
  failed the construction's constraints (Gu, 2026b). The complete scale is the closed interval
  \([0,1]\) on which every entry is defined (main.ipynb text cell 3 §3, item 2, Eq. 5): a totally closed
  scale in Kennedy and McNally's (2005) [verify] typology, with *no* and *all* anchored at its endpoints.
  Kennedy and McNally's dimension, what a predicate's scale measures, corresponds here to the one world
  quantity a configuration represents, the proportion \(s\). Because the construction's densities live
  on the real line, some unbounded coordinate for the bounded proportion is forced. Which coordinate is
  a stipulation: this paper carries the state in log-odds, \(\zeta=\operatorname{logit}(s)\) (text cell
  3 §1, Eq. 1). The choice matters, since the grid is uniform in \(\zeta\), the mode is read over
  \(\zeta\), and the lexical threshold acts in it. It is motivated by three properties of log-odds:
  translating by \(\theta_L\) in \(\zeta\) multiplies the odds, so the threshold is a log-gain (appendix
  A); the reflection \(s\mapsto1-s\) is \(\zeta\mapsto-\zeta\), so the two ends of the scale are
  treated alike; and log-odds is the standard coordinate for a proportion. Logit is a bijection only
  on \((0,1)\), so the open interval belongs to the coordinates and not to the scale.[^neglight] The hidden state is the
  pair \((\varphi_S,\varphi_u)\). A quadrature grid approximates integrals over \(\zeta\); it does not
  make the state categorical. Its node count \(K\) is an accuracy parameter; its half-width \(Z\)
  truncates the state space and is stipulated (text cell 3 §1)."
  - `[^neglight]`: "Bogacz keeps a Gaussian over light intensity though it admits negative values,
    for simplicity (cf. Bogacz, 2017, §2); the log-odds coordinate removes the corresponding
    mismatch here."
  - K17 (ii), Kennedy and McNally's dimension as the proportion \(s\), is included (the user, Q27,
    R2-48). The three motivations for logit were drafted by the agent, since none was recorded
    (`agent/decisions.md` I6, "Theoretical reason: none recorded"), and are **confirmed by the user**
    (Q29, R2-50).
- **The situation level is field-valued (row 7).** "This paper stipulates that the situation level
  carries a field: its units hold the log-weight of the world state at each grid node, and \(s\)
  appears only as a unit's label. Three reasons motivate it (text cell 3 §1): an entry is a region of
  the scale, which a single state unit could take in only through a step-shaped likelihood that
  destroys concavity; the evaluation's criteria are statements about mass; and the utility level acts
  on the shape of the belief.[^field]" `[^field]`: "In Bogacz's examples a state unit estimates the
  world quantity itself, and its settled activity is that quantity's most likely value (cf. Bogacz,
  2017, §2.2)."
- **Entries, lexical strength** (current lines 292–295, kept): exclusion coding declared (S), motivated
  by appendix D §3 (the tautology is the zero field); finite \(\Lambda\) declared (S), motivated by
  Section 1.3.
- **The base world prior (point 3).** Replaces lines 294 and 297:
  - "Write \(p_0\) for the base world prior and \(\ell_0=\log p_0\) for its log on the grid (main.ipynb
    text cell 3 §3, item 4). In this architecture
    \(\ell_0\) occupies one position: it is the constant of the generative function
    \(g_L(\varphi_S)=\ell_0-\varphi_S\), which maps the situation field \(\varphi_S\) to the lexical
    field \(\varphi_L\) (text cell 3 §4, Eq. 9). The placement is stipulated, not forced. It is
    preferred because the entry and \(\ell_0\) then meet in one lexical residual, the activity of one
    error unit, which makes \(\ell_0\) and lexical strength explicit counterforces, and because the
    network reaches the literal-listener field when the utility prediction is removed (text cell 3 §4,
    item 2; appendix D §5).[^ell0]"
  - "The Bayesian prior over the world state is therefore not \(\ell_0\). The belief over world states
    is the situation field \(\varphi_S\), a variational quantity that settles jointly with
    \(\varphi_u\). Its prior in the generative model is the Gaussian centred on the utility level's
    prediction \(g_S(\varphi_u)\) (text cell 3 §4, Eqs. 7 and 11). \(\ell_0\) enters the prediction of
    the lexical level, not the prior of the situation level."
  - "Compare RSA. There the base world prior \(P(s)\) is a fixed distribution that multiplies the
    truth set in \(L_0\) and the speaker model in \(L_1\) (Section 1.2). Wonky-world RSA makes it
    defeasible: the listener infers whether the elicited prior or a uniform fallback applies (Section
    1.3). Here the base world prior is fixed and enters only through \(g_L\), and what is inferred is
    the belief \(\varphi_S\). The two framings coincide in one limit: with the utility level
    disconnected and the situation level keeping no prior of its own, \(\varphi_S=\ell_0-\varphi_L\),
    the literal listener, where \(\ell_0\) plays exactly the part of RSA's \(P(s)\) (Section 1.3;
    text cell 4, Part C)."
  - "The field \(\ell_0-\Lambda\chi_y\) is a softened version of \(\log L_0\), up to normalization;
    as \(\Lambda\to\infty\) the soft penalty approaches a hard truth-conditional constraint. Finite
    \(\Lambda\) makes the lexicon defeasible: a sufficiently concentrated base world prior may override
    the entry."
  - **K13, the Gaussian assumption (row 15).** "The construction's Gaussian assumption is on the
    generative densities, here the residuals of the three levels (text cell 3 §5, Eq. 13). The world
    state prior need not be Gaussian, and in the evaluation it is not (Section 4.1.4), because it is
    not the density of any state: it is a constant of \(g_L\). The construction's derivation therefore
    survives a non-Gaussian \(p_0\). Where no elicited \(p_0\) is supplied, the default is
    \(\mathcal N(0,1)\) in \(\zeta\), a stipulation chosen to be consistent with the construction's
    assumption (text cell 3 §3, item 4).[^gauss]" `[^gauss]`: "Bogacz's prior over his world quantity is
    Gaussian (cf. Bogacz, 2017, §2, Eqs. 1–3); here the world quantity is not a state (see above), which is why
    its prior need not be."
  - `[^ell0]`: "Structurally \(\ell_0\) is a weight on a tonic unit, as Bogacz's prior mean \(v_p\) is;
    it is fixed where his is learned (cf. Bogacz, 2017, §§2.3–2.4, Eq. 19)."

#### S3-3. Section 3.3: the prediction chain and the lexical threshold (the user's points 3 and 5)

- Heading becomes **"## 3.3 Prediction chain and lexical threshold"** ("semantic" dropped).
- Chain and clamp (current line 301–305) gain their statuses: the levels and utility as final level
  are stipulated (row 8); the clamp is stipulated (row 9, with the out-of-scope \(g_y\) as its
  motivation, text cell 3 §4 item 1); \(\varepsilon_y\equiv0\) is its consequence.
- **\(\theta_L\) (point 3; revised by R2-41).** Replaces line 306: "As \(\varphi_L\) is clamped, the
  gradient that would learn the lexical threshold vanishes (appendix A, Eq. A4), and the threshold is
  defined as a function of \(n\), where \(n\) is the number of atoms the predicate resolves or, where
  nothing is counted, the number of distinguishable steps the scale affords. The definition is a
  stipulation, not forced by the construction, and it is chosen for one property. The scale's \(n+1\)
  counts divide it into Voronoi cells, each holding the proportions nearer one count than any other;
  \(\theta_L\) is defined so that, given \(n\), the region *all* leaves open is exactly the Voronoi
  cell of the count \(n\), and the region *no* leaves open is the cell of the count \(0\). That
  property fixes the function uniquely: the cell boundary lies half a cell from the endpoint, so
  \(\varsigma(-\theta_L)=1/(2n)\) and \(\theta_L=\log(2n-1)\) (appendix A, Eq. A5). Defining
  \(\theta_L\) and \(n\) as functions of each other introduces a claim about the dependency between
  the number of atoms a predicate resolves and the threshold of a gradable adjective. The value
  \(n=10\) is stipulated as well; what fixes \(n\) is left open (appendix A)."
- **The consequence, from 5.6 (point 5).** "One consequence follows, and it is a prediction, not a
  stipulation: exact 0 and exact 1 are unrepresentable at finite \(n\). *No* means below the
  resolution limit, and *all* within half an atom of the whole (appendix A). In the present
  implementation the two ends are symmetric, because one \(\theta_L\) fixes both; the symmetry need not
  survive an alternatives level that fixes them separately (Section 5.2)."
- **\(g_S\) and \(\mu_u\).** Line 307: "The utility level predicts the situation field through
  \(g_S(\varphi_u)=\theta_uB\varphi_u\) (text cell 3 §4, item 3), with \(\theta_u\) one scalar and
  \(B\) a fixed profile, stipulated. Bogacz's weights between levels are a free matrix, each entry
  learned by its own Hebbian product (Bogacz, 2017, Eq. 56); here they are tied to one scalar, and the
  learning rule stays local only because \(B\) is read as the fixed profile of one projection
  (appendix B, *Locality*)." (Divergence stated in the passage: row 18.) Line 308: "\(\mu_u\neq0\) is
  forced by the construction: otherwise the terminal contribution vanishes and \(\theta_u\) is
  unidentifiable, as Bogacz's Eq. (25) fails at \(v_p=0\) (text cell 3 §3, item 5; appendix B). The
  value \(\mu_u=\mathbf 1\) is stipulated.[^muu]" `[^muu]`: "Bogacz's prior mean is learned (cf.
  Bogacz, 2017, §2.4, Eq. 19); \(\mu_u\) is fixed." "The base world prior does not enter this map" replaces
  "The prior does not enter this map" (S3-R5).
- The \(c_y\) bullet (lines 309–313) is kept, with pointer text cell 5 Part A, Eq. (3a) / appendix C.

#### S3-4. Section 3.4: dynamics, learning, and the relay

- Current lines 317–322 keep their content, each with its pointer (text cell 3 §§7, 8.1–8.5).
- **K9 merged**: the timescale ordering and the damping bound as a commitment of this architecture,
  derived here, not Bogacz's (row 26, footnote); the learning rate as \(\tau_\varphi/\tau_\theta\);
  \(\theta_u(0)=0\) stipulated, where the network is the tempered control, so utility effects are
  displacements from a state the network passes through (row 23); joint settlement, and concavity as no
  proof against a staged algorithm reaching the same solution (text cell 3 §§7, 8.3, 8.5).
- **Learning \(\theta_u\), with two stipulations moved from 5.6.** "\(\theta_u\) follows the Hebbian
  gradient of \(\mathcal F\), as the construction prescribes (text cell 3 §7, Eq. 20), and results are
  reported at its asymptote \(\theta_u^\ast\) (Section 3.0; appendix B, Eq. B2).[^converge] The
  asymptote depends on the exposure ensemble, and two properties of that ensemble are stipulated. Exposure
  is uniform: this phase models no exposure statistics, so every utterance is weighted alike, as every
  connection is by fixing the variances (appendix B; text cell 3 preamble, item 3). And the inventory
  contains, for any entry, at least that entry and its kernel, \(\{\chi,\ker\chi\}\): antonymy is not
  a primitive of the architecture, and the kernel is the partner the architecture defines (appendix D
  §1; appendix B). The quantifier inventory contains *some* and *no* as such a pair; *all* is an
  unpaired member." `[^converge]`: "Bogacz's parameters are updated after every observation and never
  converge (cf. Bogacz, 2017, §2.4); the asymptote is this paper's reporting choice."
- **The relay, with its attribution (from S3-0; K11).** "Two commitments meet here: \(\theta_u\) is one
  scalar (Section 3.3) and the utility basis has two dimensions (Section 3.5). The scalar is chosen
  over a free matrix of weights for two reasons, both specified in appendix B: it lets \(B\) be read
  as one projection, which keeps the learning rule local at \(m=1\), and a free matrix, though local,
  is not identified, since \(\mu_u\) anchors only one of its \(m\) directions (main.ipynb appendix B,
  *Locality*; R2-44). At \(m>1\) the scalar's
  gradient is a sum of \(m\) Hebbian products formed at \(m\) synapses, which no synapse can read
  (appendix B, Eq. B4). Appendix E's relay forms that sum in one neuron's dendrite; the sum is relocated,
  not eliminated, and the relay must be fast (appendix_E.ipynb, E.1–E.2). The relay is the one
  circuit-level proposal this paper makes.[^relay]" `[^relay]`: "The relay is not Bogacz's §5
  interneuron, which removes a matrix inverse (cf. Bogacz, 2017, §5)."

#### S3-5. Section 3.5: the utility basis

- Declare \(m=2\) as stipulated, motivated by independent tilt and width coordinates (text cell 5 Part
  A), with the existing qualification that the parity argument makes two dimensions necessary only
  within definite-parity bases (appendix C). `agent/decisions.md` A7's finding PSF3 (one mixed-parity
  column separates the three) is why this is (S) and not (C) (Q26). Pointers on each bullet.

#### S3-6. Section 3.6: two read-outs (the user's point 4)

- **K3** opens the section: the posterior over field configurations, the delta at the settled
  configuration, and the normalized read-out \(q(\zeta)\) are three distinct objects.
- **The delta read-out.** Replaces line 336:
  - "**Delta read-out.** Under the construction's delta approximation, the posterior over field
    configurations is a point mass at \(x^\ast\) (main.ipynb text cell 3 §4, item 5). Reading it out
    takes no operation of its own: it is the settled activity of the state units. It differs from
    Bogacz's read-out in what that activity is. In his examples a state unit estimates the world
    quantity, so the delta at its settled activity is the most likely value of that quantity (Bogacz,
    2017, §§2.2 and 3). Here the state units carry log-weights over the world state, so the delta is at
    the most likely *field*: it gives no value of \(s\) and no mass over a region of the scale, and a
    statement about \(s\) has to be read off the field (text cell 3 §1)."
  - "The one scalar the delta read-out supplies without normalization is the position of the field's
    peak, the node where \(\varphi_S^\ast\) is largest. Finding it is not local in general, since it
    compares values across the grid. Where the field has a single local maximum, as in every reported
    configuration (measured, not shown; appendix A), comparing neighbours suffices, but a network doing
    so would need lateral access it does not have (Section 5.6)."
  - "The evaluation reads the peak against the Voronoi cells that the definition of \(\theta_L\) was
    stipulated to produce (Section 3.3): the mode position criterion asks whether the peak lies in the
    cell of *all* (text cell 4, Part D). The mode is read over \(\zeta\), a stipulation
    motivated by the grid's measure being uniform in \(\zeta\) (text cell 4, Part D)."
- **Answer to point 4.**
  - "Is local": **not as written.** The delta read-out, as the state vector itself, needs no operation,
    so locality is not in question for it. Its only scalar, the peak, needs a grid-wide comparison in
    general and neighbour comparison only under unimodality; that is 5.6's open read-out question.
  - The user's understanding is right: it differs from Bogacz's read-out because the state is a field
    (A21, D9).
  - "Its nearest scalar statistic is the Voronoi cell containing the peak" meant: the delta read-out
    supplies no masses, so the closest it comes to a statement about \(s\) is which cell of the
    \(n\)-count partition its peak falls in. **The Voronoi cell (Q24, answered by the user, R2-41)** is
    part of the stipulation: it is the reason \(\theta_L\) was defined through \(n\) in this form and
    not another, and Eq. (A5) is the closed form it fixes. The agent's first labelling, (C), was
    wrong.
- **The normalized read-out** is declared (S), kept for comparability with probabilistic accounts
  and outside the construction (text cell 3 §4, item 5, Eq. 12).[^q] `[^q]`: "Bogacz's approximate
  posterior is the delta; he rereads no state as a density (cf. Bogacz, 2017, §3, Eq. 34)."

#### S3-7. Section 5.6: the stipulations moved out, the O corner to 5.2 (the user's point 5; R2-45)

- Entry 1, uniform exposure → 3.4 (S). Entry 2, the inventory → 3.4 (S). Entry 3, exact zero → 3.3
  as a consequence, extended to exact 1 (C).
- **The subsection *Stipulations* is removed from Section 5.6, with no pointer left in its place**
  (the user, Q23).
- **Entry 4, the O corner, moves to Section 5.2**, where the symmetry of the two endpoints becomes
  relevant: it follows the last bullet there (the \(\theta_L\)/\(\theta_A\) intuition). Proposed text:
  "In the present implementation the reflected O corner, \(\{1\}\), is as representable as \(\{0\}\):
  one \(\theta_L\) fixes both endpoints, and the reflection \(s\mapsto1-s\) leaves the architecture
  unchanged. That symmetry is a consequence of the present implementation and need not survive a
  next phase in which \(\theta_L\) and \(\theta_A\) fix the two endpoints separately."
  (`agent/decisions.md` O9, O14; the equivariance is stated qualitatively, since no cell prints its
  number, C6.)

#### S3-9. main.ipynb appendix A: the order of the Voronoi argument (R2-41; not applied)

Appendix A presents the stipulation in the reverse order of its rationale. It declares Eq. (A5) first
("Declaring \(\varsigma(-\theta_L)=1/(2n)\) … gives \(\theta_L\) its denotation") and then says "The
**Voronoi cell** of a count follows". Proposed: state the Voronoi condition as what is stipulated (the
region each entry leaves open is the Voronoi cell of the count it anchors, given \(n\)), and derive
Eq. (A5) from it as the unique threshold meeting it. No number, code path or result changes. The
rationale was recorded nowhere in `agent/decisions.md`; the user's statement is added there as a dated
finding under A8 (2026-09-28).

#### S3-10. main.ipynb appendix B: a free matrix is unidentified (the user, Q22; R2-44; not applied)

Appendix B *Locality* states that the full matrix is local and that the scalar is what makes the
projection single; it does not say that a free matrix is unidentified. `agent/decisions.md` A4 records
that from scratch work only. Proposed paragraph, after *The price.* and before *What fails at
\(m>1\)*. It is a derivation and quotes no number (C6).

> **A free matrix is local, but not identified.** Were the \(u\to S\) weights a free
> \(M\in\mathbb R^{K\times m}\), \(\varphi_u\) would enter \(\mathcal F\) only through the prediction
> \(M\varphi_u\) and the prior cost \(\lVert\varphi_u-\mu_u\rVert^{2}\). For any invertible
> \(C\in\mathbb R^{m\times m}\) with \(C\mu_u=\mu_u\), the substitution
> \((M,\varphi_u)\mapsto(MC^{-1},C\varphi_u)\), applied for every utterance at once, leaves every
> prediction unchanged and turns the prior cost into \(\lVert C(\varphi_u-\mu_u)\rVert^{2}\). At
> \(m>1\), \(\mu_u\) fixes one direction of \(\mathbb R^m\) and no more. Take \(C\) to be the identity
> on \(\mu_u\) and \(c\,I\) on its orthogonal complement: as \(c\to0\) the prior cost falls wherever a
> settled \(\varphi_u\) departs from \(\mu_u\) off its ray, so \(\tilde{\mathcal F}\) rises strictly,
> while the columns of \(MC^{-1}\) off that ray grow as \(1/c\). \(\tilde{\mathcal F}\) therefore has no
> maximizer in \(M\) unless every settled \(\varphi_u\) lies on \(\mu_u\)'s ray, and learning drives
> \(M\) off to infinity. The scalar \(\theta_u\) admits only \(C=cI\), which fixes \(\mu_u\) only at
> \(c=1\), so the degeneracy does not arise: \(\mu_u\) anchors the one direction the scalar has. This
> is the second reason for the scalar, beside the single projection: it gives \(\theta_u^\ast\) a value
> the configuration fixes (Eq. B2).

The derivation was checked by the agent on 2026-09-28: the substitution preserves \(M\varphi_u\)
exactly, and for \(M'=MC^{-1}\) the maximum over \(\varphi_u'\) is at least the old maximum with the
smaller prior cost, so \(\tilde{\mathcal F}(M')>\tilde{\mathcal F}(M)\) whenever some settled
\(\varphi_u-\mu_u\) has a component off \(\mu_u\). A4's "Evidence" field is updated when this is
applied. The outline's relay paragraph points here (S3-4). `appendix_E.ipynb` E.1 introduces the
relay without saying why the gain is a scalar; one sentence pointing to appendix B *Locality* is
proposed there too.

#### S3-11. main.ipynb text cell 3: the coordinate (the user, Q25; R2-46; not applied)

Text cell 3 §1 says twice that Eq. (1) is "a change of coordinates and not a modelling assumption"
(once after Eq. 1, once in *The grid carries two parameters*), and preamble item 2 states the
coordinate without a status. Proposed: after Eq. (1), "That the state needs an unbounded coordinate is
forced by the construction, whose Gaussian machinery lives on \(\mathbb R\). That the coordinate is
logit is a stipulation of this implementation, and results depend on it: the grid is uniform in
\(\zeta\), the mode is read over \(\zeta\) (Text cell 4, Part D), and \(\theta_L\) is a log-gain in it
(Appendix A)", followed by the motivation confirmed by the user (Q29, R2-50): "It is chosen because translating by
\(\theta_L\) in \(\zeta\) multiplies the odds, so the threshold is a log-gain; because the reflection
\(s\mapsto1-s\) is \(\zeta\mapsto-\zeta\), so the two ends of the scale are treated alike; and because
log-odds is the standard coordinate for a proportion." The second occurrence
becomes "Eq. (1) is a stipulated choice of coordinates; the truncation that follows it is a further
stipulation". No number, code path or result changes. `agent/decisions.md` I6 gains the recorded
reason, as "agent, confirmed by user (2026-09-28)".

#### S3-8. K items not placed in Section 3

K12, K15 and K16 belong to Section 5.1 and K19 to Section 4 (§8). They stay for those sections'
rounds (the user, Q28, R2-49).

### 13.4 Questions for the user (Section 3 round)

- **Q19.** *Answered (R2-42): cite sections and equations.* **Bogacz's page numbers.** `agent/Bogacz_2017_Free_Energy_Tutorial.md` is unpaginated (PMC).
  Add the journal PDF to `agent/literature/` for "cf. Bogacz (2017, p. x)", or accept section and
  equation pinpoints ("cf. Bogacz, 2017, §2.4, Eqs. 20–21"), which APA 7th permits for unpaginated
  sources?
- **Q20.** *Answered below (R2-51).* **Two phrasings in point 3.** (a) \(\varphi_S\) is the *situation field*, the network's belief
  over world states; the world state is \(s\). The draft says "the situation field \(\varphi_S\)", not
  "world state \(\varphi_S\)". (b) \(\varphi_S\) is the variational *belief*, the settled estimate,
  and not a prior. Its prior in the generative model is the Gaussian centred on \(g_S(\varphi_u)\). The
  draft states that and compares with RSA's \(P(s)\) through the literal-listener limit. Is this the
  framing you meant?
- **Q21.** *Answered (R2-43): keep the notebook's name, "base world prior", in the outline too.* **Naming.** The outline would say "world state prior"; the notebook says "base world prior"
  (text cell 3 §2, §3 item 4, and throughout). Rename in the notebook too (Entry 5), or gloss once in
  3.2 as drafted?
- **Q22.** *Answered (R2-44): option (a), and a free matrix's unidentifiability goes into appendix B, to which the relay's introduction points (S3-10).* **The relay's attribution.** (a) Recommended: move the relay out of 3.0's costs into 3.4,
  attributed to the scalar \(\theta_u\) and \(m=2\). (b) Keep it as a cost of determinacy, which needs
  A4's matrix-identifiability analysis written into appendix B first (it is in scratch only).
- **Q23.** *Answered (R2-45): remove *Stipulations* from 5.6 with no pointer; the O corner moves to 5.2 (S3-7).* **Section 5.6 after the move.** Replace *Stipulations* with the one back-pointer sentence, and
  move the O-corner entry to *Architectural limits*?
- **Q24. The Voronoi cells.** *Answered by the user (R2-41):* the Voronoi cell is part of the
  stipulation, not a consequence of it. \(\theta_L\) was defined as a function of \(n\) such that the
  resulting all-region is the Voronoi cell of *all* given \(n\); that is why the function has the
  form of Eq. (A5) and not another. Checked: \(\varsigma\) is strictly monotone, so the condition fixes
  \(\theta_L=\log(2n-1)\) uniquely (at \(n=2,4,10,201\) the all-region's lower edge equals
  \(1-1/(2n)\) exactly). Ledger rows 31 and 33, S3-3 and S3-6 revised; S3-9 added.
- **Q25.** *Answered (R2-46): Section 3 states that some unbounded coordinate is forced and names the choice of logit as the stipulation; matching notebook fix (S3-11).* **The log-odds coordinate.** Text cell 3 §1 calls Eq. (1) "a change of coordinates and not a
  modelling assumption". An unbounded coordinate is forced (row 3), but *which* one is a choice, and
  results depend on it: the grid is uniform in \(\zeta\), modes are read over \(\zeta\), and \(\theta_L\)
  is a log-gain. The ledger marks logit (S). If you agree, text cell 3 §1's sentence needs a matching
  notebook edit.
- **Q26.** *Answered (R2-47): yes.* **\(m=2\)** marked (S), motivated by tilt and width, per A7's finding PSF3. Agreed?
- **Q27.** *Answered (R2-48): include.* **K17 (ii)**, Kennedy and McNally's dimension as the proportion \(s\): still "agent, pending".
  Include or leave out?
- **Q28.** *Answered (R2-49): they wait.* **K12, K15, K16 and K19** wait for the Section 5.1 and Section 4 rounds?
- **Q29.** *Answered (R2-50): confirmed.* The motivation drafted for choosing logit (S3-2): the threshold becomes a log-gain,
  the reflection \(s\mapsto1-s\) becomes \(\zeta\mapsto-\zeta\), and log-odds is the standard
  coordinate for a proportion. It is recorded nowhere, so it is the agent's. Confirm, amend, or supply
  the actual reason.
- **Q20.** *Answered (R2-51): yes.* The framing of S3-2 stands: \(\varphi_S\) is the situation field, a
  variational belief and not a prior; its prior in the generative model is the Gaussian centred on
  \(g_S(\varphi_u)\); \(\ell_0\) is the constant of \(g_L\) and plays the part of RSA's \(P(s)\) only in
  the literal-listener limit.
- **All questions of this round are answered.** The round is fully specified and awaits the user's
  word to apply (outline Section 3, 5.2 and 5.6, with L6; main.ipynb S3-9, S3-10, S3-11;
  appendix_E.ipynb's E.1 sentence).

### 13.5 Application log (2026-09-28)

Applied at the user's word ("apply and commit"). Checkpoint: **01025fc** (the specification committed
first, `agent/agent.md` §4.2 step 3).

- **Outline, Section 3** rewritten from S3-0 to S3-6 as specified, with R2-41 to R2-51 folded in; ten
  footnotes at the end of Section 3 (`[^sigma]` … `[^q]`), each "cf. Bogacz (2017, §…)" (R2-42).
  Placed: K1, K2, K3, K4, K5, K6, K7, K8, K9, K10, K11, K13, K14, K17 (i) and (ii), K18. Waiting:
  K12, K15, K16, K19 (R2-49).
- **Agent choices at application** (to confirm): (1) 3.2's softened-\(\log L_0\) sentence cites text cell 4 Part B for the \(\Lambda\to\infty\)
  limit, and its RSA comparison cites Part C for the literal listener; (2) the
  \(\theta_u(0)=0\) sentence and K9's learning-rate sentence sit in 3.4, K9's joint-settlement bullet
  after the stiffness bullet; (3) 3.4's exposure sentence keeps the removed 5.6 entry's second
  clause, as "A non-uniform exposure would move \(\theta_u^\ast\); how far is not tested (appendix
  B)"; (4) 3.5's first bullet drops "Use" for the declarative form required by S3-R3.
- **Outline, Section 5**: 5.6 *Stipulations* removed with no pointer (R2-45); the O corner appended to
  5.2 as specified (S3-7).
- **L6** (no bare "prior", Sections 3–6): 25 sites in Sections 4–6 qualified as "base world prior(s)",
  "the world state prior acting through RSA's speaker model" (4.1.4), "an elicited world state prior"
  (Section 5, the literal-listener bullet), and "earlier exposure" for "prior exposure" (6, item 3). No bare
  "prior" remains in Sections 3–6 (checked by script).
- **L3** (the four terms after the footnote, Sections 4–6): 23 sites. "The model" becomes "the
  architecture" where the present, specified architecture is meant, "the network" where a run of it
  is (4.1.4, 4.1.5), and "the full network" beside the literal listener and the tempered control
  (4.2); "The model reports \(\theta_u^\ast\)" becomes "This paper reports"; the generic "process" in
  5.3–5.5 becomes "computation" (L3's note on "a running process"); "the linear-Gaussian construction"
  (5.6) becomes "design". **Kept as "the model"**, in the defined sense of the proposal as a whole: H1's
  "In the model, \(\Lambda\) depends on how stably the predicate fixes \(n\)" (4.2.1) and Section 6
  item 2's "The model does not yet resolve how the lexical entry itself should be divided".
- **main.ipynb** (markdown only; no code cell, no re-execution): S3-9, appendix A reordered (the
  Voronoi condition stated as the stipulation, Eq. A5 derived); S3-10, appendix B *Locality* gains
  "A free matrix is local, but not identified"; S3-11, text cell 3 §1's two sentences on Eq. (1).
  **appendix_E.ipynb** E.1 gains one sentence pointing to appendix B for the scalar gain.
- **agent/decisions.md**: A4's evidence (the derivation now in appendix B), A8's finding (reordering
  applied), I6's coordinate status and reason (agent, confirmed by user).

**The old Section 3, verbatim (outline at 01025fc, lines 270–341).**

````markdown
# 3. Proposed architecture

## Section strategy: determinacy

- When Bogacz's construction permits several choices, the model selects the option that makes its predictions determinate from the configuration rather than from initialization, integration path, learning history, or an arbitrary stopping time.
- This preference is methodological, not empirical. This paper does not claim that the selected options are uniquely correct. Results remain conditional on them, and competing choices are identified as future comparisons.
- Three choices implement the strategy:
  1. Linear-Gaussian mappings yield a unique fixed point in closed form at fixed \(\theta_u\).
  2. A field-valued situation level keeps the mappings affine. Linearity yields concavity, and concavity yields a unique fixed point and closed-form solution.
  3. Results are reported at the asymptotic parameter \(\theta_u^\ast\), which is fixed by the configuration and does not depend on a stopping tolerance.
- The resulting costs are explicit: the model represents a value at every grid node, requires increasingly separated timescales as \(\theta_u\) grows, needs a relay for local learning at \(m>1\), and lacks a principled halting rule for the slow flow.

## 3.1 Design requirements

1. The world state is a proportion on a dense scale and must be represented as a field rather than a finite category.
2. World knowledge must constrain interpretation without making lexical meaning indefeasible.
3. Computation and plasticity must satisfy Bogacz's locality conditions.
4. The stationary point must be available in closed form so that recurrent dynamics can be tested rather than assumed to converge.

## 3.2 Continuous state and soft lexical field

- Represent the world state as \(s\in(0,1)\) in logit coordinates, \(\zeta=\operatorname{logit}(s)\). A quadrature grid approximates integrals over \(\zeta\).
- Distinguish the grid parameters. The node count \(K\) controls numerical resolution and converges under refinement. The half-width \(Z\) truncates the state space and has no analogous convergence target.
- Associate each utterance \(y\) with an exclusion set \(E_y\). Its lexical field is \(\varphi_L=\Lambda\chi_y\), where \(\chi_y\) indicates the excluded region and \(\Lambda\) controls lexical strength.
- Exclusion coding maps a tautological entry to zero, so “no lexical information” and “no lexical field” coincide.
- Let \(\ell_0=\log p_0\) denote the log prior on the grid. The field \(\ell_0-\Lambda\chi_y\) is a softened version of \(\log L_0\), up to normalization. As \(\Lambda\to\infty\), the soft lexical penalty approaches a hard truth-conditional constraint.
- Finite \(\Lambda\) makes the lexicon defeasible. A sufficiently concentrated prior may override the entry.
- The architecture places the prior in \(g_L(\varphi_S)=\ell_0-\varphi_S\), so prior and entry meet in one lexical residual. This placement is a commitment rather than a consequence of locality. It is preferred because the contest is represented by one error unit, it makes the prior and lexical strength explicit counterforces, and it allows the network to reach the literal-listener field when the utility prediction is removed.

## 3.3 Prediction chain and semantic threshold

- The prediction chain is
  \[
  y\leftarrow\varphi_L\leftarrow\varphi_S\leftarrow\varphi_u\leftarrow1.
  \]
  The utterance clamps \(\varphi_L\), so the utterance-level error is zero. If \(\varphi_L\) were inferred, the utterance-level weight would become learnable.
- The lexical threshold \(\theta_L\) has a semantic interpretation. Setting \(\varsigma(-\theta_L)=1/(2n)\) gives \(\theta_L=\log(2n-1)\), where \(n\) is the number of atoms or distinguishable steps resolved by the predicate.
- The utility level predicts the situation field through \(g_S(\varphi_u)=\theta_uB\varphi_u\). The prior does not enter this map.
- Require \(\mu_u\neq0\). Otherwise, the terminal contribution vanishes and \(\theta_u\) becomes unidentifiable.
- The utility level reads
  \[
  c_y=B^{\mathsf T}W(\ell_0-\varphi_L),
  \]
  a linear projection of the softened \(\log L_0\). The projection is invariant to the constant component, but the full model is not.

## 3.4 Dynamics, convergence, and locality

- Error units relax towards residuals, state units ascend \(\mathcal F\), and \(\theta_u\) follows the slow learning rule.
- Keep four results distinct: the state objective has a unique optimum; ascent follows when errors equal their residuals; the fast subsystem converges at every admissible separation; and monotonic ascent under the implemented start is measured rather than proved.
- At fixed \(\theta_u\), \(\mathcal F\) is strictly concave in \((\varphi_S,\varphi_u)\) for every \(\Lambda\), basis \(B\), and utility dimension \(m\). The closed forms therefore identify the global solution.
- The lexical field does not enter the Hessian, so convergence does not depend on the entry's shape.
- The stiffness ratio grows as \(\theta_u^2\). Strict concavity guarantees the destination, but conditioning determines the cost of reaching it.
- The shared scalar \(\theta_u\) creates a locality problem when \(m>1\), because the plasticity rule would otherwise require a synapse to read activity from other utility units. Appendix E's relay moves this sum into one dendrite. The sum is relocated, not eliminated.

## 3.5 Utility basis: tilt and width

- Use \(m=2\) so that tilt and width occupy independent coordinates. Separation alone could use one dimension, but it would combine the two effects.
- The odd basis vector is a monotone ramp that moves log-density between endpoints. It represents tilt.
- The even basis vector raises both tails relative to the centre. It represents width and therefore controls movement between central and extreme interpretations.
- The necessity of two dimensions holds only for definite-parity bases containing three utterances at one level. It does not show that every separating architecture requires \(m=2\).

## 3.6 Two read-outs

- The settled state is the pair \(x^\ast=(\varphi_S^\ast,\varphi_u^\ast)\). Two read-outs are available.
- **Delta read-out.** The approximate posterior over field configurations is a point mass at \(x^\ast\). This read-out requires no normalization and is local, but it supplies no probability mass over regions of the world scale. Its nearest scalar statistic is the Voronoi cell containing the peak of \(\varphi_S^\ast\).
- **Normalized read-out.** Define \(q(\zeta)\propto e^{\varphi_S^\ast(\zeta)}\). This supplies masses and expectations and permits comparison with RSA. It requires exponentiation at every node and a normalization across the grid, neither of which is part of the model's dynamics or locally available to one unit.
- Both read-outs share the same mode because exponentiation and normalization preserve the position of the maximum. They differ in their sensitivity to tempering: halving \(\varphi_S\) changes normalized masses but not the mode.
- This paper treats the delta read-out as the better-motivated read-out of the architecture because it is the object the dynamics settle to and avoids a global normalization that the network never performs.
- The evaluation nevertheless states its mass-based criterion on \(q\) for comparability with probabilistic accounts. Results from both read-outs are reported. Agreement between them does not make either result stronger, and disagreement does not make one a correction of the other.

---
````

**The removed Section 5.6 *Stipulations*, verbatim.**

````markdown
### Stipulations

- Exposure is uniform. Nonuniform exposure is a prediction for future work, not a tested condition.
- Each inventory is assumed to contain an entry and its kernel. The quantifier inventory contains *some* and *no* as a complementary pair, while *all* is an additional unpaired member.
- Exact zero is unrepresentable at finite granularity; *no* means below the resolution limit.
- The reflected O-corner is equally representable in the current implementation, but this symmetry need not survive a future asymmetric alternatives level.
````

---

## 14. Section 3 follow-up (2026-09-28)

### 14.0 The user's instructions (verbatim, 2026-09-28)

> Good. Several other points to address:
>
> 1. the earlier notebook should never be mentioned or referenced anywhere in main or in the paper.
> 2. For pointer to paper sections, number the paper sections using the section symbol, not the word "section".
> 3. following the first pointer to notebook, any pointer to the notebook should say (nbtc x...), short for notebook text cell. The acronym needs to be declared at first mention.
> 4. 3.0 should be named design strategy: determinacy.
> 5. phi_L is clamped is a stipulation indeed, but the stipulation is motivated by the scope of this study (we don't have enough time for that). Our more general proposal for the model is that theta_L would be learned as the generative scalar for predicates of unstable atomicity. However, this conjecture is not demonstrated by the architecture yet.
> 6. the word recognition would be stacked under Y, not under L. If such a word recognition network is stacked underneath, then it would unclamp Y, not L. The notebook should be fixed on this. This point should stay in the notebook and need not be mentioned in the outline.
> 7. for the last entry of 3.6, I remember that we had made the decision to report mode criteria and states the mass-based criteria as auxiliary for comparison with RSA.
>
> Besides the points mentioned above, the content are good.

The rest of Section 3 as applied at efa2ba3 is approved ("the content are good"; R2-52).

### 14.1 Blocks

- **F1. The earlier notebook (point 1).** Sites found: the outline's 3.2, "The earlier discrete-state
  notebook failed the construction's constraints (Gu, 2026b)." (deleted), and the entry "Gu, S.
  (2026b). *Scalar implicature as predictive coding (discrete state space)*" under *Project materials
  consulted* (deleted). With one Gu work left, "Gu, S. (2026a)" becomes "Gu, S. (2026)"; it is cited
  nowhere in the body. `main.ipynb` and `appendix_E.ipynb` contain no mention (searched 2026-09-28).
  The agent's own records (`agent/`, this file) keep their history. The rule is recorded in the
  agent's memory as a standing rule.
- **F2. Pointers use "§" (point 2).** Every pointer to a paper section, that is every section
  reference inside a parenthetical pointer, is written with the section symbol: "(see Section 3.4;
  …)" becomes "(see §3.4; …)", "(cf. Sections 1.2 and 1.4)" becomes "(cf. §§1.2 and 1.4)". 50 sites in
  Sections 0–6 (count of 2026-09-28). A reference that is part of a sentence ("Section 4.2, not
  Section 4.1, compares …"; 21 sites) is not a pointer; Q30 asks whether it changes too.
- **F3. "nbtc" (point 3).** The first pointer to a text cell of `main.ipynb` is in Section 0's
  question 2 (outline line 32). It declares the acronym: "(see §3.4; notebook text cell 3 of
  main.ipynb, hereafter nbtc 3, §§4 and 8.1)". Every later text-cell pointer is "nbtc N" ("nbtc 4,
  Part C"; "nbtc 3 §1"; "nbtc 4b"; "nbtc 5, Part A"). 66 text-cell references. Appendices of
  `main.ipynb` (27 references) and `appendix_E.ipynb` (3) are not text cells: Q31.
- **F4. 3.0's heading (point 4)** becomes "## 3.0 Design strategy: determinacy".
- **F5. The clamp (point 5).** 3.3's second bullet becomes: "The utterance clamps \(\varphi_L\), a
  stipulation motivated by the scope of this study. As a consequence the utterance-level error is zero
  (Eq. 8). The model's more general proposal is that, for predicates of unstable atomicity,
  \(\theta_L\) is learned as the generative scalar of the map from the lexical field to the word form
  (appendix A, Eqs. A2 and A4). The present architecture does not demonstrate this conjecture." ("The
  model" in its defined sense: the proposal, including what is underspecified.) The old motivation (a
  word-recognition model stacked beneath) is removed from the outline (point 6).
- **F6. Word recognition sits under \(y\) (point 6; notebook only).** `main.ipynb` text cell 3 §4
  item 1 says \(g_y\) "is out of scope" because the map "is the province of an auditory/word-recognition
  model" that "can be stacked beneath" the network. Corrected: \(g_y\) is this network's map, defined in
  Appendix A; a word-recognition model maps an auditory input to word forms, would be stacked beneath
  the \(y\) level, and would unclamp \(y\), not \(\varphi_L\). Proposed item 1:

  > 1. **$g_y$: lexical content to word form.** \
  >    $g_y$ maps the lexical field onto the word-form units of the $y$ level. A word-recognition
  >    model, mapping an auditory input to word forms, is out of scope: it would be stacked beneath the
  >    $y$ level, and stacking it would unclamp $y$, not $\varphi_L$. In the present phase $\varphi_L$
  >    is clamped by $y$ through the entry (Eqs. 5–6), so that
  >
  >    $$\varepsilon_y\equiv 0 \tag{8}$$
  >
  >    identically. Eq. (8) is therefore a *consequence* of the clamp on $\varphi_L$. Because
  >    $\varphi_L$ is clamped, the $y$ level takes no part in the variational dynamics at this phase.
  >    It is retained rather than deleted so that unclamping $\varphi_L$ later reopens the channel with
  >    no change to anything below $\varphi_L$; the definition of $g_y$, and what follows from it, are
  >    left to Appendix A.

  Two dependent sites: Appendix A, "unclamping \(\varphi_L\) sets it running by the same route that
  lets an auditory model stack beneath (§4)" becomes "unclamping \(\varphi_L\) sets it running (§4)";
  text cell 3 §9.2 caveat 4, "requires \(g_y\), which §4 declares out of scope", becomes "requires
  \(g_y\) (Appendix A)". `agent/decisions.md` A1's theoretical reason is corrected to match. Nothing in
  the outline.
- **F7. The read-outs (point 7): the record does not match, so nothing is changed yet.** What is on
  record (`agent/decisions.md` A16, finding of 2026-09-23; `thesis_outline/revisions.md` PP1–PP6):
  the user ruled that **both read-outs are reported, and the delta read-out is the better defined and
  the more congruous with the construction**. Recorded with it, as the agent's reading of that
  statement ("agent, from the user's statement"), is limit (a): "the criterion stays stated on q,
  because strengthening is a mass in the accounts compared with and the delta supplies no mass". The
  same block notes that "making the position criterion the headline of the constructive claim is a
  larger rewrite and was not undertaken … that is the user's call". There is no record of the mode
  criteria being made primary and the q criteria auxiliary. Q32.

### 14.2 Questions

- **Q30. Section references in running text** (21 sites, e.g. "Section 4.2, not Section 4.1,
  compares the architecture quantitatively with human data"). Pointers only, as F2 reads point 2, or
  every reference to a paper section?
- **Q31. Appendix pointers.** Proposed: "nb" for `main.ipynb`, declared with nbtc at the first pointer
  ("main.ipynb, hereafter nb, text cell 3, hereafter nbtc 3"), so appendices read "nb appendix B";
  `appendix_E.ipynb` keeps its file name, being a second notebook. Or another form?
- **Q32. The read-outs.** Your memory and the record differ. If the mode criteria are to be reported
  and the q criteria stated as auxiliary for comparison with RSA, that is a new ruling. It reverses A16's
  limit (a) and moves the headline of §§4.1.2, 4.1.4, 4.1.5, 5.1 and 6 from the q counts (three of five
  priors; 33 of 121 cells) to the mode counts (one of five; 13 of 121). Rule it now, and apply it to
  3.6 alone or to Sections 3–6 together?
- **Q33. The composition guide.** Points 2 and 3 are pointer rules. Add them to Entry 9 (the "§" form
  and the nbtc/nb form), so that they bind every later round?

### 14.3 The user's answers (2026-09-28), and the blocks as amended

> Q32: Point 7: I did rule that both readouts are reported. list as tasks to do for section 4 that the mode position criterion should be reported as headline. Then change the last entry in section 3 accordingly. This should cover all of Sections 3-6.
> Q30: yes, inside sentences too.
> Q31: declare it as nb appdx. X. Align subsequent pointers with this.
> Q33: yes.

- **F2, amended (Q30, R2-53).** Every reference to a paper section uses "§", in pointers and inside
  sentences alike: "Section 4.2, not Section 4.1, compares …" becomes "§4.2, not §4.1, compares …".
  All 71 sites in Sections 0–6 and the footnotes. Headings ("# 3. Proposed architecture") are not
  references and are unchanged.
- **F3, amended (Q31, R2-54).** Text cells: "nbtc N", declared at the first text-cell pointer (Section
  0, question 2: "notebook text cell 3 of main.ipynb, hereafter nbtc 3"). Appendices of `main.ipynb`:
  "nb appdx. X", declared at the first appendix pointer (Section 0, question 3: "main.ipynb appendix
  C, hereafter nb appdx. C"). Every later pointer follows the two forms ("nbtc 4, Part C"; "nb appdx.
  B, *Locality*"; "nb appdx. A, Eq. A5"). `appendix_E.ipynb` keeps its file name ("appendix_E.ipynb,
  E.2"), being a second notebook.
- **F7, resolved (Q32, R2-55).**
  - **Confirmed:** both read-outs are reported (A16's ruling of 2026-09-23 stands).
  - **New ruling:** the **mode position criterion is the headline** of the reported results, and the
    mass-based criteria on \(q\) are stated as auxiliary, for comparison with RSA. This supersedes
    A16's limit (a), "the criterion stays stated on q", which was the agent's reading and not the
    user's ruling. It covers Sections 3–6.
  - **Now, in Section 3:** 3.6's last entry becomes: "Results from both read-outs are reported. The
    mode position criterion, read off the delta read-out, is the headline criterion (§4.1.2); the
    mass-based criteria on \(q\) are stated as auxiliary, for comparison with RSA and other
    probabilistic accounts. Agreement between the read-outs does not make either result stronger, and
    disagreement does not make one a correction of the other."
  - **Tasks carried to the Section 4–6 rounds** (not applied now):
    - **T4-1, §4.1.2.** State the mode position criterion as the headline criterion and the \(q\)
      criteria (shift, position, and their conjunction) as auxiliary, for comparison with RSA. Order
      the section accordingly.
    - **T4-2, §4.1.4.** Lead with the mode position criterion across the five base world priors at
      \(\Lambda=512\), and with the delta-like row as the case where the baseline's peak lies inside
      the cell of *all* and the settled peak outside it (B12). Report the \(q\) results after it, as
      the comparison.
    - **T4-3, §4.1.5.** Lead with the mode position counts on the plane: \(\ell_0\) peaks inside the
      cell of *all* in 66 cells and the settled field peaks outside it in 9 of those (B12, Code Cell
      4); then the \(q\) counts. The floors of the mode position criterion come before those of the
      \(q\) criteria.
    - **T4-4, §4.1 generally.** Check every sentence that calls a \(q\) count "the conjunction" or
      "the verdict" without saying it is auxiliary; check the pointer in §1.1 (line 59), which names the
      two evaluation criteria and points to nbtc 4, Part C, the \(q\) criteria.
    - **T5-1, §5.1** (*What remains to be derived*, *Secondary motivation: consistent strengthening*),
      and **T5-2, §§5.5–5.7**. Restate what the architecture supplies with the mode position criterion
      as headline; keep shift as the conjecture tied to an alternatives level (B11).
    - **T6-1, §6** (items 3 and 4, and any count in the conclusion). Lead with the mode position
      result; give the \(q\) counts as the comparison.
    - **T-rec.** `agent/decisions.md` A16 gains a dated finding recording R2-55, and B12's "constructive
      claim leads with the position criterion" is read as the mode position criterion from now on.
      The notebooks take no position (B10) and are not changed by this.
- **CG7, the composition guide (Q33, R2-56).** Entry 9 gains two paragraphs (a rewrite of a standard
  file, so a checkpoint first, `agent/agent.md` §4.1):

  > **Section references use the section symbol** (the user's rule, 2026-09-28). Every reference to a
  > section of the paper, in a pointer or inside a sentence, is written with "§": *(see §3.4)*,
  > *(cf. §§1.2 and 1.4)*, "§4.2, not §4.1, compares …". Headings are not references.
  >
  > **Notebook pointers use two declared acronyms** (the user's rule, 2026-09-28). The first pointer to a
  > text cell of `main.ipynb` declares *nbtc* ("notebook text cell 3 of main.ipynb, hereafter nbtc 3"),
  > and the first pointer to one of its appendices declares *nb appdx.* ("main.ipynb appendix C,
  > hereafter nb appdx. C"). Every later pointer uses them: *(nbtc 4, Part C)*, *(nb appdx. B,
  > Locality)*. `appendix_E.ipynb` is named by its file name.

  The pointer forms in Entry 9's first paragraph are updated to match: *(see §x; nbtc x)*, *(cf.
  §x)*, *(§x)*.

**Status.** §14 is fully specified: F1, F2 (amended), F3 (amended), F4, F5, F6, F7's 3.6 entry and
T-rec, and CG7 await the user's word; T4-1 to T6-1 are carried to their rounds.

### 14.4 Application log (2026-09-28)

Applied at the user's word ("apply and commit"). Checkpoint: **24b245f** (§14 specified and committed
first; the composition guide's rewrite is a high-risk change under `agent/agent.md` §4.1).

- **F1.** The 3.2 sentence citing the earlier notebook and its *Project materials consulted* entry are
  deleted; "Gu, S. (2026a)" is now "Gu, S. (2026)". No "2026b" and no "discrete-state" remain in the
  outline.
- **F4.** "## 3.0 Design strategy: determinacy".
- **F5.** 3.3's clamp bullet as specified; the pointer to nbtc 3 §4, item 1 is kept on the clamp.
- **F7.** 3.6's last entry as specified. Tasks T4-1 to T6-1 stay open for their rounds.
- **F3.** Declarations at Section 0's questions 2 and 3; 65 later text-cell references now "nbtc N",
  27 later appendix references "nb appdx. X". "Appendix E" (the second notebook) and Bogacz's own
  "Appendix A" (§2.3) are untouched. Checked: no "text cell" or "appendix A–G" of `main.ipynb` remains
  outside the two declarations.
- **F2.** Every section reference in Sections 0–6 and the footnotes uses "§" or "§§" (71 sites);
  headings, the outline's word-allocation table and the reference list's scope note are metadata,
  not paper prose, and are unchanged. Checked: the only "Section" + number left is the heading "## 1.8
  Section 1 synthesis".
- **F6.** `main.ipynb` text cell 3 §4 item 1, §9.2 caveat 4 and Appendix A corrected as specified
  (markdown only; no re-execution). `agent/decisions.md` A1 gains the dated correction.
- **T-rec.** `agent/decisions.md` A16 gains R2-55.
- **CG7.** `agent/composition guide.md` Entry 9: pointer forms updated, two paragraphs added, and the
  checklist line extended.

### 14.5 No citation of Gu (2026-09-28)

> There should not be any citation of Gu at all.

**R2-57.** No work by Gu is cited anywhere in the paper. The last one, "Gu, S. (2026). *Another way to
wonky worlds? …* [Unpublished presentation slides]", was the only entry under *Project materials
consulted*, so the entry and the now-empty heading are removed. Nothing in the body cited it.
`main.ipynb` and `appendix_E.ipynb` contain no citation of Gu (searched 2026-09-28). Applied directly
at the user's instruction.


## 15. Review round S3R: an external review of Section 3 (2026-09-29)

On 2026-09-29 the user pasted another agent's review of Section 3 as applied at c02c905: ten points,
five smaller qualifications in a table, and one structural suggestion. Before advising, the agent
checked each point against the sources:

- `main.ipynb`: text cell 3's preamble and §§1, 3, 7 and 8; appendices A, B, C and D;
- `appendix_E.ipynb`: E.0–E.3;
- Bogacz's §2.5 and Eq. (25) (`agent/Bogacz_2017_Free_Energy_Tutorial.md`, from line 239).

The blocks below are prefixed **S3R** and numbered by the review's points; S3R11 covers the table and
S3R12 the structural suggestion. Line numbers cite the outline at c02c905. *Specified; nothing
applied.*

**Status at a glance.**

| Block | Point | Agent's check | Consequence for earlier rulings |
|---|---|---|---|
| S3R1 | 1, Gaussianity does not force the world coordinate | **Correct** | reverses R2-46's "forced"; row 3–4 of 13.2 |
| S3R2 | 2, the two priors are over different domains | **Correct** | amends the wording applied under R2-51 |
| S3R3 | 3, \(\mu_u\neq0\) is not forced, and is not the full condition | **Correct** | row 19 of 13.2: F becomes S |
| S3R4 | 4, the literal-listener limit at line 306 | **Correct** (the notebook is already right) | none |
| S3R5 | 5, zero utterance error needs the decoder too | **Correct** (appendix A already says so) | row 10 of 13.2 |
| S3R6 | 6, endpoints: coordinate, resolution, representability | **Correct** | row 34 of 13.2 |
| S3R7 | 7, the relay's locality | **Correct, and more serious than stated** | row 30 of 13.2; appendix_E's central claim |
| S3R8 | 8, three scopes of convergence | **Correct** | none |
| S3R9 | 9, determinacy of the target versus of learning | **Correct** | none |
| S3R10 | 10, the peak needs a selection operation | **Correct** | refines the motivation of R2-55; the headline stands |
| S3R11 | the table, five items | **Correct**, all five | the free-matrix wording of R2-44 |
| S3R12 | structure: state the objective | **Agreed** in part | none |

### S3R1. Section 3.1–3.2: Gaussianity is over field amplitudes, not over the world scale (point 1)

**Check.** The construction's Gaussian densities are over the network's state variables:
- the field amplitudes \(\varphi_S\in\mathbb R^K\);
- the utility coordinates \(\varphi_u\in\mathbb R^m\).

Their residuals are the three terms of Eq. (13). The proportion \(s\), or \(\zeta\), only labels the
components of \(\varphi_S\). The outline already says so at line 303 ("\(s\) appears only as a
unit's label"), and footnote `[^gauss]` rests on it ("the world quantity is not a state").
Gaussianity therefore forces real-valued *amplitudes*. It does not constrain the *domain* that
indexes them, which could be \([0,1]\), a set with its endpoints, or a finite set of categories.

A further fact: the grid truncates \(\zeta\) at \(\pm Z\) in any case (nbtc 3 §1), so the
implementation never uses an unbounded coordinate.

**The agent's error.** The agent's framing of Q25 in §13.4 ("An unbounded coordinate is forced (row
3)") was wrong. The ruling R2-46 was made on that framing, and the notebook's matching fix
(S3-11, text cell 3 §1: "That the state needs an unbounded coordinate is forced by the construction,
whose Gaussian machinery lives on \(\mathbb R\)") carries the same error. The fault is the agent's,
not the user's.

**What is forced and what is stipulated, corrected.**
- Forced: the state variables are real-valued.
- Stipulated: the world scale is continuous.
- Stipulated: its coordinate is logit.

The second stipulation gains the motivation the outline currently disclaims (line 299: "it is not
why the representation was chosen"). Quantifiers and gradable adjectives both organize meaning over
scales (§1.7), so one continuous representation serves both, and a counted predicate's \(n+1\)
proportions are points of it.

**Change, 3.1.** Forced commitment 3 becomes: "The generative densities are Gaussian, so the
network's state variables, the field amplitudes and the utility coordinates, are real-valued
(§3.2). Gaussianity constrains the values these variables take, not the domain that labels the
field's components." Stipulated commitment 4 gains "a continuous world scale and" before "the
log-odds coordinate".

**Change, 3.2, first bullet** (line 299), replaced: "The construction's Gaussian densities are over
the network's state variables, the field amplitudes \(\varphi_S\in\mathbb R^K\) and the utility
coordinates \(\varphi_u\in\mathbb R^m\) (nbtc 3 §5, Eq. 13), and that these are real-valued is
forced. The world scale is not a state variable: the proportion \(s\) labels the field's components,
and the construction does not constrain the domain of those labels. That the scale is continuous is
therefore stipulated. It is motivated by §1.7: quantifiers and gradable adjectives both organize
meaning over scales, so one continuous representation serves both, and a counted predicate's
\(n+1\) proportions are points of it (nb appdx. A)."

**Change, 3.2, third bullet** (line 301), replaced: "The coordinate on the scale is stipulated as
well: this paper carries it in log-odds, \(\zeta=\operatorname{logit}(s)\) (nbtc 3 §1, Eq. 1). Its
unbounded range is not required by the construction, and the grid truncates it at \(\pm Z\) in any
case (see below)." The rest of the bullet stands as applied, from "The choice matters" to "not to the
scale", subject to Q35.

**Footnote `[^neglight]`**, re-anchored to the default base world prior's bullet (S3R2), since the
logit sentence no longer claims to repair a Gaussian's range: "Bogacz keeps a Gaussian over light
intensity although it admits negative values, for simplicity (cf. Bogacz, 2017, §2). The one
Gaussian over the world coordinate here is the default base world prior, which in \(\zeta\) puts no
mass outside the scale."

**Notebook (task S3R-NB1).**
- Text cell 3 §1's sentence of S3-11 is corrected to the three-way split above.
- Preamble item 2 ("The world state is continuous, \(s\in(0,1)\)") gains "stipulated".
- §1's closing "All Gaussian machinery henceforth lives in \(\zeta\)" becomes "The quadrature, the
  grid and the default base world prior live in \(\zeta\)".
- `agent/decisions.md` I6 gains a dated finding.

### S3R2. Section 3.2: the two priors are over different domains (point 2)

**Check.** Line 307 calls the Gaussian centred on \(g_S(\varphi_u)\) the situation field's "prior
in the generative model", under the heading "The Bayesian prior over the world state". That Gaussian
is a distribution over *field configurations*, not over world states. \(p_0\), by contrast, is a
distribution over the world coordinate. It remains a density when its log enters \(g_L\) as a
constant; line 310's "because it is not the density of any state" should say "of any state
variable". The review adds two qualifications, and both hold.
- **Finiteness.** \(\ell_0\) must be finite at every grid node, so \(p_0\) must be positive on the
  represented grid.
- **The default's motivation.** Text cell 3 §3 item 4 motivates the default \(\mathcal N(0,1)\) as
  "consistent with that assumption" (the construction's Gaussian assumption). That assumption is
  about the latent fields, a different object, so the motivation fails.

**Change, 3.2, line 307**, replaced: "The situation field \(\varphi_S\) carries the network's
log-weights over world states; it is a variational quantity that settles jointly with \(\varphi_u\).
The generative model's prior at the situation level is the Gaussian centred on the utility level's
prediction \(g_S(\varphi_u)\) (nbtc 3 §4, Eqs. 7 and 11): a distribution over field configurations,
not over world states. \(\ell_0\) enters the prediction of the lexical level, not this prior."

**Change, 3.2, line 310**, replaced: "The construction's Gaussian assumption concerns the latent
fields: the residuals of the three levels are Gaussian (nbtc 3 §5, Eq. 13). \(p_0\) is a
distribution over the world coordinate, not over any state variable, and it enters as the constant
of \(g_L\); the derivation therefore survives a non-Gaussian \(p_0\), and in the evaluation \(p_0\)
is not Gaussian (§4.1.4). One requirement remains: \(\ell_0\) must be finite at every grid node, so
\(p_0\) must be positive on the represented grid. Where no elicited \(p_0\) is supplied, the default
is \(\mathcal N(0,1)\) in \(\zeta\), a stipulation [motivation per Q36] (nbtc 3 §3, item 4). The
construction's Gaussian assumption does not motivate it, since that assumption concerns a different
object.[^gauss][^neglight]"

`[^gauss]` changes "the world quantity is not a state (see above)" to "the world quantity is not a
state variable (see above)".

**Notebook (task S3R-NB2).** In text cell 3 §3 item 4, the sentences "The default is Gaussian
because the framework represents states with Gaussians … a Gaussian is the default consistent with
that assumption" are replaced by the motivation Q36 settles and the positivity requirement.

### S3R3. Section 3.3: the coupling condition, stipulated (point 3)

**Check.**
- *Appendix B states the stronger condition.* Its paragraph "The standing requirement, stated
  exactly" requires \(\langle\mu_u,\sum_yc_y\rangle\neq0\). A nonzero \(\mu_u\) orthogonal to
  \(\sum_yc_y\) violates it, and the coupling is reachable by varying \(n\) or \(\ell_0\) alone.
- *Where the coupling vanishes, \(\theta_u=0\) varies in kind.* It is a maximizer, a minimizer or a
  point of a constant \(\tilde{\mathcal F}\), depending on the linear coefficient (appendix B, same
  paragraph). "Unidentifiable" describes only the case \(\mu_u=0\).
- *The attribution to Bogacz is too strong.* His Eq. (25), \(\partial F/\partial\theta=\varepsilon_u\phi\),
  is defined at \(v_p=0\). What fails there is a finite joint optimum of his linear example
  (\(\theta^\ast=u/v_p\)), not the construction.

The outline's "forced by the construction" (line 323) and the notebook's "by construction" (text
cell 3 §3 item 5) both overstate.

**Change, 3.3, line 323**, replaced: "The learning optimum this paper reports is established for
configurations whose coupling \(\langle\mu_u,\sum_yc_y\rangle\) is nonzero (nb appdx. B). This
implies \(\mu_u\neq0\), but is stronger: a nonzero \(\mu_u\) orthogonal to \(\sum_yc_y\) violates it,
and varying \(n\) or \(\ell_0\) alone can reach that case. Where the coupling vanishes, the flow from
\(\theta_u(0)=0\) does not move. \(\theta_u=0\) is then a maximum, a minimum or a point of a constant
objective, depending on the remaining coefficient (nb appdx. B). The restriction is stipulated, not
forced by the construction. Bogacz's learning rule remains defined at \(v_p=0\); what fails there is
a finite optimum of his linear example (cf. Bogacz, 2017, §2.5, Eq. 25; nb appdx. B). The value
\(\mu_u=\mathbf 1\) is stipulated.[^muu]"

**Notebook (task S3R-NB3).**
- Text cell 3 §3 item 5: "a standing requirement by construction" becomes "a standing requirement
  of this implementation". "cf. the corresponding failure of Bogacz Eq. 25 at \(v_p=0\)" becomes
  "cf. Bogacz's linear example, whose optimum \(\theta^\ast=u/v_p\) does not exist at \(v_p=0\)".
- Appendix B, "This is **not** a departure from Bogacz": "\(v_p\neq0\) is an unstated premise of his
  construction" becomes "… an unstated premise of his worked example's finite optimum".

### S3R4. Section 3.2: the literal-listener limit at line 306 (point 4)

**Check.** At \(\theta_u=0\) and unit variances, \(\varphi_S^\ast=\tfrac12(\ell_0-\varphi_L)\), the
tempered control. The literal listener needs \(\sigma_S\to\infty\) as well. Line 306 ("when the
utility prediction is removed") contradicts line 308 and text cell 3 §7, which state the limit
correctly.

**Change, line 306.** The clause "and because the network reaches the literal-listener field when the
utility prediction is removed (nbtc 3 §4, item 2; nb appdx. D §5)" becomes "and because the network
reaches the literal-listener field when the utility level is disconnected and the situation level's
own error term is removed, \(\theta_u=0\) and \(\sigma_S\to\infty\); disconnecting the utility level
alone gives the tempered control, \(\tfrac12(\ell_0-\varphi_L)\) (nbtc 3 §7; nb appdx. D §5)".

### S3R5. Section 3.3: zero utterance error needs the decoder too (point 5)

**Check.** Appendix A: "an \(A\) exists for which \(g_y\) returns the observed word form exactly at
each clamp. Under it Eq. (8) is a *consequence*". The zero error therefore follows from the clamp
*together with* the calibrated decoder \(A\). Appendix A also keeps \(\theta_L\)'s two roles apart,
as the decoder's gain and as the threshold that builds \(\chi_y\) (*\(\theta_L\) enters twice*).
Eq. (A4) is the partial through the gain alone.

**Change, 3.3, line 319.** "As a consequence the utterance-level error is zero (Eq. 8)" becomes: "A
fixed decoder \(A\) can be chosen so that the word form it predicts equals the observed one at each
clamp; the utterance-level error is then zero (Eq. 8), a consequence of the clamp together with that
decoder (nb appdx. A, Eq. A2)." After "…the map from the lexical field to the word form (nb appdx. A,
Eqs. A2 and A4)", insert: "\(\theta_L\) enters that map twice, as the decoder's gain and as the
threshold that builds \(\chi_y\), and Eq. (A4) is the gradient through the gain alone. It would not
by itself show the boundary being learned."

**Change, line 320.** "As \(\varphi_L\) is clamped, the gradient that would learn the lexical
threshold vanishes (nb appdx. A, Eq. A4)" becomes "Since the error factor of that gradient is zero,
the gradient vanishes (nb appdx. A, Eq. A4)".

**Row 10 of 13.2:** C (of 9 and the decoder).

**Notebook (task S3R-NB4).** In appendix A, "**\(\theta_L\) is therefore fixed because \(\varphi_L\)
is clamped, not by stipulation**" becomes "… because \(\varphi_L\) is clamped and \(A\) is
calibrated to the clamps, not by stipulation".

### S3R6. Section 3.3: endpoints — coordinate, resolution, representability (point 6)

**Check.** Two facts are fused in line 321.
- Exact 0 and 1 have no logit coordinate, whatever \(n\) is.
- At finite \(n\), the stipulated threshold makes each endpoint's region the cell of width
  \(1/(2n)\), within which the architecture does not distinguish the endpoint from nearby
  proportions.

The count set \(k/n\) includes 0 and 1, so the endpoint is *in* the region, not excluded from it.
"Unrepresentable" overstates what the architecture shows. The step to natural language, or to human
representation, needs a further hypothesis: that the architecture's resolution is the language
user's. Appendix A, in the user's voice, flags it as a prediction the reader may judge. The
uniqueness of \(\theta_L=\log(2n-1)\) holds given three conditions: equally spaced counts, cells of
nearest neighbours measured in \(s\), and the region's boundary at the cell boundary.

**Change, line 320.** "That property fixes the function uniquely:" becomes "Given equally spaced
counts \(s_k=k/n\) and cells of nearest neighbours measured in \(s\), that property fixes the function
uniquely:".

**Change, line 321**, replaced: "Two facts about the endpoints are kept apart. Exact 0 and exact 1
have no logit coordinate, whatever \(n\) is (nb appdx. A). Separately, at finite \(n\), the region
*no* leaves open is the cell of the count 0, of width \(1/(2n)\), and the architecture does not
distinguish exact 0 from the rest of that cell; *all* is alike at the other end. This
indistinguishability is a consequence of the stipulation, not a stipulation. That natural language
cannot represent exact zero would need a further hypothesis, that the architecture's resolution
limit is the language user's; this paper states it as a conjecture of the model and does not test it
(nb appdx. A). In the present implementation the two ends are symmetric, because one \(\theta_L\)
fixes both; the symmetry need not survive an alternatives level that fixes them separately (§5.2)."

**Row 34 of 13.2:** "Exact 0 and 1 not distinguished from their endpoint cells", C (of 31). The
missing coordinate is C (of 4).

**Notebook (task S3R-NB5; Q38).** Appendix A's "this design predicts that **exact zero is
unrepresentable** by natural language" is in the user's voice. The agent proposes no edit there
without the user's word.

### S3R7. Section 3.4: the relay's locality (point 7) — more serious than the review states

**Check.** The review says the relay's update, \(\tau_\theta\dot\theta_u=\sum_kw_k\varepsilon_{S,k}r_k\)
(Eq. E4), pools products across \(K\) relay/error pairs, and that "one projection" states an
interpretation without a mechanism. The agent confirms this, and appendix B's own criterion makes
it sharper.

1. **Appendix B's defence at \(m=1\) rests on a pooled signal arriving at one site.** "It licenses
   pooling across the \(K\) terminals of *one* projection, and it does so because Eq. (19) already
   obliges \(\langle\varepsilon_S,b\rangle\) to exist as one signal at one site. Nothing obliges the
   sum over \(j\) to exist anywhere" (appendix B, *What fails at \(m>1\)*). At \(m=1\) that site is
   the one utility unit: it holds \(\varphi_u\) and receives \(\langle\varepsilon_S,b\rangle\), so
   both factors of Eq. (20) are there.
2. **At the relay, no unit receives \(\langle\varepsilon_S,r\rangle\).**
   - The ascending path (Eq. E3) delivers \(\langle b_j,\varepsilon_S\rangle\) to each utility unit
     \(j\).
   - Eq. (E4) needs \(\langle\varepsilon_S,r\rangle=\sum_j\varphi_{u,j}\langle b_j,\varepsilon_S\rangle\)
     (Eq. E4a).
   - That is Eq. (B4)'s sum over \(j\), unchanged.

   E.2's "Eq. (E3) obliges the pooled signals to exist for inference; Eq. (E4) reads one of them at
   one synapse" is therefore not so: Eq. (E4) reads none of them.
3. **The relay projection is not one neuron's.**
   - Appendix B's "one projection" at \(m=1\) is one presynaptic unit's axon with terminal profile
     \(b\).
   - The \(r\to\varepsilon_S\) projection runs from \(K\) relay units to \(K\) error units.
   - A gain shared across those \(K\) synapses is shared across synapses on different neurons, which
     is appendix B's own definition of weight sharing ("reads products formed at synapses on several
     different neurons").
4. **What the relay does achieve.** It forms the prediction \(B\varphi_u\) in dendrites, so the
   *forward* \(m\)-fold sum is local computation. Its fixed-point and equilibrium results stand
   (E.1, E.3).

**Consequence.** The outline's line 345 says "Appendix E's relay forms that sum in one neuron's
dendrite". "That sum" is the sum of \(m\) Hebbian products; the relay forms a different sum, of \(m\)
weighted activities. The claim that the shared gain's update is local at \(m>1\) is open. It holds
only under a mechanism that delivers \(\langle\varepsilon_S,r\rangle\) to one plastic site, which
neither notebook specifies. Appendix_E's "local at every \(m\)" and "The relay makes the architecture
local" are affected, and so are:
- appendix A's suggestion that a relay would make Eq. (A4) local (decision A17);
- memory `relay-node-locality`.

**Change, 3.4, line 345**, from "At \(m>1\) the scalar's gradient…" to the end of the bullet: "At
\(m>1\) the scalar's gradient is a sum of \(m\) Hebbian products formed at \(m\) synapses, which no
synapse can read (nb appdx. B, Eq. B4). Appendix E's relay forms the prediction \(B\varphi_u\) in
the dendrites of \(K\) relay units, so the forward sum becomes local computation
(appendix_E.ipynb, E.1). It does not make the gain's update local. That update is
\(\langle\varepsilon_S,r\rangle\), a sum over the \(K\) relay synapses, and no unit receives it: the
ascending path delivers \(\langle b_j,\varepsilon_S\rangle\) to each utility unit, and the update is
Eq. (B4)'s sum over \(j\) again (E.1, Eq. E4a). Appendix B's defence at \(m=1\) does not carry over,
since it rests on the pooled error arriving at the one presynaptic unit. Locality of the shared gain
at \(m>1\) is therefore conditional on a mechanism that delivers \(\langle\varepsilon_S,r\rangle\) to
one plastic site, which this paper does not specify. The relay must also be fast (E.1). It remains
the one circuit-level proposal this paper makes, with that condition attached.[^relay]"

The 3.1 forced commitment 2 is unaffected as a commitment. The architecture's compliance with it at
\(m=2\) is what becomes conditional, and 3.1 gains: "At \(m=2\), compliance of the one plastic
parameter's update is conditional (§3.4)."

**Row 30 of 13.2:** "Relay at \(m>1\): forward sum local; gain update conditional", C (of 18, 29);
open in part.

**Notebook (task S3R-NB6, large; Q39).**
- appendix_E E.0 ("resolves the violation"; "What is left in the rule is pooling across the \(K\)
  terminals of one projection").
- E.1 under Eq. (E4) ("This is a product of pre- and post-synaptic activity, and \(m\) does not appear
  in it"; "Only the right side is nonlocal").
- E.2 ("The obvious objection…"; "Eq. (E4) reads one of them at one synapse"; "The relay makes the
  architecture local").
- E.3's Revised and Reinforced tables.
- Appendix B's last sentence of *What fails at \(m>1\)*.
- Appendix A's relay suggestion under Eq. (A4).
- `agent/decisions.md` A12, A17.
- Memory `relay-node-locality`.

None of this moves a number.

### S3R8. Section 3.4: three scopes of convergence (point 8)

**Check.** All three hold.
- **Ascent needs instantaneous errors.** While the error units lag their residuals, the state units'
  motion is not the gradient (text cell 3 §8.2(i): "\(\dot x\) is then not the gradient").
- **The damping bound does not secure monotonicity.** Line 337's "secures monotonic ascent" conflicts
  with line 338 and with the notebook's "a precondition of the *monotone* rise … and not
  convergence" (preamble item 7). The bound makes every mode non-oscillatory, which is necessary and
  not sufficient (§8.2(iii)).
- **The relay's dynamics are covered only in part.** Eq. (E5) is a subsystem, "not a theorem about
  the network with a lagging relay". At \(\tau_r=\tau_\varepsilon\), \(\mathcal F\) decreases under
  *no* and *all* (E.1).

**Changes, 3.4.**
- Line 332: "state units ascend \(\mathcal F\)" becomes "state units follow the ascent dynamics of
  \(\mathcal F\), which are its gradient only in the limit of instantaneous errors (nbtc 3 §8.2(i))".
- 3.1 forced commitment 1: "State units ascend \(\mathcal F\)" becomes "State units follow the ascent
  dynamics of \(\mathcal F\)".
- Line 337: "and secures monotonic ascent under the implemented initial conditions, not convergence by
  itself" becomes "and makes every mode non-oscillatory: a precondition of monotonic ascent under the
  implemented start, not a guarantee of it, and not needed for convergence".
- New bullet after line 338: "These results concern the network without the relay. With the relay at
  equilibrium, \(r=B\varphi_u\), the objective, its Hessian and its fixed point are unchanged
  (appendix_E.ipynb, E.1, E.3). With the relay lagging, only a subsystem's stability is analysed, at
  the \(\theta_u\) tested; at \(\tau_r=\tau_\varepsilon\), \(\mathcal F\) does not decrease under
  *some* but does under *no* and *all* (E.1). A shared fixed point does not establish a shared
  transient."

### S3R9. Section 3.0: determinacy of the target versus of learning (point 9)

**Check.**
- **The target.** \(\theta_u^\ast\) is the unique maximizer of \(\tilde{\mathcal F}\) wherever the
  coupling is nonzero. Eq. (B2) has one root of each sign, one a maximum and one a minimum, and
  \(\tilde{\mathcal F}\) has the same limit at \(\pm\infty\), so the maximum is global. The
  *reporting target* is therefore fixed by the configuration.
- **Reaching it.** That learning reaches \(\theta_u^\ast\) depends on three things:
  - the start \(\theta_u(0)=0\), which lies on the maximizer's rising side (appendix B: a start of
    \(+1\) "runs away to \(-\infty\)");
  - equilibration between updates;
  - the exposure ensemble.

  \(\mathcal F\) is not jointly concave in \((\theta_u,\varphi_u)\) (§8.5).
- **Choice 2's wording.** "concavity yields a unique fixed point and closed-form solution" is loose.
  Uniqueness follows from a strictly concave, coercive quadratic, and the closed form from its linear
  stationarity equations.

**Changes, 3.0.**
- Bullet 1: "…makes its predictions determinate from the configuration rather than from
  initialization, integration path, learning history, or an arbitrary stopping time" becomes "…gives
  its predictions a determinate reporting target: a value the configuration fixes, rather than one
  set by initialization, integration path, or an arbitrary stopping time. That learning reaches this
  target is conditional on the learning protocol: the start \(\theta_u(0)=0\), the exposure ensemble,
  and equilibration of the fast subsystem between updates (§3.4; nb appdx. B)."
- Choice 1: "Linear-Gaussian mappings make \(\mathcal F\), at fixed \(\theta_u\), a strictly concave
  and coercive quadratic in the state. It therefore has a unique maximizer, which solving its linear
  stationarity equations gives in closed form (nbtc 3 §§6, 8.1)."
- Choice 2: "A field-valued situation level keeps the mappings affine, which choice 1 requires
  (nbtc 3 §§1, 8.1)."
- Choice 3 gains: "\(\mathcal F\) is not jointly concave in \((\theta_u,\varphi_u)\), and from other
  starts the flow need not reach \(\theta_u^\ast\) (nb appdx. B)."

### S3R10. Section 3.6: the peak needs a selection operation (point 10)

**Check.** The review names three operations:
- retaining the settled field;
- finding its peak (argmax);
- exponentiating and normalizing it into \(q\).

Only the first is the settled activity itself. Line 359 already says the peak "is not local in
general", but line 363 then motivates the delta read-out by its avoiding "a global normalization
that the network never performs". The mode criterion needs a selection the network does not perform
either. Two further points hold:
- Elementwise exponentiation is local; only the normalization is not (line 361 lumps them).
- The single-maximum audit covers *some* only ("reports whether, under *some*, that node can be
  found", appendix A). Line 359's "every reported configuration" overstates it.

The peaks agree only when \(q\) is a density in \(\zeta\) under the grid's measure. As a density in
\(s\), its mode moves by the logit map's Jacobian.

R2-55's ruling (the mode position criterion is the headline) is unaffected. What changes is its
motivation: an evaluation by the peak, with the outstanding operation stated, and two real
asymmetries with \(q\).

**Changes, 3.6.**
- Line 359, replaced: "One scalar can be read off the settled field without normalization: the
  position of its peak, the node where \(\varphi_S^\ast\) is largest. Reading it requires a selection
  operation, an argmax over the grid, which the network does not implement. Where the field has a
  single local maximum, comparing neighbours suffices. Under *some*, every configuration the audit
  covered has one (measured, not shown; nb appdx. A), but a network comparing neighbours would still
  need lateral access it does not have (§5.6)."
- Line 361, last sentence: "It requires exponentiation at every node, which is local, and a
  normalization across the grid, which is not; neither is part of the architecture's dynamics."
- Line 362: "Both read-outs share the same mode, taking \(q\) as a density in \(\zeta\) under the
  grid's measure, because exponentiation and normalization preserve the position of the maximum; as
  a density in \(s\), \(q\)'s mode would move by the logit map's Jacobian. They differ in their
  sensitivity to tempering: halving \(\varphi_S\) changes normalized masses but not the mode."
- Line 363, replaced: "The delta read-out is the object the dynamics settle to. The headline
  criterion evaluates it by its peak, which needs a selection operation the network does not
  implement, as \(q\) needs a normalization it does not implement. The two outstanding operations
  differ in reach. Under a single local maximum, the peak can be found by comparing neighbours,
  whereas normalization always needs a sum over the whole grid; and the peak is invariant to
  tempering, where masses are not. On these grounds this paper takes the peak as the better-motivated
  evaluation of the architecture's settled state."

### S3R11. The table: five smaller qualifications

**(a) Line 303, the scalar alternative.** Text cell 3 §1 examines one alternative, a single node for
\(\zeta\) with a step-shaped log-likelihood. It does not show that every scalar encoding of a region
loses concavity. Change: "An entry is a region of the scale. The single-unit alternative examined in
nbtc 3 §1 takes the region in through a step-shaped log-likelihood, which leaves \(\mathcal F\)
non-concave, with two maxima wherever the excluded region holds the base world prior's peak; other
scalar encodings are not examined."

**(b) Line 340, the entry's shape.** At fixed \(\theta_u\), the lexical field does not enter the
Hessian. Through learning it does enter: \(\varphi_L\) fixes \(c_y\), and so \(\theta_u^\ast\), the
conditioning and the required timescales. Change: "At fixed \(\theta_u\), the lexical field does not
enter the Hessian, so convergence does not depend on the entry's shape (nbtc 3 §8.1). Through
learning it does: the entries fix each \(c_y\), hence \(\theta_u^\ast\), and with it the conditioning
and the timescales required (nb appdx. B, Eq. B2)."

**(c) Line 344, the inventory.** "For any entry" is the model's stipulation. The evaluation's ensemble
does not meet it for *all*, and appendix D §1 already says so: "The evaluation's ensemble instantiates
the stipulation for *some* and *no* only … Appendix F's ensembles … meet the stipulation in full".
Change (recommended, Q40): keep the stipulation and state the departure. "The quantifier inventory
contains *some* and *no* as such a pair; *all* is an unpaired member" becomes "The evaluation's
quantifier ensemble meets the stipulation for *some* and *no*, each the other's kernel, and not for
*all*, whose kernel, the O corner, is left out (nb appdx. D §1); nb appdx. F's ensembles meet it in
full."

**(d) Line 345, the free matrix.** The substitution \((M,\varphi_u)\mapsto(MC^{-1},C\varphi_u)\)
preserves predictions but lowers the prior cost, so it raises \(\tilde{\mathcal F}\) strictly. That
is not a symmetry of the objective, so the right word is not "unidentified": \(\tilde{\mathcal F}\)
has **no maximizer** in \(M\), and learning drives the weights off to infinity. Appendix B states the
exception: "unless every settled \(\varphi_u\) lies on \(\mu_u\)'s ray". Change: "a free matrix,
though local, is not identified, since \(\mu_u\) anchors only one of its \(m\) directions" becomes "a
free matrix, though local, has no maximizer: \(\mu_u\) anchors only one of its \(m\) directions, and
unless every settled \(\varphi_u\) lies on \(\mu_u\)'s ray, learning drives its weights off to
infinity".

**Notebook (task S3R-NB7).**
- Appendix B's heading "A free matrix is local, but not identified" becomes "A free matrix is local,
  but has no maximizer".
- E.1's "a single projection and identifiability" becomes "a single projection and a maximizer".
- Memory `matrix-theta-u` and decisions A4 follow.
- Appendix B's two pointers "(Appendix D §2)" for the inventory stipulation become "(Appendix D §1)",
  where the stipulation stands; §2 is "As sets, \(E\) and \(T\) are symmetric".
- R2-44's wording is superseded in this respect.

**(e) Lines 349–352, the basis.** Appendix C's statement: "Within bases whose columns have definite
parity, \(m\ge2\) is forced exactly when the inventory contains two pairs whose differences have
**opposite parity**, and with symmetric thresholds that requires three utterances". Line 352's
"definite-parity bases containing three utterances at one level" garbles it. Line 351 says "width"
controls movement between central and extreme interpretations; how far that movement goes depends on
the coefficient and the rest of the field. Changes:
- Line 351: "The even basis vector raises both tails relative to the centre. It is the width
  coordinate; how far it moves normalized variance, or the preference between central and extreme
  interpretations, depends on its coefficient and on the rest of the field (nbtc 5, Part A)."
- Line 352: "Appendix C's result is narrower than a necessity claim. Within bases whose columns have
  definite parity, on a grid symmetric about \(\zeta=0\), \(m\ge2\) is forced exactly when the
  inventory contains two pairs of entries whose differences have opposite parity; with symmetric
  thresholds that takes three utterances, as here (nb appdx. C). It does not show that every
  separating architecture requires \(m=2\)."

### S3R12. Structure: state the objective (structural suggestion)

**Check.** Section 3 never writes \(\mathcal F\), although 3.0 and 3.4 rest on its form. The review's
formula matches text cell 3 Eq. (13) at unit variances, with the utterance term zero at the clamp:
\(r_L=\varphi_S-(\ell_0-\varphi_L)\), \(r_S=\varphi_S-\theta_uB\varphi_u\), \(r_u=\varphi_u-\mu_u\).
Both conditions on \(B\) hold in the notebook:
- \(B^{\mathsf T}WB=I\): the columns are orthonormalized under the quadrature inner product (text
  cell 3 §1). The scalar form of Eqs. (B1)–(B2) rests on it (appendix A).
- \(B^{\mathsf T}W\mathbf 1=0\): appendix D. It makes \(c_y\) blind to the field's constant
  component, which is line 328's "invariant to the constant component".

The review's reordering (representational commitments → objective → fixed-parameter result →
learning conditions → implementation limits → read-outs) matches the present order except that 3.5
follows 3.4.

**Change (recommended, Q41).** The last bullet of 3.3 (lines 324–328) is replaced by two bullets:

- "At the stipulated unit variances, with the utterance level's zero term dropped, the objective is
  \[
  \mathcal F=-\tfrac12\lVert\varphi_S-(\ell_0-\varphi_L)\rVert_W^2
  -\tfrac12\lVert\varphi_S-\theta_uB\varphi_u\rVert_W^2
  -\tfrac12\lVert\varphi_u-\mu_u\rVert^2+C
  \]
  (nbtc 3 §5, Eq. 13), where \(\lVert\cdot\rVert_W\) is the quadrature norm (nbtc 3 §1, Eq. 2). The
  basis satisfies \(B^{\mathsf T}WB=I\), its columns orthonormal under the quadrature, which gives the
  learning analysis its scalar form (nb appdx. B, Eqs. B1–B2), and \(B^{\mathsf T}W\mathbf 1=0\), no
  constant component (nb appdx. D)."
- "The utility level reads \(c_y=B^{\mathsf T}W(\ell_0-\varphi_L)\), a linear projection of the
  softened \(\log L_0\) (nb appdx. C). By \(B^{\mathsf T}W\mathbf 1=0\) the projection is invariant to
  the constant component, but the full architecture is not."

Moving 3.5 before 3.4 is not recommended. The gain in order is small, and every "§3.4"/"§3.5"
pointer in Sections 1–6 would change.

### 15.1 Questions for the user

- **Q34 (S3R1).** Correcting R2-46: the state variables are real-valued (forced); the continuity of
  the world scale is stipulated and motivated by §1.7; logit is stipulated. The notebook fix follows
  (S3R-NB1). Agree?
- **Q35 (S3R1).** Of the three motivations for logit confirmed under R2-50, the reflection
  \(s\mapsto1-s\) is also a reflection in \(s\) itself. It favours logit only over asymmetric
  coordinates such as \(\log s\). Recommended: keep it with the clause "a property logit shares with
  \(s\), and which excludes asymmetric coordinates". Alternatively drop it.
- **Q36 (S3R2).** The default base world prior needs a motivation that does not appeal to the
  construction's Gaussian assumption. Proposed:
  - it is symmetric about the scale's midpoint, so it favours neither end;
  - it is unimodal;
  - it is positive at every node, so \(\ell_0\) is finite on the grid.

  Confirm, or supply the motivation.
- **Q37 (S3R3).** The coupling condition is marked (S), a restriction on the configurations for
  which the reported optimum is established, and the Bogacz attribution is narrowed in the outline
  and the notebook (S3R-NB3). Agree?
- **Q38 (S3R6).** The endpoint consequence becomes indistinguishability within the endpoint cells,
  with "natural language cannot represent exact zero" stated as an untested conjecture. Should
  appendix A's sentence in your voice be hedged to match, or left as it is?
- **Q39 (S3R7).** The relay finding: the relay makes the forward sum local but not the gain's update.
  Recommended:
  - apply the conditional wording to the outline now;
  - open the notebook revision S3R-NB6 as a task, with no code change;
  - update decisions A12 and A17 and the memory.

  Do you accept the finding?
- **Q40 (S3R11c).** Inventory: keep "for any entry" as the stipulation and state that the evaluation's
  ensemble departs from it for *all* (recommended, matching appendix D §1), or weaken the stipulation
  to what the ensemble meets?
- **Q41 (S3R12).** Add the objective and the two conditions on \(B\) to 3.3 (recommended), and leave
  3.5 where it is?
- **Otherwise.** S3R2, S3R4, S3R5, S3R8, S3R9, S3R10, S3R11(a), (b), (d) and (e) are specified as
  above and wait for your word.

### 15.2 The user's answers (2026-09-29), and the blocks as amended

- **Q34: yes (R2-58).** S3R1 stands as specified.
- **Q35: drop (R2-59).** In S3R1's third bullet, the motivation reads: "It is motivated by two
  properties of log-odds: translating by \(\theta_L\) in \(\zeta\) multiplies the odds, so the
  threshold is a log-gain (nb appdx. A); and log-odds is the standard coordinate for a proportion."
  S3R-NB1 drops the same clause from text cell 3 §1.
- **Q36: held for later.** S3R2 is applied without the default's motivation. Its bracket reads "a
  stipulation (nbtc 3 §3, item 4)", and the notebook sentences stay until Q36 is answered.
- **Q37: yes (R2-60).** S3R3 stands. The user asked for more on the condition; answered in chat on
  2026-09-29. Reconfirmed after the answer: mark it as a stipulation and narrow the Bogacz attribution
  (R2-63).
- **Q38 (R2-64): the wording proposed in chat, applied.** After the agent's answer (the design
  lumps exact zero with its cell rather than excluding it; part of the effect comes from the logit
  coordinate; "by natural language" needs a further premise), the user ruled for the proposed
  rewording. In appendix A, "First, this design predicts that **exact zero is unrepresentable** by
  natural language." now reads "First, this design predicts that **exact zero is not distinguished**
  from proportions below half an atom; if the language user's resolution is the architecture's,
  natural language shares that limit." The rest of the paragraph is unchanged. Applied to
  `main.ipynb` (markdown only) on 2026-09-29. S3R6's outline text already matches it.
- **Q39: superseded (R2-65).** After the agent's answer, the user opened `revision 3.md` for the
  relay finding: "We wouldn't want to hide anything. List what we currently know in it and we will
  figure out a plan from there." S3R7's conditional wording is withdrawn and is not to be applied.
  The outline's relay passages (lines 24, 345, 594, 616 and `[^relay]`) wait on the plan made
  there.
- **Q40 (R2-61): the rule is *at least one* pair, not closure.** The inventory contains at least one
  entry together with its kernel. The evaluation's ensemble meets the rule through *some* and *no*;
  *all* is a further member, not an exception. Under the proposed alternatives level, each level
  contains a pair and only a pair of entries, each the kernel of the other. The agent's S3R11(c)
  followed the notebook's "for any entry", which misstates the rule, and is replaced:
  - **Outline, line 344.** "And the inventory contains, for any entry, at least that entry and its
    kernel, \(\{\chi,\ker\chi\}\)" becomes "And the inventory contains at least one entry together
    with its kernel, \(\{\chi,\ker\chi\}\)". "The quantifier inventory contains *some* and *no* as
    such a pair; *all* is an unpaired member" becomes "The quantifier inventory meets it with *some*
    and *no*, each the other's kernel; *all* is a further member (nb appdx. D §1). Under the
    alternatives level of §5, each level would contain a pair and only a pair, each the kernel of
    the other."
  - **Notebook (task S3R-NB8).**
    - Appendix D §1: "For any entry \(\chi\) this phase takes the inventory to hold at least the pair
      \(\{\chi,\ker\chi\}\)" becomes "This phase takes the inventory to hold at least one entry
      \(\chi\) together with \(\ker\chi\)".
    - Appendix D §1: "instantiates the stipulation for *some* and *no* only", "*all* is a **stray
      member**" and "meet the stipulation in full" are reworded to the rule above.
    - Appendix B: "at least \(\{\chi,\ker\chi\}\) for any entry \(\chi\)" and "*all* is a stray
      member" are reworded the same way.
    - Appendix B: "Under the alternatives level … the pair would be a **consequence**" gains "a pair
      and only a pair per level".
    - The row 25 wording of 13.2 follows.
- **Q41: yes (R2-62).** S3R12 stands; 3.5 stays.

### 15.3 Application log (2026-09-29)

Applied at the user's instruction ("Now apply all changes to relevant places in section 1-3"),
together with `revision 3.md`'s plan; see `revision 3.md` §11 for commits and checks.

- **Applied to the outline (1eb0212):**
  - S3R1 (Q34), with the reflection motivation dropped (Q35);
  - S3R2, with Q36 held: "a stipulation (nbtc 3 §3, item 4)";
  - S3R3 (Q37), S3R4, S3R5, S3R6 (Q38), S3R8 without its relay bullet, S3R9 and S3R10;
  - S3R11(a), (b), (c) as amended by Q40, (d) and (e);
  - S3R12 (Q41).
  - The 3.2 heading becomes "Continuous scale, the base world prior, and the soft lexical field".
- **Superseded:** S3R7, by `revision 3.md` O7, which was applied.
- **Applied to `main.ipynb` (6554e93):** S3R-NB1 (Q34, Q35), NB3 (Q37), NB4, NB7 (the appendix B
  heading), NB8 (Q40, in appendices B and D §1, with B's pointers corrected from D §2 to D §1).
  NB5 was applied earlier (R2-64). NB6 is superseded by revision 3's M1–M9, and NB7's E.1 edit is
  moot.
- **Not applied:** S3R-NB2, pending Q36.
- **Status ledger 13.2, rows as now applied:**
  - rows 3–4: real-valued state variables (F); continuous world scale (S); logit (S);
  - row 10: C (of 9 and the decoder);
  - row 19: the coupling condition (S);
  - row 25: at least one entry with its kernel (S);
  - row 30: the relay, retired (revision 3);
  - row 34: exact 0 and 1 not distinguished from their endpoint cells, C (of 31), and without a logit
    coordinate, C (of 4);
  - new: the gain of one projection (S, R3-3).

- **Q36 (R2-66), applied 2026-09-29.** Outline 3.2: "a stipulation motivated by three properties: it is
  symmetric about the scale's midpoint, so it favours neither end; it is unimodal; and it is positive
  at every node, so \(\ell_0\) is finite on the grid (nbtc 3 §3, item 4)". Text cell 3 §3 item 4: the
  "consistent with that assumption" sentences are replaced by the same motivation, and by the
  statement that the construction's Gaussian assumption neither requires nor motivates a Gaussian
  \(p_0\) (S3R-NB2). The S3R round is now fully applied in Sections 0–3.

---

## 16. Round S4: Section 4 (opened 2026-09-30)

**Scope.** §4 of the outline (lines 398–505 as of b5f2c81), with the sites in other sections and in
`main.ipynb` that the same changes reach. Nothing here is applied until the user's word (§1.1).
Line numbers cite the outline at b5f2c81.

### 16.0 The user's instruction (verbatim, 2026-09-30)

> Good. record those as tasks. now in addition to the current tasks, i want to add several new points.
>
> 1. rename all q-criteria to mass-criteria. q denotes situational posterior (which is analogous to what in RSA), so it should not be reserved for the mass interpretation. The statistical read-out's names don't need to be changed. Just clarify with a footnote that the q there stands for the mass interpretation of the posterior.
> 2. add pointers to the notebook where relevant.
> 3. if peak is synonymous with mode, then we should consistently use mode instead of peak. If by peak we mean specifically the global maximum, then say global maximum instead of peak.
> 4. when stating a criterion/a, never state it bare. For example, "...failure of (both the mode and mass / the mode / the mass) conjunction" instead of "failure of the conjunction"; "the (mode / mass) (shift / position) criterion".
> 5. add sections 4.1.0 and 4.2.0 stating the H1 and H0 of each section and what which the results support. The H1 and H2 currently named in 4.2 are not the section's H1 or H0, they should be renamed to conjectures I and II instead. Nevertheless, the two conjectures should also be stated in 4.2.0 because they are the motivations(or stipulation) on which the current hypothesis stands.
>    1. 4.1: H1 is scalar implicature is predicted by the current architecture. H0 is that scalar implicature is not predicted by the current architecture. This is a very rough sketch, and we should probably think about how we should specify it better so they capture what the section actually probes.
>    2. 4.2: H1 is the model as instantiated by the present architecture predicts extreme-favouring behaviour in complete class adjectives, conditional on fitting Lambda.
> 6. state explicitly in 4.1.2 what is required of the mode criteria(shift and position) and the mass criteria(shift and position).
> 7. in 4.1.3, the wording "substansive truncation" is confusing, say "truncation that carries a substansive commitment". Add pointer back to section 3 or notebook if explicitly discussed anywhere.
> 8. in 4.1.4, state explicitly what how the delta-like row is approximated by a beta distribution (specifically Beta(val, val)). In the table, it should be named Beta(val, val) and the Delta-like is stated a an interpretation in the text.
> 9. add this to composition guide: when writing, we should always take care to be clear on whether a statement is a commitment/stipulation, a model prediction that is already apparent without the simulation, or a model behaviour (that is, prediction) that only becomes clear by simulation results. (Note: epistemologically, the model behaviour is what might be called emergent, but my position is that what we call emergent is stated on the present bound of knowabiliy rather than a known abscence of predictability in fact.)" For example:
>    1. in 4.1.5, the last entry should be "The band is reached by manipulating an unelicited lexical parameter (i.e. \Lambda, lexical strength). Hence, the legality of this manipulation is and only is a consequence of the architecture's override stipulation (pointer to relevant subsection in section 3 that explicitly declares this stipulation)."
>    2. in 4.1.6, the last entry should be "empirically, the implicature verdict therefore arrives ... "
> 10. in section 4.2.3 last entry, the full-network improvement should be stated for maximum and minimum classes respectively. Pooling across class doesn't serve any interpretations that make sense, since we already know that 0 and 1 are asymmetric empirically.

### 16.1 Carried tasks

| Task | Source | What it asks | State of the text at b5f2c81 |
|---|---|---|---|
| T4-1 | R2-55 (§14.3 F7) | §4.1.2: the mode position criterion is the headline; the mass criteria are auxiliary, for comparison with RSA; the section ordered accordingly | §4.1.2 defines only the two mass criteria; the mode position criterion first appears in its last bullet (line 420) and is defined only in §3.6 (line 368). Line 416, "This paper uses the conjunction to identify an implicature reached by strengthening", contradicts R2-55. §4.1.1 lists only the mass comparison states |
| T4-2 | R2-55 | §4.1.4 leads with the mode position criterion across the five base world priors at \(\Lambda=512\), and with the delta-like row (B12); the mass results follow as the comparison | The table's columns are all mass quantities; the delta read-out is in the last bullet (line 449). The mode results exist in nbtc 4b (*The delta read-out at this \(\Lambda\)*): the mode of \(\varphi_S^\ast\) under *some* at \(s=0.9072\), \(0.9168\), \(0.8966\), \(0.9168\) (Gaussian, flat, Beta(1,3), Beta(3,1)), five to seven nodes below the cell of *all*, and \(0.9468\) under Beta(64,1), one node below \(\theta_L\), against an \(\ell_0\) mode inside the cell at \(0.9852\); the mode position criterion is met in all eight rows of Code Cell 2b, the mode shift criterion in two (Beta(64,1)'s); in grid steps the mode lies 19, 20, 27 and 11 above the \(\ell_0\) mode under the four diffuse priors and 11 below it under Beta(64,1) |
| T4-3 | R2-55 | §4.1.5 leads with the mode counts on the plane (66 → 9), the mode criteria's floors before the mass criteria's | Line 453 leads with the mass counts (77 → 15). The mode floors exist in nbtc 6 (*The same plane under the delta read-out*): the mode position criterion's floor is the mass position criterion's at every \(\alpha\); the mode shift criterion is never met at \(\alpha\le8\), and its floor is 256 at \(\alpha=16\), 16 at \(\alpha=32\), 2 from \(\alpha=64\); both mode criteria together: absent at \(\alpha\le8\), then 256, 256, 512, 1024 at \(\alpha=16,32,64,128\). The mode position criterion holds in the same 59 cells as the mass position criterion; the mode conjunction in 13, all inside the mass conjunction's 33 |
| T4-4 | R2-55 | "conjunction" and "verdict" wording in §4.1; the §1.1 pointer (line 59) | Sites: lines 416, 418, 420, 440, 442, 449, 454, 455, 457, the §4.1.6 heading, 467, 470; §1.1 line 59 ("Their conjunction is the operational signature by which this paper identifies…", pointing to nbtc 4, Part C). §4.1.6's threshold \(\lvert\theta_u\rvert=2.126\) is the **mass** conjunction's (nbtc 4, Part C); whether the notebook prints the mode conjunction's threshold is to be checked. Merged with S4-4 below |
| K19 | R2-29, R2-49 | "(cf. §2.5)" where §4 compares settled read-outs, at line 418, and in §4.1.3 | Form updated to "§" under CG7 |
| R3-T5 | revision 3 §11.1 | Sweep for claims resting on the relay or on retired S3R wording | **Run on §4, 2026-09-30: clean.** No "relay", "local at every \(m\)", "unrepresentable", "not identified" or "for any entry"; the one "local" (line 424, "local messages versus finite differences") is correct. §§5–6 are swept in their rounds |

### 16.2 Tasks from the agent's review (the user: "record those as tasks")

- **S4-a. §4's opening states the configuration.** §4 never says the evaluation runs at \(m=2\), the
  configuration at which \(\theta_u\)'s update departs from locality (§3.4). The \(\theta_u^\ast\)
  values, the width coordinate of line 448 and the tilt/width parity of line 504 come from it. One
  sentence in §4's opening paragraph states it, with the pointer (§3.4; §3.5).
- **S4-b. The \(Z\)-dependence of 33 of 121 (line 455).** Line 454 says the conditioned counts are
  specific to \(Z=6\); line 455's unconditioned count carries no such statement, though the agent's
  record (memory, *grid half-width*) has it as \(Z\)-conditional. Verify against nbtc 6 and nb appdx.
  A, then state it with the half-width it holds at. (nbtc 4, Part C, gives the 33 "at \(K=101\)", so
  the count is also stated with its \(K\).)
- **S4-c. §4.2.4 line 501 points back to the coupling condition.** "The sign of \(\theta_u^\ast\) is
  therefore fixed by the base world prior" rests on Eq. (B2) and Eq. (F3) (nb appdx. F §6) and on
  the coupling condition stipulated in §3.3. A pointer back (§3.3; nb appdx. F §6) is added. The
  pair-ensemble form of the condition (\(\mu_u\neq0\) and \(b^{\mathsf T}W\ell_0\neq0\), revision 3
  §11.4) stays with R3-T8 for Section 5's turn; it is unchecked numerically.

### 16.3 The user's points, with what the agent found

**S4-1. "q criteria" become "mass criteria".**
- Names: the **mass shift criterion**, the **mass position criterion**, the **mass conjunction**.
  \(q\), \(q_H\), \(q_{\mathrm{lit}}\) keep their names.
- Answer to the user's parenthesis: \(q_H\) is the counterpart of RSA's pragmatic listener,
  \(L_1(s\mid u)\), the posterior over world states given the utterance; \(q_{\mathrm{lit}}\) is the
  counterpart of the literal listener \(L_0\) (§1.2; nbtc 4, Part C).
- Footnote (proposed), at the first mass criterion in §4.1.2:
  > [^qmass]: \(q\) names the posterior over situations, the counterpart of RSA's listeners:
  > \(q_H\) of the pragmatic listener \(L_1\), \(q_{\mathrm{lit}}\) of the literal listener \(L_0\)
  > (§1.2). Written as \(q\), the posterior is read out as mass, the normalized exponential of the
  > settled field (§3.6; nbtc 3 §4, item 5, Eq. 12). The criteria on that read-out are called mass
  > criteria here; the notebook calls them q criteria.
  The last clause stands only if the notebook keeps "q criteria" (Q42).
- Outline sites: §4 lines 419, 440, 455, 457 and every "conjunction" under S4-4; §3.6 line 372
  already says "mass-based criteria on \(q\)" and becomes "mass criteria".
- `main.ipynb`: "q shift/position criterion", "q conjunction" and "q criteria" occur in markdown (the table
  of contents; text cells 3, 4, 4b, 5 and 6; appendices A and B), in code comments and print labels (Code Cells 1, 2,
  2b, 4, and those of appendices A to C), and in stored outputs (Code Cells 2, 2b, 4, A, B, C). The
  outputs change only if the cells are re-executed. See Q42.

**S4-2. Pointers to the notebook.** Proposed map (Entry 9 forms):
- §4.1.1: nbtc 4, Part C (the literal listener, the tempered control).
- §4.1.2: nbtc 4, Part C (the all-region, the mass criteria); nbtc 4, Part D (the mode criteria,
  *The delta read-out's two criteria*).
- §4.1.3: nbtc 3 §§1 and 8; nb appdx. A (the plane at other node counts); nbtc 4, *Reporting
  statistics*.
- §4.1.4: nbtc 4b (table, *The delta read-out at this \(\Lambda\)*); nbtc 4, Part C (the
  decomposition into tempering and utility).
- §4.1.5: nbtc 6 (*Statistics*; *Where both of Part C's q criteria hold*; *The same plane under the
  delta read-out*; Eqs. 40–41).
- §4.1.6: nbtc 4, *Integration cost and conditioning*; nb appdx. G.
- §4.2.1–4.2.4: nb appdx. F §§1–7, by bullet.
The agent checks each pointer against the heading it names before applying.

**S4-3. "Peak" and "mode".** What "peak" means, site by site:
- **The settled field's peak** (§3.6 lines 367, 368, 371 ×4; §4.1.4 lines 441, 449; §5.1 line 541, §5.6
  line 589, §6 line 628) is the grid node where \(\varphi_S^\ast\) is largest. That node is the mode
  of \(q\) over \(\zeta\), since the exponential and the normalizer of Eq. (12) do not move a maximum
  (nbtc 4, Part D). It is the global maximum; §3.2's note of "two maxima" (line 303) is the one place
  a local maximum is meant. **So "peak" becomes "mode"**, and §3.6 defines the mode once as the node
  where \(\varphi_S^\ast\) is largest (its global maximum).
- **The base world prior's peak** (line 303; nbtc 4's "\(\ell_0\) peak") is the mode of \(\ell_0\) over
  \(\zeta\), which is also the mode of the literal listener and of the tempered control under *some*
  (nbtc 4, Part D; nbtc 6). It becomes "the mode of \(\ell_0\)".
- **Not a mode** (§4.2): line 487, "Its fit peaks at \(R^2=0.434\)", is a maximum of \(R^2\) over
  \(\Lambda\) and becomes "Its fit is greatest at \(R^2=0.434\)"; line 494, "the observed profile
  peaks at position 3 while the network peaks at position 5", is the global maximum of a profile of
  five cell masses (nb appdx. F §3), not the mode of the field, and becomes "the observed profile has
  its global maximum at position 3, the network's at position 5".
- Sites outside §4: see Q43.

**S4-4. No bare criterion.** Every criterion is named with its read-out and its kind: the mode
shift, mode position, mass shift or mass position criterion; the mode conjunction, the mass
conjunction, or both conjunctions. "Verdict" is replaced by the criterion it reports. The sites are
T4-4's. One of them is a substantive error the rule exposes:
- **Line 420**, "Failure of the mode position criterion entails failure of the conjunction", is an
  entailment only for the **mode** conjunction. For the **mass** conjunction it is an observed
  agreement: the two position criteria agree in all 121 cells of the plane (nbtc 4, Part C; nbtc 6)
  and in the five rows at \(\Lambda=512\) (nbtc 4b), but a mode inside the cell of *all* does not by itself put
  half the mass there. Under S4-9 it is a simulation result. Proposed: "Failure of the mode position
  criterion entails failure of the mode conjunction. On every configuration evaluated, the mode
  position criterion and the mass position criterion agree (121 of 121 cells; nbtc 6), so its
  failure also coincides with failure of the mass conjunction there."

**S4-5. §4.1.0 and §4.2.0: hypotheses.**

*§4.1.0, the agent's proposal for sharpening the user's sketch.* What §4.1 probes is narrower than
"scalar implicature is predicted": it probes whether the architecture, with no alternatives and no
within-trial competition, **changes** where the settled belief under *some* lies relative to the cell
of *all*, against the literal listener it would otherwise be. Under the four diffuse priors at
\(\Lambda=512\) the literal listener's mode already lies outside the cell, so the mode position
criterion is met there before the utility level acts; a hypothesis stated on mode position alone is
met trivially in those rows. The proposal therefore states it as a change against the baseline:
- **Operational definition.** Under a configuration (base world prior, \(\Lambda\), and the stipulated
  \(n\), \(Z\), \(K\)), the architecture predicts a scalar implicature when the mode of the settled
  field under *some* lies outside the cell of *all* (the mode position criterion). The prediction is
  the architecture's, not literal conditioning's, when the literal listener's mode lies inside the
  cell.
- **H1.** There are configurations at which every entry holds where the literal listener's mode under
  *some* lies inside the cell of *all* and the settled mode lies outside it.
- **H0.** At every configuration evaluated, the settled mode under *some* lies on the same side of
  \(\theta_L\) as the literal listener's: the mode position outcome is literal conditioning's.
- **What the results support.** H0 fails on the Beta(64,1) row at \(\Lambda=512\) and in 9 of the 66
  plane cells where the literal listener's mode lies inside the cell; it holds in the other 57. The
  results support H1 in its existential form, conditional on \(n\), \(Z\) and \(K\) (§4.1.2; cf.
  §2.5). The model is deterministic, so H0 is refuted by a counterexample, not rejected at a
  significance level; the section says so.
- **Options for the user (Q44):** (a) as above, mode position only; (b) H1 adds the mode shift
  criterion (the settled mode below the mode of \(\ell_0\)), so it tests the signature of
  strengthening as well: Beta(64,1) meets both, and the plane's mode conjunction holds in 13 cells;
  (c) a universal H1 ("wherever the literal listener's mode lies inside the cell, the settled mode
  lies outside it"), which the results do not support (9 of 66). The agent recommends (a) as the
  headline, with (b) reported beside it, because §1.1 already separates implicature (position) from
  the signature of strengthening (shift).

*§4.2.0.*
- **H1 (the user's).** The model as instantiated by the present architecture predicts
  extreme-favouring behaviour in complete-scale adjectives, conditional on fitting \(\Lambda\).
- **H0.** It does not.
- **Conjectures I and II** (renamed from H1 and H2, stated here as the motivations and stipulations
  H1 stands on): Conjecture I, predicates with unstable atomicity have weaker lexical strength, is why
  \(\Lambda\) is fitted per class; Conjecture II, the class-to-entry map (maximum-standard ↦
  \(\chi_{\textit{all}}\), minimum-standard ↦ \(\chi_{\textit{some}}\); nb appdx. F Eq. F1), is what
  H1's instantiation assigns each class. Line 477–480's "H1"/"H2" become "Conjecture I"/"Conjecture
  II", and "Neither hypothesis is accepted or rejected" becomes "Neither conjecture is accepted or
  rejected".
- **What "extreme-favouring" means is the user's to fix (Q45)**, because the results differ by
  reading: (i) the profile's global maximum lies at an endpoint cell; (ii) mass concentrates in the
  endpoint cell the entry's threshold sits at; (iii) belief moves toward the scale's upper extreme
  relative to the elicited prior. Under every reading the maximum class supports H1 (observed mass
  0.960 and 0.929 in the top cell; \(R^2=0.993\) with no upper bound on \(\Lambda\)). The minimum class
  differs: under (i) the model's global maximum is at position 5 in both conditions while the observed
  one is at position 3 under shapes, so the model favours an extreme the data do not; under (iii) both
  move upward, the model further (+3.37 against +2.40 under shapes, +2.43 against +2.11 under
  artefacts; nb appdx. F §5).

**S4-6. §4.1.2 states each criterion's requirement.** Proposed, under *some*, with \(k^\ast\) the node
where \(\varphi_S^\ast\) is largest and \(k_0\) the node where \(\ell_0\) is (nbtc 4, Parts C and D):
- **Mode position criterion** (headline): \(\zeta_{k^\ast}<\theta_L\), the settled mode lies outside
  the cell of *all*.
- **Mode shift criterion:** \(k^\ast<k_0\), the settled mode lies below the mode of \(\ell_0\), which
  under *some* is also the literal listener's mode and the tempered control's.
- **Mass position criterion** (auxiliary): \(q_H(\text{all}\mid\textit{some})<\tfrac12\).
- **Mass shift criterion** (auxiliary): \(q_H(\text{all}\mid\textit{some})<q_{\mathrm{lit}}(\text{all}\mid\textit{some})\),
  i.e. \(\Delta_{\textit{some}}<0\).
- The mode conjunction is the first two together; the mass conjunction the last two.

**S4-7. §4.1.3, the truncation.** "\(Z\) is a substantive truncation" becomes "\(Z\) is a truncation
that carries a substantive commitment". What the commitment is, and where it is discussed: \(B\) is
orthonormalized on the grid, so the truncation shapes \(\varphi_S^\ast\) itself and not only the
all-region's far end (nbtc 4, Part C; nbtc 3 §1); §3.2 (line 301) states the truncation at \(\pm Z\)
but not why it is substantive; §5.6 (line 589) states why. Pointer: (§§3.2 and 5.6; nbtc 3 §1; nbtc
4, Part C). §3 has no explicit discussion of the commitment, so the pointer to §3.2 is to the
truncation, and §5.6 carries the reason.

**S4-8. The delta-like row is Beta(64,1).** The user's "Beta(val, val)" is read as the two shape
parameters; the prior is \(\mathrm{Beta}(64,1)\) (nbtc 4b; Code Cell 2b, `DELTA_ALL_ALPHA = 64.0`),
which is not symmetric.
- Table row: "\(\mathrm{Beta}(64,1)\)".
- Text (proposed): "The last row's prior, \(\mathrm{Beta}(64,1)\), is read here as delta-like: the family
  \(\mathrm{Beta}(\alpha,1)\) approaches a point mass at \(s=1\) as \(\alpha\to\infty\), and a literal
  point mass is not representable, since \(s\) lies in the open interval and \(\ell_0\) would be
  \(-\infty\) off the point (nbtc 4b; nbtc 6, Eq. 36). At \(\alpha=64\) the mode of \(\ell_0\) lies at
  \(\zeta=\log64=4.16\), inside the cell of *all* and clear of the grid ceiling, with 95.7 percent of
  the prior mass in the all-region; \(\Lambda=8\alpha=512\) is about \(2.7\,\Lambda_{\mathrm{crit}}\)."
- Q46: the flat row is \(\mathrm{Beta}(1,1)\) and could be named so; the Gaussian row is a Gaussian in
  \(\zeta\) whose parameters the table does not give.

**S4-9. Composition guide: the status of a statement.** Proposed as **Entry 2c** (it belongs with the
assumption ledger of Entry 2, and the editing order keeps it there):
> **c. Status of a statement.** For every statement about the model, make clear which of three kinds
> it is:
> 1. **a commitment or stipulation**: what the construction is built on or chooses (forced or
>    stipulated);
> 2. **a prediction apparent without simulation**: what follows from the commitments by derivation or
>    inspection, so that a reader could state it before any run;
> 3. **a model behaviour that becomes clear only through simulation results**: what the runs show and
>    no available derivation gives. Mark it as such.
>
> A behaviour of the third kind is what is sometimes called emergent. This guide's position is that
> "emergent" is stated against the present bound of what is knowable, not as a known absence of
> predictability in fact: a behaviour of the third kind is one no derivation yet gives, and one that a
> later derivation reaches moves to the second kind.
>
> *Examples.* The override law \(\Lambda_{\mathrm{crit}}\approx\alpha\log2n\) is of the second kind:
> derived with the utility level severed, and confirmed within 4 percent (nbtc 6, Eq. 41). That
> re-learning \(\theta_u^\ast\) raises its slope by 36–45 percent is of the third. That failure of the
> mode position criterion entails failure of the mode conjunction is of the second; that it coincides
> with failure of the mass conjunction is of the third.
- The pass checklist gains "Entry 2c — each statement's status (commitment or stipulation; prediction
  apparent without simulation; behaviour shown by simulation) clear".
- High-risk change to a standard file: checkpoint first (`agent/agent.md` §4.1).
- Applied in §4 now:
  - **§4.1.5, last entry** (the user's wording, with the pointer): "The band is reached by manipulating
    an unelicited lexical parameter (i.e. \(\Lambda\), lexical strength). Hence, the legality of this
    manipulation is and only is a consequence of the architecture's override stipulation (§3.2; nbtc 3
    §3, item 6)." §3.2 (line 305) declares it: "Lexical strength is finite, the stipulation that
    implements the first stipulated commitment of §3.1 … Finite \(\Lambda\) makes the lexicon
    defeasible: a sufficiently concentrated base world prior may override the entry." §3.2 does not
    call it the override stipulation (Q47). The bullet's present claim, that the override law makes the
    increase "a prediction rather than an arbitrary adjustment", is dropped; the override-law bullet
    above it gains the status marking of the example (second kind; the 36–45 percent third).
  - **§4.1.6, last entry:** "Empirically, the implicature verdict therefore arrives …", with "verdict"
    named under S4-4 ("the mass conjunction", since 2.126 is its threshold; Q48 on the marker word).
- Every other §4 bullet is checked for its status in the round and marked where it is not evident.

**S4-10. §4.2.3's last entry, by class.** Per class (nb appdx. F §4): minimum class, the full network
\(R^2=0.434\) against the tempered control's 0.227 (the utility level contributes 0.207); maximum class,
all three at 0.992–0.993, so the full network does not improve on the tempered control and the entry
alone accounts for the fit. Two consequences for the user (Q49): (a) neither class then shows the
mismatch §4.2.3 lists, and §4.2.2 line 489 already states the same per-class figures, so the entry may
be removed from §4.2.3 instead of restated; (b) line 488's "and the pooled fit from 0.762 to 0.827"
and nb appdx. F §5's *Pooled over both classes* rest on the same pooling.

### 16.4 Questions for the user

- **Q42. Notebook scope of S4-1.** (a) Rename in the outline only, and the footnote says the notebook
  calls them q criteria; (b) also rename in `main.ipynb` markdown and code comments, leaving print labels
  and stored outputs, with a note where an output says "q"; (c) also print labels, re-executing the
  affected cells. The agent recommends (b): (c) re-runs the whole evaluation for a label.
- **Q43. Scope of S4-3 and S4-4 outside §4.** §3.6 (lines 367–372) and line 303 are closed sections;
  §§5.1, 5.6 and 6 (lines 541, 589, 628) are later rounds. The agent recommends applying the
  terminology in §3 now, since it changes names and not content, and carrying the §§5–6 sites as tasks;
  the notebook follows Q42.
- **Q44. §4.1.0's hypotheses:** option (a), (b) or (c) of S4-5, or another formulation.
- **Q45. "Extreme-favouring"**: reading (i), (ii) or (iii) of S4-5, or another. Should `main.ipynb`
  appendix F's "H1"/"H2" and §5's (lines 551, 620) also become Conjectures I and II? The agent
  recommends yes, the §5 sites as Section 5 tasks.
- **Q46.** Name the flat row \(\mathrm{Beta}(1,1)\)? State the Gaussian row's parameters?
- **Q47.** "Override stipulation" is not §3.2's name for it. Either §4.1.5 says "the stipulation of
  finite lexical strength, under which a concentrated base world prior may override the entry (§3.2)",
  or §3.2 gains the name "override stipulation" so the two align (Entry 5).
- **Q48. The marker for the third kind.** The paper uses "empirical" for human data and biological
  plausibility (lines 72, 121, 186, 255, 263, 542, 567, 630) and, once, of results (line 516). "Empirically"
  on a simulation result could be read as human data. The agent suggests "In simulation, …" or "The
  runs show that …", but the user's "empirically" stands if the user prefers it.
- **Q49.** §4.2.3's last entry restated per class, or removed (S4-10 (a))? Line 488's pooled range and nb
  appdx. F §5's pooled paragraph removed too?
- **Q50. Entry 2c's placement** as proposed, or a new Entry 10 in Section 1?

### 16.5 The user's answers (2026-09-30), and the blocks as amended

> Q42: do as you recommend for now and record open task that the print should be renamed later.
> Q43: approved.
> Q44: Your recommended H1 is not our hypothesis. The hypothesis is about implicature, not strengthening. The pattern with strengthening is a side-thing. Refer back to the thesis. The fact about strengthening can be stated as additional findings, but it should be stated as a directional prediction, not "at some configurations". The hypothesis needs to be global, otherwise it doesn't make sense.
> Q45: I meant (iii). Check if it holds for our data. Also check if it is an accurate characterization of Xiang's findings.
> Q46: yes and yes.
> Q47: the latter.
> Q48: keep empirically, add a footnote clarifying the confusion you named. Both human data and simulation data are empirical. They are things we couldn't have known just by reasoning.
> Q49: let's suspend this and look more into it.
> Q50: do as you proposed.

**Q42 (R2-68).** Option (b): `main.ipynb` markdown and code comments are renamed to the mass
criteria; print labels and stored outputs keep "q". Where prose quotes an output, a note says the
output's "q shift/position" is the mass shift/position criterion. **Open task S4-T1:** rename the
print labels, re-execute the affected cells (Code Cells 2, 2b, 4, A, B, C), and remove the note; not
scheduled.

**Q43 (R2-69).** S4-3 and S4-4 are applied to §3 in this round (line 303; §3.6 lines 367–372); the
§§5.1, 5.6 and 6 sites (lines 541, 589, 628, and every bare criterion there) are Section 5 and 6
tasks **T5-3** and **T6-2**.

**Q44 (R2-70). §4.1.0 restated.** The agent's earlier H1 was about change against the literal
listener, which is the strengthening pattern; it is withdrawn. The thesis (line 35) claims that
"scalar implicature … can arise from that settlement as an algorithmic-level peculiarity, without
explicit within-trial competition among alternatives". §4.1's hypothesis is about implicature,
stated globally:
- **H1.** In the present architecture, wherever the lexical entries hold against the base world prior,
  the settled belief under *some* has its mode outside the cell of *all*: the architecture predicts the
  scalar implicature.
- **H0.** There are configurations at which the lexical entries hold and the settled mode under *some*
  lies inside the cell of *all*: the architecture does not predict the implicature.
- **The domain, "where the lexical entries hold".** Where the base world prior overrides an entry
  (leak above one half; nbtc 6, Eq. 40) the utterance no longer fixes a literal meaning, so there is no
  meaning for an implicature to enrich. The domain is therefore the configurations above the override
  threshold. It is the agent's proposal and needs the user's confirmation (Q51).
- **What the results show** (Code Cell 4, stored output; nbtc 4b):
  - At \(\Lambda=512\), all five base world priors: the mode lies outside the cell in all five.
  - On the plane, the entry for *no* holds in 50 of 121 cells (\(\Lambda\ge4\alpha\) for \(\alpha\le16\);
    \(\Lambda\ge8\alpha\) for \(\alpha=32\) to \(256\); nowhere up to 2048 for \(\alpha=512,1024\)). The mode
    lies outside the cell in **49 of the 50**. The exception is \((\alpha,\Lambda)=(256,2048)\), the most
    concentrated prior at which the entry holds on the grid.
  - Of the 49: in 40 (\(\alpha\le16\)) the literal listener's mode already lies outside the cell; in 9
    (\(\alpha=32,64,128\), every entry-holding cell of those rows) the literal listener's mode lies inside
    it and the settlement moves it outside. These 9 are the plane's 9 of 66.
  - The mode position floor equals the override threshold at \(\alpha=16\) to \(128\) (64, 256, 512, 1024)
    and lies below it at \(\alpha\le8\); at \(\alpha=256\) the entry holds from 2048 and the mode position
    criterion does not hold on the grid.
  - **Reading.** In a deterministic model a single configuration refutes a universal claim. On the
    evaluated grid H1 holds everywhere in the domain except \((256,2048)\), so as stated it is **not
    supported globally**; H0 holds at one configuration. Whether that cell is a property of the
    architecture or of the grid is not established: nbtc 6's grid caveat reports that the top rows
    "measure the grid as much as the model" (top-node prior mass 0.0445 at \(\alpha=300\)). A check at
    larger \(Z\) and \(K\) for that one cell, in a scratch script on the closed form and without
    re-executing the notebook, could settle it (Q52).
- **Additional finding: strengthening, as a directional prediction.** Over all 121 cells and Part D's
  priors, the utility level moves the settled mode under *some* **downward** (the mode shift criterion
  met) where the literal listener's mode lies above \(s=0.9405\), and **upward** where it lies below; at
  \(s=0.9405\) it leaves the mode in place (4 cells). The direction is the sign of the utility field's
  slope at the literal listener's mode (a first-order displacement, derived; nb appdx. C §8); the
  boundary at \(s=0.9405\), the grid node just below the cell of *all* (\(s=0.95\)), is shown by the
  simulation. From either side, then, the settlement moves the mode toward the lower boundary of the
  cell of *all*. The mass counterpart: the width part alone lowers the all-region mass in all 121 cells
  (nb appdx. C §8). Stated as a finding beside H1, not as a second hypothesis.

**Q45 (R2-71). "Extreme-favouring" is reading (iii):** belief moves toward the scale's upper extreme,
in the adjective's own orientation, relative to the elicited prior.
- **Our data** (Code Cell F, block F.7, mean scale position):

  | Class | Image | Prior | Data | Model | Data − prior | Model − prior | Literal listener − prior |
  |---|---|---:|---:|---:|---:|---:|---:|
  | maximum | shape | 4.32 | 4.92 | 5.00 | +0.60 | +0.67 | +0.68 |
  | maximum | artefact | 3.52 | 4.83 | 4.97 | +1.32 | +1.45 | +1.47 |
  | minimum | shape | 1.19 | 3.59 | 4.56 | +2.40 | +3.37 | +2.25 |
  | minimum | artefact | 2.31 | 4.42 | 4.74 | +2.11 | +2.43 | +1.05 |

  (iii) holds in all four conditions, in the data and in the model; the model moves further than the
  data in all four. The literal listener \(q_{\mathrm{lit}}\) also moves upward in all four, so the
  lexical entry alone already produces (iii). The utility level's own displacement (model − tempered
  control, F.9(d)) is also positive in all four: +0.03, +0.12, +0.92, +1.17.
- **Xiang et al.'s own characterization** (checked against the published article, *Semantics and
  Pragmatics* 15(9), 2022):
  - They do not use "extreme-favouring". Their term is **"endpoint-oriented"**, applied to
    **thresholds**, that is, to truth conditions: the thresholds reverse-engineered from Experiment 2's
    truth-value judgements are close to what theories with "endpoint-oriented thresholds" expect,
    maximum adjectives aligned with the maximum degree, and for minimum adjectives scale point 2 the
    most likely threshold (their §4, Figure 16).
  - Of Experiment 3 (posterior degrees) they report, by visual inspection, that maximum adjectives drew
    the maximum degree consistently, minimum adjectives drew choices spread over all non-minimal degrees,
    and relative adjectives clustered above the midpoint. They state that they have no a priori
    prediction for how posteriors should update and report the statistics as descriptive. They note
    that Experiment 3 differs from the elicited priors, but they do not describe the difference as a
    movement toward the upper extreme.
  - So (iii) is **consistent with their data** (the displacements above are computed from them) but is
    **not their characterization**. For the minimum class it is not endpoint concentration either: under
    shapes the measured posterior's global maximum is at position 3.
- **Consequence for the text.** "Extreme-favouring" is this paper's term, defined as (iii) and applied
  to Xiang et al.'s Experiment 3 data by this paper; "endpoint-oriented thresholds" is attributed to them
  for the truth-conditional finding. Sites: §1.7 (heading, and line 178), the thesis (line 35), §0 item 3
  (line 33), §4.2.0. §1.7 line 178's summary also needs checking against which experiment each clause
  reports: the clauses on maximum and minimum adjectives match Experiment 3's description; "relative
  adjectives produce an approximately constant increase across scale positions" was not found in the
  text and may describe Experiment 2's Figure 5 (task **S4-d**, with Q53).
- **Open (Q53):** whether §4.2's H1 is judged against the elicited prior (as (iii) says; then supported in
  all four conditions, with the literal listener already meeting it) or against the literal listener
  (the settlement's own contribution; then the model moves further in the two minimum conditions,
  +1.12 and +1.38, and not in the maximum class, 0.00 and −0.02, where the literal listener already sits
  at 5.00 and 4.99; the data move further in the two minimum conditions, +0.15 and +1.06, and lie
  below it in the maximum class, −0.08 and −0.16). *(Corrected 2026-09-30, §16.7: the text first said
  the model moves further "in all four".)* Q44's
  ruling reads H1 as a claim about the architecture's belief as a whole, which suggests the first.
  Also still open from Q45: whether nb appdx. F's "H1"/"H2" and §5's (lines 551, 620) become Conjectures
  I and II.

**Q46 (R2-72).** The flat row is named \(\mathrm{Beta}(1,1)\); the Gaussian row \(\mathcal N(0,1)\) in \(\zeta\),
mean 0 and precision 1 (Code Cell 1, `gaussian_world_prior(0.0, 1.0)`), with "logit-normal in \(s\)" in
the text.

**Q47 (R2-73).** §3.2 (line 305) gains the name: "Lexical strength is finite, the stipulation that
implements the first stipulated commitment of §3.1, hereafter the **override stipulation** (…)". §4.1.5
uses it with the pointer (§3.2).

**Q48 (R2-74).** "Empirically" stays. Footnote, at its first use on a simulation result (§4.1.6):
> [^empirical]: "Empirical" in this paper qualifies what could not have been known by reasoning alone.
> Human data (§4.2) and simulation results are empirical in this sense alike; where the difference
> matters, the text says which.
Entry 2c's marker for the third kind is "empirically", with this footnote's sense.

**Q49 (R2-75). Suspended.** Found so far: Xiang et al. report \(R^2\) by class and over "All items",
which pools all three classes, the relative one included (their Table 5: 0.78 and 0.82 for posterior
degrees under LG and QF). Our pooled 0.819 covers the two absolute classes only, because the relative
class is not modelled, so it is not comparable to their "All items" figure. The user's objection stands
beside that: the two classes are known to be asymmetric, so a pooled figure serves no interpretation.

**Q50 (R2-76).** Entry 2c as proposed in S4-9, with the marker of Q48.

### 16.6 Questions still open

- **Q51.** §4.1's domain: "wherever the lexical entries hold against the base world prior", i.e. above
  the override threshold?
- **Q52.** Run the one-cell check at \((256,2048)\) at larger \(Z\) and \(K\) (scratch script, closed form,
  no notebook re-execution)?
- **Q53.** §4.2's H1 against the elicited prior or against the literal listener; and the Conjectures
  rename in nb appdx. F and §5.

### 16.7 The user's answers (2026-09-30, second set), and the check of Q52

> Q51: yes, your reasoning is approved.
> Q52: yes. Also can you tell me more about why you proposed the check?
> Q53: can you tell me more about the first item? For the second item, yes.

**Q51 (R2-77).** §4.1's domain is the configurations at which the lexical entries hold against the
base world prior: above the override threshold, leak of the entry for *no* below one half (nbtc 6,
Eq. 40). Where the prior overrides the entry there is no literal meaning for an implicature to enrich.

**Q53, second item (R2-78).** "H1"/"H2" become Conjectures I and II in nb appdx. F (markdown and
comments; print labels under S4-T1) in this round, and at §5 lines 551 and 620 as Section 5 task
**T5-4**.

**Q52 (R2-79). The check, and what it found.** Why it was proposed: a universal H1 in a deterministic
model falls to one counterexample, and the one counterexample, \((\alpha,\Lambda)=(256,2048)\), sat at
the edge of what the grid resolves in two ways. (1) **Resolution:** its settled mode lay at \(s=0.9526\),
one node above \(\theta_L\) (\(s=0.95\)), and the largest value outside the cell fell short of the largest
inside by only 0.0086: a node-level decision. nb appdx. A's \(K\) ladder already lists that cell as the one
whose mode position status changes at finer \(K\). (2) **Truncation:** \(\alpha=256\) is in the rows nbtc 6
says "measure the grid as much as the model", and \(Z\) is a truncation that carries a substantive
commitment (S4-7); the agent's record has the criteria tracking \(Z-\theta_L\). The check separates the
two by varying \(K\) at \(Z=6\) and \(Z\) at the fixed spacing 0.12, as nb appdx. A's ladders do. Scratch
script on the closed form (Eqs. 15–16 and B2) of Code Cell 1, imported from `main.ipynb` unmodified; the
notebook was not executed. Results, (256, 2048):

| \(Z\) | \(K\) | \(\theta_u^\ast\) | mode \(s\) | mode position | \(P(\text{all}\mid\textit{some})\) |
|---:|---:|---:|---:|---|---:|
| 6 | 101 | 5602 | 0.9526 | not met (gap −0.0086) | 0.5051 |
| 6 | 201 | 5577 | 0.9498 | met | 0.3558 |
| 6 | 401 | 5589 | 0.9498 | met | 0.4274 |
| 6 | 801 | 5596 | 0.9498 | met | 0.4640 |
| 5 | 84 | 4464 | 0.9028 | met | 0.0000 |
| 7 | 118 | 6667 | 0.9747 | not met | 1.0000 |
| 8 | 134 | 7828 | 0.9891 | not met | 1.0000 |
| 10 | 168 | 10025 | 0.9979 | not met | 1.0000 |

H1 over its whole domain (the entry for *no* holding), \(\mathrm{Beta}(\alpha,1)\) plane, 121 cells:

| \(Z\) | \(K\) | domain | mode outside the cell | literal mode inside / moved out | failures |
|---:|---:|---:|---:|---:|---|
| 5 | 84 | 50 | 50 | 10 / 10 | none |
| 6 | 101 | 50 | 49 | 10 / 9 | (256, 2048) |
| 6 | 201 | 50 | 50 | 10 / 10 | none |
| 6 | 401 | 50 | 50 | 10 / 10 | none |
| 7 | 118 | 50 | 16 | 10 / 0 | 34 cells, from \(\alpha=1\) at \(\Lambda\ge256\) |
| 8 | 134 | 50 | 8 | 10 / 0 | 42 cells |
| 10 | 168 | 46 | 5 | 10 / 0 | 41 cells |

- **At \(Z=6\) the counterexample is a resolution effect.** At \(K\ge201\) the mode lies outside the cell in
  all 50 domain cells, and H1 holds over the whole domain; at \(Z=5\) too.
- **From \(Z=7\) H1 fails over most of the domain**, the flat prior at strong \(\Lambda\) included, and the
  settlement never moves a literal mode out of the cell. This is the whole-domain form of nb appdx. A's
  half-width ladder (mode position criterion met in 77, 59, 26, 14, 12 of 121 cells at \(Z=5,6,7,8,10\)),
  and of §4.1.2's flat-prior example, now for the headline criterion.
- **Consequence for §4.1.0.** H1's support is conditional on the truncation: it is supported over the
  whole domain at \(Z\le6\) with the resolution adequate, and H0 holds over most of the domain from \(Z=7\).
  §4.1.0 states H1's result with \(Z\) (and \(n\), which fixes \(\theta_L\)) named, and says that \(K=101\)
  leaves one cell unresolved. §4.1.2's "Every verdict is conditional on the all-cell's boundaries" and
  S4-7's commitment carry the weight; the thesis's claim that implicature "can arise from that
  settlement" inherits the condition (task **S4-e**: the thesis and §6 state it; Section 6 round for §6).
- The mechanism is not established here. \(\theta_u^\ast\) grows with \(Z\), and \(B\) is orthonormalized on the
  truncated grid (nbtc 3 §1), so each \(Z\) changes the basis the utility level acts through; which of the
  two moves the mode is not separated by this check (Q54).

**Q53, first item.** Explained in chat on 2026-09-30; the user's ruling is awaited (Q55).
- Against the **elicited prior**, (iii) is guaranteed by the lexical entry for every prior: the literal
  listener reweights the prior by \(e^{-\Lambda\chi}\), which is smaller on the excluded low region than
  elsewhere, and a reweighting that does not decrease along the scale moves the mean up (first-order
  stochastic dominance). It is a prediction apparent without simulation (Entry 2c, second kind), which
  any account with the same threshold entry shares, RSA's literal listener and Xiang et al.'s semantic
  threshold convention included; and \(\Lambda\)'s fit plays no part in it.
- Against the **literal listener**, (iii) is what the settlement adds to the entry, which is what the
  thesis (line 35: "arise from that settlement as an algorithmic-level peculiarity") and §0 item 3 (the
  width coordinate) claim. Model: 0.00, −0.02, +1.12, +1.38; data: −0.08, −0.16, +0.15, +1.06
  (maximum shape, maximum artefact, minimum shape, minimum artefact).

### 16.8 Questions still open

- **Q54.** Separate what moves the mode at \(Z\ge7\) (\(\theta_u^\ast\)'s growth, or the basis
  orthonormalized on a wider grid), e.g. by holding \(\theta_u\) at its \(Z=6\) value? Not needed for §4.1.0,
  which reports the dependence either way.
- **Q55.** §4.2's H1: against the elicited prior, or against the literal listener (§16.7)?

### 16.9 The user's points on Appendix F's setup, Q55, and the antonym flip (2026-09-30)

> I see. I should have looked at the set up more closely. There several incorrect things in the current translation to our model. First, we should have swept both n and Lambda. The measurement doesn't say anything about n, since n is atomicity of the predicate, in which case it is unstable for gradable adjectives. Our current architecture clamp L and therefore cannot model variational n yet, so we should sweep n as a remedy and check against the obtained result once we unclamp L for future implementation. Although when atomicity is unstable, it is plausible to ask whether it might be affected by measurement options given in elicitation, but we should not have assume that it is such when we translate the setting to our architecture. Secondly, for the reason I explained above, our threshold is not conventional and is very different from either LG or QF RSA, so they are not directly comparable by the same statistics anyhow. Coincidentally, the said semantic convention is not external to our architecture at all, it IS the scale structure of our architecture, so that is worth mentioning.
>
> That being said, my understanding is that the hypothesis should be compared against the elicited prior, and what is compared is the literal listener, not the full network. The reasoning is as follows: it does not matter whether satisfaction is apparent from the set-up or not since this is a qualitative decision. Given that the elicitation task is truth-conditional judgement, this maps to a fixed theta_L, namely the literal listener, not the full-network.
>
> Another point I want to mention but am not yet sure what to do with is that, the minimum class maps 1(true) to 0 on the scale, while the maximum class does not involve this flip. Besides the possibility that 0 and 1 's threshold are dynamically separated as proposed in section 5, it is also possible that the asymmetry comes from some mechanism that took place during this flip. Can you look more into this?

**Tasks recorded.**
- **S4-11. Appendix F sweeps \(n\) and \(\Lambda\)** (Code Cell F, nb appdx. F, §4.2). \(n\) is the predicate's
  atomicity, which the measurement does not fix and which is unstable for gradable adjectives; the
  present architecture clamps \(\varphi_L\) and cannot yet model a variable \(n\), so the sweep stands in
  for it. A20's "n = 4 is a setting" is withdrawn as a translation of the measurement. **Design point
  (Q57):** at present the five positions *are* the Voronoi cells of \(n=4\); with \(n\) swept, the five
  positions need a partition of their own that does not move with \(n\). The agent's proposal: keep the
  partition \(n=4\) gives (\(s\le\tfrac18\), three cells of width \(\tfrac14\), \(s\ge\tfrac78\)) as the
  measurement's partition, stipulated as such, and let \(n\) set \(\theta_L=\log(2n-1)\) alone. A code change
  and a re-execution of Code Cell F; checkpoint first (`agent/agent.md` §4.1).
- **S4-12. Future work:** compare the \((n,\Lambda)\) sweep against the result once \(\varphi_L\) is unclamped
  and \(n\) can vary within the model (Section 5 round, §5.6 or §5.1's list; task **T5-5**).
- **S4-13. No statistic is compared with LG's or QF's.** The architecture's threshold is not a
  convention: \(\theta_L\) is a function of atomicity, which is unstable here, so the models are not
  comparable by the same statistics. The outline cites no LG/QF \(R^2\) at present; the Section 5 round
  checks §5.2 and nb appdx. F for any comparison (T5-6).
- **S4-14. The semantic convention is the architecture's scale structure.** The endpoint-oriented
  thresholds that Xiang et al. attribute to a semantic convention tied to closed scales are, in the
  architecture, its scale structure: entries anchored at the ends of the closed proportion scale, as the
  Voronoi cells of the counts \(0\) and \(n\). §5.2 line 554 ("the present architecture already combines a
  fixed semantic threshold \(\theta_L\) with free-energy inference") is reworded to say this, and that
  \(\theta_L\) itself is not conventional (T5-6).

**Q55 (R2-80, the user's ruling).** §4.2's H1 is judged against the elicited prior, and the model
quantity compared is the literal listener, not the full network: the decision is qualitative, so
whether its satisfaction is apparent from the set-up does not matter.
- **A factual point on the premise (Q56).** The human side of (iii) is Experiment 3, a posterior-degree
  task ("Make a guess: how ADJ was the X that the speaker saw?"; Xiang et al. §2.3), measured against
  Experiment 1's priors. The truth-conditional task is Experiment 2 (click every image the sentence
  "appropriately describes"), which is also in our data file (`tvj`) and which Appendix F has not used.
  So the mapping "truth-conditional task → fixed \(\theta_L\) → literal listener" fits Experiment 2; for
  Experiment 3 the measured quantity is a listener's posterior, literal or pragmatic.
- Under the ruling, as the numbers stand: the literal listener moves toward the upper extreme in all four
  conditions (+0.68, +1.47, +2.25, +1.05 over the prior), and so do the human posteriors (+0.60, +1.32,
  +2.40, +2.11), and so does the empirical literal listener below (prior × the participants' own truth
  judgements).

**The antonym flip (the agent's probe, `agent/audits/2026-09-30-antonym-flip/`, data only, no model).**
- **F1. The flip is a reversal of one physical scale.** Every minimum item shares its image set with its
  maximum antonym (bent/straight, curved/straight, open/closed, striped/plain, spotted/plain,
  bumpy/smooth), and Xiang et al. order positions in each adjective's own orientation, so the minimum
  item's prior is its antonym's reversed, exactly (largest difference 0.000). The minimum adjective's
  zero point is its antonym's maximum. full/empty (both maximum-standard) reverse orientation without a
  change of class and serve as a control.
- **F2. Truth conditions are not complementary across the flip.** If *bent* were *not straight*,
  \(\mathrm{TVJ}_{\max}(k)+\mathrm{TVJ}_{\min}(6-k)=1\) at every position. By position in the maximum
  adjective's orientation (1 → 5): shapes 0.93, 0.87, 0.84, 0.80, 1.01; artefacts 0.96, 0.76, 0.63, 0.56,
  1.01. Complementary at the shared endpoint, with a gap below it (images judged neither), widest next to
  the endpoint for artefacts. full/empty sum to 1 at both ends and near 0 in the middle, as contraries.
- **F3. The minimum class departs from its own literal listener; the maximum class does not.** The
  empirical literal listener, the elicited prior times the participants' own truth judgements,
  normalized, against the Experiment 3 posterior: \(R^2\) 0.995 and 0.960 for the maximum class (shapes,
  artefacts), 0.196 and 0.261 for the minimum class. By adjective: every maximum adjective 0.92–1.00,
  full and empty included (0.987, 0.997); every minimum adjective 0.00–0.57. Mean positions: for every
  minimum adjective the human posterior lies above its literal listener (by +0.29 to +0.70); for every
  maximum adjective slightly below it. The architecture's minimum-class numbers bracket the data: literal
  listener 3.44 and 3.36, data 3.59 and 4.42, full network 4.56 and 4.74.
- **F4. The flipped antonym's truth conditions do worse.** Building the minimum class's literal listener
  from the antonym's judgements through the flip, \(1-\mathrm{TVJ}_{\max}(6-k)\): \(R^2\) 0.244 (shapes;
  own 0.196) and 0.062 (artefacts; own 0.261). The reverse for the maximum class: 0.996 and 0.655 (own
  0.996 and 0.949).
- **F5. The architecture's flip is exact.** At \(n=4\), \(\chi_{\textit{some}}=R\circ\ker\chi_{\textit{all}}\),
  \(R\) the reflection \(s\mapsto1-s\): complement, then reflection, under one \(\theta_L\). In the basis the
  complement changes both coordinates' signs (\(B^{\mathsf T}W\mathbf1=0\)) and the reflection the odd one, so
  the two entries share their tilt and differ in the sign of their width (F.8). The ensembles
  \(\{\chi,\ker\chi\}\) are each other's reflections and the priors are mirrored (F1), so a minimum item is
  the reflection of its antonym's item under the complementary entry; the asymmetric elements are
  \(\mu_u\) (reflection is otherwise exact; side quest O9) and the per-class fitted \(\Lambda\). With one
  \(\theta_L\) the architecture cannot produce F2's gap.
- **What bears on the two candidates** (the agent's reading; no position is taken). *Amended 2026-09-30, §16.11: this reading treats (a) and (b) as competing explanations, which misreads (b); (b) asks where a mechanism not yet in the architecture would sit, and (a) may be that mechanism. The sentence "It does not reach F3" is withdrawn with it: it holds only for thresholds acting as static truth conditions, not for a dynamic separation.*
  - **(a) Separated thresholds at 0 and 1** (§5.2's \(\theta_L\) and \(\theta_A\)): in each adjective's own
    orientation the maximum cut is at the 1-end and the minimum cut at the 0-end, which on the shared
    physical scale are two cuts at the same end. That produces F2's gap without appeal to the flip. It
    does not reach F3: the empirical literal listener already uses the participants' own truth
    judgements, whatever thresholds they reflect, and the minimum posterior still lies beyond it.
  - **(b) A mechanism at the flip:** F3's departure is bound to the minimum standard, the class whose
    truth region is the complement of an endpoint, and not to the orientation reversal: full and empty
    reverse orientation and both sit at their literal listeners. F4 says that if a minimum adjective is
    computed from its antonym, the computation is not an exact complement.
  - The data cannot separate (a) from (b) further: every minimum adjective in the set has a maximum
    antonym on the same images, so there is no minimum item without a flip. F3's direction, upward beyond
    the literal listener for the minimum class and none for the maximum class, is what the architecture's
    utility level produces (+1.12 and +1.38; 0.00 and −0.02), with the magnitude overshot.
  - Caveats: 3 to 8 items per adjective; Experiments 2 and 3 come from different participants; the
    averaged truth judgement treated as a soft truth function is itself a literal listener marginalized
    over the population's thresholds.

### 16.10 Questions still open
- **Q54** (§16.8), unchanged.
- **Q56.** Given that the human side of (iii) is Experiment 3 (posterior degrees), does the Q55 ruling
  stand, or should §4.2 also compare the literal listener's truth region with Experiment 2?
- **Q57.** The measurement partition for S4-11: the five cells of \(n=4\), stipulated as the measurement's
  own, with \(n\) setting \(\theta_L\) only? And the range of \(n\)?
- **Q58.** What to do with the flip findings: record them in nb appdx. F (as findings, no position), carry
  them to §5.2 beside the \(\theta_L\)/\(\theta_A\) proposal, or hold them in the audit only for now?

### 16.11 The user's answers (2026-09-30, third set)

> You've presented some useful findings and they are worth reporting to the reader. But you might have also misread my candidate (b), my question was about the location of a mechanism that is not yet present in the current architecture. It could turn out that the mechanism that (b) asks is exactly instantiated by (a). We wouldn't know that until we actually build the next implementation, but if the conjecture sounds reasonable, they are worth presenting to the reader.
>
> Q56: honestly, I don't think we have a principled answer to whether Experiment 3's task maps to literal or not. That a degree modifier being present does not by itself motivate a variational theta_u. My intuition is that the task is still more akin to literal judgment, and eliciting utility-motivated judgment require a different experiment set up. That being said, we should report both fixed theta_u=0 and full-network results because we cannot give a principled conclusion on the nature of this elicitation.
>
> Q57: partition should be powers of 2, range from 2^2 to 2^10. This should be coupled with the same partition and range for Lambda if the Lambda sweep does not already have the same partition. The fitted result should be searched for by searching between the critical point in the plan and stated separate from the plane.
>
> Q58: I think they should go to 4.2. But let's withold it in the audit for now and decide later.

**Candidate (b), corrected (R2-81).** (b) asks *where* a mechanism not yet present in the architecture
would act: at the flip, the step by which a minimum-standard entry is the complement of an endpoint read
in reverse. (a), the dynamic separation of the thresholds at 0 and 1 (§5.2, \(\theta_L\) and \(\theta_A\)),
is a candidate *for* that mechanism, and may instantiate it exactly. Which it is cannot be known before the
next implementation is built. **Task T5-7 (Section 5 round):** present to the reader, as a conjecture, that
the minimum-class asymmetry may arise at the flip, and that the separation of the 0 and 1 thresholds is a
candidate mechanism for it; where the findings F1–F5 are placed follows Q58.

**Q56 (R2-82).** No principled answer is available on whether Experiment 3's task is literal: a degree
modifier's presence does not by itself motivate a variable \(\theta_u\). The user's intuition is that the
task is closer to literal judgement, and that eliciting a utility-motivated judgement needs a different
experimental set-up. §4.2 reports both a fixed-\(\theta_u\) result and the full network's, and states that the
nature of the elicitation is not settled.
- **One naming point (Q59).** In this architecture \(\theta_u=0\) is the *tempered control*,
  \(\tfrac12(\ell_0-\varphi_L)\), not the literal listener \(q_{\mathrm{lit}}=\ell_0-\varphi_L\): the literal
  listener also needs \(\sigma_S\to\infty\) (nbtc 4, Part C). The two differ by the temperature one half.
  Q55 named the literal listener. Code Cell F prints all three (F.2, F.3). Which is the fixed-\(\theta_u\)
  result §4.2 reports: the literal listener, the tempered control, or both beside the full network? The
  agent recommends the literal listener, which is the one Q55 names and the one that corresponds to a
  literal judgement, with the tempered control kept where the decomposition needs it.

**Q57 (R2-83). The sweep.**
- \(n\in\{2^2,\dots,2^{10}\}\) and \(\Lambda\in\{2^2,\dots,2^{10}\}\), the same powers-of-two partition and
  range. Code Cell F's present ladder, \(\Lambda\in\{2,4,6,8,12,16,24,32,48,64,96,128,256,512,2048\}\), is
  replaced.
- **The fitted result is located, not bracketed, and stated apart from the plane.** The agent's reading of
  "searching between the critical point in the plan": the plane locates the best cell per class; the fit is
  then searched between that cell's neighbouring grid points, and the located optimum is reported separately
  from the plane. The same for \(n\), over the integers between the neighbouring powers of two. Q60 asks
  whether this reading is right.
- **Feasibility (Q61).** Code Cell 1 rejects \(\theta_L\ge Z\). At \(Z=6\), \(n=2^8, 2^9, 2^{10}\) give
  \(\theta_L=\log511=6.24\), \(\log1023=6.93\), \(\log2047=7.62\), all rejected; \(n=2^7\) gives
  \(\theta_L=\log255=5.54\), leaving the cell of *all* 0.46 wide in \(\zeta\), about four nodes at \(K=101\).
  Options: (a) \(n\) from \(2^2\) to \(2^7\) at \(Z=6\); (b) raise \(Z\) for the whole sweep, which changes every
  result (§16.7: the criteria track \(Z-\theta_L\)); (c) raise \(Z\) per \(n\) to hold \(Z-\theta_L\) fixed, which
  makes \(Z\) a function of \(n\) and is a new stipulation.
- **Still open from Q57 (Q62): the measurement partition.** With \(n\) varying, the five positions need a
  partition that does not move with \(n\). The agent's proposal stands: the five cells \(n=4\) gives
  (\(s\le\tfrac18\), three of width \(\tfrac14\), \(s\ge\tfrac78\)), stipulated as the measurement's own.

**Q58 (R2-84).** The flip findings (§16.9, F1–F5) belong in §4.2; they stay in
`agent/audits/2026-09-30-antonym-flip/` for now, and the placement is decided later.

### 16.12 Questions still open
- **Q54** (§16.8): separate what moves the mode at \(Z\ge7\).
- **Q59:** the fixed-\(\theta_u\) result in §4.2: literal listener, tempered control, or both.
- **Q60:** the reading of "searching between the critical point in the plan".
- **Q61:** the range of \(n\) against \(\theta_L<Z\): options (a), (b), (c).
- **Q62:** the measurement partition.

### 16.13 The user's answers (2026-09-30, fourth set), Q54's separation, and Q62's options

> Q59: approved. Q60: yes, that's exactly what I mean. Q61: go with option (a) then. Q62: let's look more into this and see what options there are; can you tell me about it? For Q54, yes we want to do that as well.

**Q59 (R2-85).** §4.2 reports the literal listener \(q_{\mathrm{lit}}\) beside the full network; the tempered
control stays where the decomposition needs it.

**Q60 (R2-86).** The fit is located per class by searching between the neighbouring grid points of the
plane's best cell (for \(n\), over the integers between neighbouring powers of two), and reported apart from
the plane.

**Q61 (R2-87).** \(n\in\{2^2,\dots,2^7\}\) at \(Z=6\); \(\Lambda\in\{2^2,\dots,2^{10}\}\). \(n=2^8\) to \(2^{10}\) are outside
\(\theta_L<Z\), and the text says so. At \(n=2^7\) the cell of *all* is about four nodes wide.

**Q54 (R2-88). What moves the mode at \(Z\ge7\)** (`agent/audits/2026-09-30-z-mechanism/`, closed form of
Code Cell 1, the notebook not executed). Each configuration is read five ways at each \(Z\) (spacing 0.12):
M0 the model; M1 \(\theta_u\) held at its \(Z=6\) value; M2 the large-gain limit of Eq. (24), which has no
\(\theta_u\); M3 the \(Z=6\) utility field (same polynomials, same coefficients) extended onto the wider grid; M3b
the \(Z=6\) basis polynomials, not re-orthonormalized, with the projection recomputed over the wider grid.
Mode position criterion met, over the plane's cells where the entry for *no* holds:

| \(Z\) | domain | M0 model | M1 \(\theta_u\) held | M2 limit | M3 \(Z=6\) field extended | M3b basis frozen, re-projected |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 50 | 50 | 50 | 50 | 47 | 4 |
| 6 | 50 | 49 | 49 | 49 | 49 | 49 |
| 7 | 50 | 16 | 16 | 16 | 50 | 50 |
| 8 | 50 | 8 | 8 | 8 | 47 | 39 |
| 10 | 46 | 5 | 5 | 5 | 46 | 10 |

- **\(\theta_u^\ast\)'s growth is not what moves the mode.** M0, M1 and M2 agree in every configuration, the five
  priors at \(\Lambda=512\) included: the settled field is at the large-gain limit, whose mode does not depend
  on \(\theta_u\).
- **Extending the grid alone does not move it** (M3: 50, 47, 46 of the domain): the new nodes and the tempered
  control's tails leave a fixed utility field's mode outside the cell.
- **What moves it is the utility field's re-projection on the wider grid**, in two parts. At \(Z=7\) the
  whole change is the basis's re-orthonormalization (M3b 50 against M2 16): because the constant is excluded
  from \(\operatorname{span}B\) (\(B^{\mathsf T}W\mathbf1=0\)), the width column is centred on the grid's own mean of
  \(\zeta^2\), about \(Z^2/3\), and the projection's width coefficient moves with that centring. From \(Z=8\) the
  wider domain entering the projection contributes as well (M3 → M3b: 47 → 39 at \(Z=8\), 46 → 10 at \(Z=10\)).
- Status: shown by simulation (Entry 2c, third kind), except that M0 = M2 follows from Eq. (24) once
  \(\lvert\theta_u^\ast\rvert\) is large. It bears on S4-7 (what the truncation's substantive commitment is): the
  commitment runs through the basis conditions of §3.3, stated on the truncated grid.
- At \(Z=5\), M3b falls to 4: the frozen basis is then off its own grid in the other direction; the M3b column
  is a diagnostic at \(Z>6\) only.

**Q62. The measurement partition: what it does and the options.** Code Cell F uses the five Voronoi cells
of \(n=4\) in three roles: (1) the predicate's atoms, fixing \(\theta_L\); (2) the support of the elicited prior,
which `elicited_prior` makes constant in \(s\) on each cell; (3) the read-out's bins, the five-cell profile
compared with the data (`cell_masses`). The sweep moves (1) with \(n\); (2) and (3) belong to the measurement
and need a partition that stays put. Options:
- **P1. Five images at equally spaced degrees including the endpoints**, \(s=0,\tfrac14,\tfrac12,\tfrac34,1\),
  each owning its nearest-neighbour cell in \(s\): \([0,\tfrac18]\), three of width \(\tfrac14\), \([\tfrac78,1]\).
  The present cells, restated as the measurement's. The \(n=4\) row of the sweep reproduces the present
  results. Positions 1 and 5 are the scale's endpoints, as degree semantics reads a closed scale's
  extreme images.
- **P2. Five equal bins in \(s\)**, \([0,0.2),\dots,[0.8,1]\), images at the bin centres. No image at an
  endpoint, so position 5 is not the maximum degree; at \(n=4\) the results change.
- **P3. Images as points, chosen by the density at each** (a choice rule over five candidates). The endpoint
  images sit at \(s=0,1\), which the logit coordinates exclude; they would have to sit at the grid's edges
  \(\pm Z\), putting the truncation into the measurement.
- **P4. Unequal positions**, estimated from the data. Xiang et al. note that equal spacing is an
  idealization (their footnote 6), but nothing in the data gives the images' physical degrees, so the
  positions would be fitted.
- **A second choice the sweep exposes (Q63): how the prior spreads within a cell.** At \(n=4\) the entries'
  boundaries coincide with cell boundaries, so it did not matter. At \(n>4\) they fall inside the end cells:
  *some* excludes \(s\le\tfrac1{2n}\), which is a fraction \(\tfrac4n\) of cell 1 under P1, and *all* keeps
  \(s\ge1-\tfrac1{2n}\), a fraction \(\tfrac4n\) of cell 5. With the prior uniform in \(s\) within a cell (the
  present choice), the minimum-class literal listener at \(n=2^7\) keeps about 97 percent of cell 1's prior mass
  as true; the shape items put 0.92 of their prior there, and the data put 0.019 of the posterior there. The
  maximum class barely moves, since everything outside the kept sliver of cell 5 is excluded either way.
  Alternatives: uniform in \(\zeta\) within a cell (the end cells are then cut at \(\pm Z\)); or concentrated
  near each image's degree (needs smoothing, since \(\ell_0\) must be finite at every node, §3.2).
- **The agent's recommendation:** P1, because it keeps the present results as the \(n=4\) row and reads the
  extreme images as the endpoints; Q63 stated as a separate stipulation, with its consequence for the
  minimum class reported. Not applied.

### 16.14 Questions still open
- **Q62:** the measurement partition, P1 to P4.
- **Q63:** the within-cell spread of the elicited prior.

### 16.15 Q62 answered (2026-09-30), and the count scales

> You have a good point about the count. And for Q62, I think map the one end to the Voronoi cell of at given n, then equally space the others.

**The stimuli (checked 2026-09-30 against the article's Figures 1, 4 and 7; 8 of the 48 image sets).**
The five degrees are unlabelled images. On the absolute scales one extreme image is exactly degree zero
(a straight nail or arrow, a plain circle or shirt): position 5 in the maximum adjective's orientation,
position 1 in the minimum adjective's. The other extreme is not evidently the end of a closed scale (the
most-bent nail), and the spacing is not stated and not visibly equal.

**Q62 (R2-89).** The endpoint image, the degree-zero end, takes the Voronoi cell of its endpoint count at the
given \(n\); the other four positions are equally spaced over the rest of the scale. In the maximum adjective's
orientation the endpoint cell is \([1-\tfrac1{2n},1]\), the region *all* keeps; in the minimum adjective's it
is \([0,\tfrac1{2n}]\), the region *some* excludes. Minimum items are their antonyms' images reversed (§16.9,
F1), so the two are one physical partition, mirrored. Consequences:
- The entry's boundary falls on a cell boundary at every \(n\), so how the elicited prior spreads within a
  cell no longer decides how much of a cell an entry keeps. **Q63 is largely resolved**; the within-cell
  spread still shapes \(\ell_0\) inside each cell, and the default stays uniform in \(s\) (Q65 confirms).
- **Two readings of "equally space the others" (Q64).**
  - **R1, equal cells.** The rest of the scale is cut into four cells of equal width. At \(n=4\): \([0,\tfrac7{32})\),
    \([\tfrac7{32},\tfrac7{16})\), \([\tfrac7{16},\tfrac{21}{32})\), \([\tfrac{21}{32},\tfrac78)\), and \([\tfrac78,1]\). The
    far image carries no endpoint status. The \(n=4\) row does not reproduce the present results.
  - **R2, equally spaced images, nearest-neighbour cells.** The endpoint image sits at \(s=1\), the next at
    \(1-\tfrac1n\) (so that the cell boundary between them is \(1-\tfrac1{2n}\)), and the remaining images are
    equally spaced from \(s=0\) to \(1-\tfrac1n\). At \(n=4\) the images are \(0,\tfrac14,\tfrac12,\tfrac34,1\) and the
    present partition is reproduced exactly. But the far image then sits at the other endpoint, \(s=0\),
    which the stimuli do not support.
  - The agent recommends R1: it follows the stimuli (one true endpoint, the other end not a closed-scale
    maximum), and the loss of the present \(n=4\) numbers is a consequence of correcting the translation
    (§16.9), not a cost.

**Count scales (R2-90, a note; nothing decided).** On the *striped*/*plain* and *spotted*/*plain* sets the
degrees are counts (0 stripes, then more), so the stimuli carry an atomicity of their own. This bears on
the \(n\) sweep: for those items the stimuli, not only the predicate, might fix a count. The user's earlier
caution applies (§16.9): the translation does not assume that elicitation options fix \(n\). Recorded for the
round in which the sweep's results are read.

### 16.16 Questions still open
- **Q64:** R1 (equal cells) or R2 (equally spaced images).
- **Q65:** the within-cell spread of the elicited prior stays uniform in \(s\).

### 16.17 What R1 does at \(n=4\) (probe, 2026-09-30)

> can you probe what R1 would do to today's results at n=4?

`agent/audits/2026-09-30-r1-partition/` runs Code Cell F's own functions (Code Cells 1 and F loaded
unmodified, the final report call left out, the notebook not executed) under the present partition and
under R1, with the partition in both of its roles (prior support and read-out bins). The present partition
reproduces the stored F.3 and F.7 values exactly, which checks the probe. At the present fitted \(\Lambda\)
(maximum 8, minimum 48):

| | present | R1 |
|---|---:|---:|
| maximum class: model / tempered / \(q_{\mathrm{lit}}\) | 0.993 / 0.993 / 0.992 | 0.993 / 0.993 / 0.992 |
| minimum class: model / tempered / \(q_{\mathrm{lit}}\) | 0.434 / 0.227 / 0.103 | 0.421 / 0.253 / 0.108 |
| minimum class, mean position, model (shapes / artefacts) | 4.56 / 4.74 | 4.64 / 4.86 |
| minimum class, best \(\Lambda\) on the present ladder | 32–48 (0.434) | 24 (0.456) |

- **The maximum class does not change**, nor do its mean positions: its endpoint cell \([\tfrac78,1]\) is the same
  under both, and the settled belief lies in it.
- **The literal listener does not change** beyond quadrature, in either class: its mean positions are the
  same to two decimals. When the entry's boundary is a cell boundary, the literal listener's five-cell
  profile is the prior's cell masses restricted by the entry, whatever the other cells' widths (Entry 2c,
  second kind; the residual 0.103 → 0.108 is the grid's quadrature within cells). So §4.2's H1, judged on
  the literal listener (R2-80, R2-85), does not depend on R1 at \(n=4\).
- **The tempered control and the full network change for the minimum class**, because tempering and the
  projection onto \(B\) act on the density inside the cells: the utility level's share of \(R^2\) at \(\Lambda=48\)
  falls from 0.207 to 0.168; refitted, the optimum moves down to about \(\Lambda=24\) (bracketed by 16 and 32)
  with \(R^2=0.456\); and the model's overshoot of the data's mean position grows slightly (+0.08 and +0.12).
- The qualitative picture is unchanged: the maximum class at ceiling, the minimum class misfit, and the full
  network overshooting while the literal listener undershoots.

**Q64 (R2-91, 2026-09-30).** > I see. go ahead with R1 then.

R1 is the measurement partition for S4-11: the degree-zero endpoint image takes its endpoint count's
Voronoi cell at the given \(n\) (maximum class \([1-\tfrac1{2n},1]\), minimum class \([0,\tfrac1{2n}]\), each in its own
orientation), and the other four cells are of equal width over the rest of the scale. It carries both roles,
the elicited prior's support and the read-out's bins, in Code Cell F. Applied with S4-11 when the round is
applied. Q65 (the within-cell spread, uniform in \(s\)) remains open.

**Q65 (R2-92, 2026-09-30).** > Q65 keep it uniform.

The elicited prior stays uniform in \(s\) within each cell of R1 (times the Jacobian to \(\zeta\), as
`elicited_prior` builds it now). With this, every question on S4-11's sweep is settled: \(n\) and \(\Lambda\) on
\(2^2\) to \(2^7\) and \(2^2\) to \(2^{10}\) at \(Z=6\); partition R1; the fit located between the plane's points and reported
apart from it; the literal listener and the full network reported, the tempered control where the
decomposition needs it. Round S4 is fully specified apart from Q58's placement of the flip findings,
held in the audit; it awaits the user's word to apply.

**Application note (2026-09-30).** Open task **S4-T1** is applied (`agent/S4_application.md`, T4b):
- printed q labels become mass labels in Code Cells 2, 2b, 4, A, B and C;
- printed "peak" becomes mode, or local maximum where it is not a mode;
- Code Cell A's column codes become mas/map/mab and mos/mop/mob;
- Text cell 4 Part C's note and `[^qmass]`'s last clause are removed.

Code Cells 2 and 2b also print where the mode criteria are first met; §4.1.6 quotes it.

**Application note (2026-09-30).** T6 is applied (`agent/S4_application.md`): nb appdx. F's text is
rewritten against Code Cell F's outputs.
- H1/H2 are renamed Conjectures I and II (R2-78).
- The text states that n is swept, describes partition R1, and reports the located fit.
- The literal listener is reported beside the full network, and the elicitation's nature is stated as
  unsettled.
- S4-13 and S4-14 are carried into the appendix.
- The pooled figures stay as one neutral sentence, pending Q49.

### 16.18 The user's instruction on §4.2 (2026-09-30)

> mark S4-F4 as open task and wait for another task that needs code change.
> The new results should all be stated in the evaluation in 4.2.
> Pooled figure should be stated with the results in 4.2.
> 4.2.1 should now describe how we set up the evaluation. In particular the following points should be covered:
>
> 1. why we sweep n and Lambda.
> 2. a reminder of how threshold(theta_L) is defined in our architecture (with pointer back to section 3). That theta_L is primitive to the architecture and it coincides with the semantic convention in Xiang.
> 3. a reminder of the major difference between our model and LG/QF as used in Xiang to the extent that is relevant for a reader's interpretation of the results.
> 4. how the 5 measurements in Xiang's Experiment 3 are mapped and why we chose this mapping in particular.
> 5. restate our position on elicitation as put forward in section 2. Mention Xiang et al's position regarding this problem. Given we use different models: in addition to apparent differences that the differences of model would entail, state how our methodology is different from Xiang et al.'s. State that the methodology we adopted above is conditional on our stipulation of how the elicited data should be interpreted.
> 6. the existing kernel and exposure ensemble entry.
> 7. State what the current architecture predicts about the relation of antonyms and state that this prediction is contradicted by the elicited data.
> 8. reorganize the other subsections as appropriate and/or add more subsections if necessary.

**Tasks recorded (R2-93).**
- **S4-F4** (Code Cell F, block F.7's header) is an open task, to be done with the next task that needs a
  code change.
- **S4-15.** Every result Code Cell F prints that nb appdx. F reports is stated in §4.2. This covers the
  results first reported after T6:
  - the minimum class's fit by image type;
  - the literal listener's opposite-signed image-type difference;
  - the displacement pattern;
  - where the fit is located;
  - θ_u*'s sign pattern.
- **S4-16.** The pooled figure (F.5) is stated with §4.2's results. This settles Q49 for §4.2; §4.2.3's
  old pooled mismatch goes, since the utility level now improves on the tempered control there.
- **S4-17 to S4-22, §4.2.1, the set-up.** Points 1 to 6 above.
  - Point 2: the threshold, with a pointer to §3.3.
  - Point 1: why n and Λ are swept.
  - Point 3: the differences from LG and QF that bear on reading the results.
  - Point 4: the mapping of Experiment 3's five positions, and why this mapping.
  - Point 5: the positions on elicitation, §2.5's and Xiang et al.'s, how the methods differ, and that
    the method is conditional on the stipulations about the elicited data.
  - Point 6: the kernel and the exposure ensemble.
- **S4-23. The antonym relation (point 7).**
  - The architecture predicts that a maximum adjective and its minimum antonym have complementary truth
    regions on one physical scale. Experiment 2 contradicts this.
  - The numbers so far exist only in the flip audit, and every quoted number must be printed by a cell,
    so this needs a code change (R2-94).
- **S4-24.** Point 8: §4.2's other subsections are reorganized.

**What was found in Xiang et al. (2022) for point 5** (the article, *Semantics and Pragmatics* 15(9)).
- **Experiment 1** (their §2.1.2).
  - They aggregate the participants' "most likely" choices, use them as a proxy for the prior, and enter
    them as the models' prior.
  - They acknowledge that the prompt was unnatural. They also acknowledge that an aggregate may not
    correspond to an individual participant's prior.
  - A slider task gave nearly uniform priors, and they leave open why.
  - They leave the validity of prior elicitation methods to future work, but remain confident in their
    task.
- **Experiment 3.** They read it as a posterior update conditioned on the utterance (their footnote 7).
- **Experiment 2.** They link truth judgements to the models by two linking hypotheses (their §3.2).
  They reverse-engineer a threshold distribution from those judgements (their §4).
- **Parameters.** λ and cost are first fixed at 3 and 2, then varied over 110 settings. The comparison is
  by-item R² (their §§3, 3.2.1).
- **Antonyms.** The LG model derives a minimum-standard reading from the same priors "given the
  assumption that antonym pairs lexicalize inverse ordering relations" (their §1.2.2). Antonyms' priors
  are mirror images because they come from the same images.

**Code change (R2-94).**
- Code Cell F's item loader also keeps Experiment 2's truth judgements, which only the new block reads.
- New block F.12, the antonym relation:
  - (a) that χ_some is the reflection of ker χ_all, node for node, at every n;
  - (b) the predicted sums of a pair's truth values at the five positions of R1, at every n: maximum
    with minimum, and full with empty;
  - (c) Experiment 2's means over image sets.
- S4-F4 is fixed in the same change.
- Tested on a scratch script; F.12 reproduces the audit's F2 exactly. Then the notebook is executed on a
  scratch copy.
- nb appdx. F gains §8 for the block.

**Application note (2026-09-30).** S4-15 to S4-24 are applied (`agent/S4_application.md`, T7b).
- **§4.2 rebuilt.**
  - §4.2.0: the hypotheses.
  - §4.2.1: the set-up, points 1 to 7. The threshold point is placed before the sweep, so that the
    definition comes first.
  - §4.2.2: where the fit lies, with the pooled figure.
  - §4.2.3 and §4.2.4: the matches and mismatches.
  - §4.2.5: the reach of the utility level.
- **Code Cell F:** block F.12 added and S4-F4 fixed. nb appdx. F gains §8, with a table-of-contents entry.
- **References:** Qing & Franke (2014) is added, marked for verification.
- **Carried to the Section 5 round (T5-8).** §5.2 still rests on the superseded numbers:
  - n = 4;
  - the overshoot of 0.97 and 0.32;
  - "a grid search brackets an optimum";
  - "nearly constant displacement".

  The §4.2.5 bullet on the displacement no longer calls it insensitive to the image manipulation: it is
  now +0.58 and +0.83. So §5.2's hedged causal claim needs rereading against the new numbers, together
  with T5-4 and T5-6.

### 16.19 §4.1.1, the set-up (2026-09-30)

> good. Before you do T8 and T9, we want to revisit 4.1.1 a bit first. A similar explanation of our methodology should be given there. In particular:
> 1. what are the roles that q_lit and the untempered control respectively serve in this evaluation and what stipulation choosing so stands on.
> 2. what stipulation does calling q_lit "the literal listener" entails and how that contrasts with RSA/wRSA. How do we justify this choice.
> 3. why we have chosen the particular five priors.
> 4. why have we decided to not use the elicited priors in Degan et al.

> Point 1: choosing between q_lit and the tempered control is a stipulation, but choosing between q_lit and raw prior is also a stipulation that needs to be justified. Add that as well.
> Point3 is accurate, just change "default" to "stipulated default" with a pointer back to section 3 on why we have stipulated this as the default.
> Point4: honestly I just found it a bit cumbersome and I don't trust elicitation that much, so there was no principled reason. So you should take a look at their paper to see if there is any principle reason. The reason we have used the elicited data from Xiang et al. was that their data carries more unexpected patterns.
> The set-up bullets in 4.1.4 should be moved to 4.1.1.

**Tasks (R2-95).**
- **S4-25.** §4.1.1 becomes "Set-up".
- **S4-26 (point 1).** State the roles of q_lit and of the tempered control, and the two baseline
  choices, each of them a stipulation:
  - q_lit rather than the tempered control;
  - q_lit rather than the raw prior.
- **S4-27 (point 2).** State what the name "literal listener" entails, how it contrasts with RSA and
  wRSA, and how it is justified.
- **S4-28 (point 3).** State the five priors with their reasons. The Gaussian is the "stipulated
  default", with a pointer to §3.2, where the default is stipulated and motivated.
- **S4-29 (point 4).** State why Degen et al.'s elicited priors are not used, and why Xiang et al.'s
  data are used in §4.2.
- **S4-30.** §4.1.4's two set-up bullets move to §4.1.1: Λ = 512, and what each row is.
- The "untempered control" of point 1 is read as q_lit, which the old §4.1.1 called "the untempered
  literal listener", set against the tempered control.

**One correction to the agent's point-3 rationale.** It said that Beta(1,3) and Beta(3,1) "also serve
the reflection check". That check (side quest O9, 7.11e-15) is printed by no cell, so the clause is
dropped. The pair is described only as mirror images under s ↦ 1 − s, which follows from their
definitions.

**What Degen, Tessler & Goodman (2015) contain (point 4).** Read in full, from the CoCoLab copy of the
CogSci paper. Their materials and data are public at github.com/thegricean/wonky_worlds.
- **Items.** 90 event–object items, each about 15 objects, so the states are the counts s0 to s15.
- **Experiment 1 (the prior).** Each participant gives one number, "How many of the marbles do you
  think sank?", on a slider from 0 to 15. Each item received 12 to 29 ratings, which were smoothed into a
  distribution. The items oversample high probabilities, the region of most interest for testing RSA.
- **Experiments 2a and 2b.** After "Some of the X Yed", participants give the number (2a) or rate how
  likely each of the bins 0%, 1–50%, 51–99% and 100% is (2b).
- **Findings.**
  - The prior's effect is far smaller than RSA predicts, and the implicature is not cancelled under
    extreme priors.
  - wRSA lets the pragmatic listener infer that the world is "wonky" and back off to a uniform prior.
    Its λ and P(w) are fitted by mean squared error to Experiment 2, with optimum λ = 2 and P(w) = 0.5.
  - Experiment 3's normality judgements follow wRSA's predicted U-shape under *some*.
- **Their caveats.** What exactly listeners revise is open. The uniform fall-back prior is one choice
  among several. Odd items can make participants revise their priors unpredictably.

**Is there a principled reason not to use their priors?** The agent's reading; no position is taken.
- **(R1) One reason specific to their data.** Their result is that the elicited prior is not the prior
  listeners interpret with, when *some* meets an extreme prior. Those are the high-prior items where
  §4.1's criteria are decided, the concentrated case of Beta(64,1). In this architecture ℓ₀ is fixed and
  nothing revises it (§3.2). Entering their elicited prior as ℓ₀ would therefore stipulate, for exactly
  those items, the identification their own data argue against. §2.5 suspends its stance on that
  identification, and here it would be taken against the evidence. This is not a reason against
  elicited priors in general, and it does not apply to Xiang et al.'s data.
- **(R2) The quantity §4.1 turns on is the one the elicitation fixes least.** This rests on the
  repository only, not on the paper (`agent/audits/2026-09-30-degen-priors/`). A second elicitation of
  the same 90 items (a four-step task, not reported in the paper) nearly agrees with the paper's on the
  expected count: the median difference is 0.91 of 15. It disagrees on the all-state mass: P(all 15)
  exceeds 0.5 in 35 items under the paper's task and in 16 under the four-step task. §4.1's criteria are
  about the mass on the cell of *all* and whether the mode lies in it. The numbers are printed by an
  audit, not by a notebook cell, so the paper could state the fact only qualitatively. The agent
  recommends keeping R2 in the record and out of the paper.
- **Not an obstacle.**
  - Their scale is a count of 15, which maps onto the architecture directly: n = 15, θ_L = log 29 < Z.
  - The give-a-number prior is a spread of individual best guesses, not any individual's prior. Xiang
    et al. raise the same caveat about their own aggregate, so it does not tell the two datasets apart.
- **What leaving them out costs.**
  - Their priors are not Beta, and §4.1's H1 is global over its domain. Whether H1 holds on those 90
    priors is untested, which is outside the Beta(α,1) plane.
  - Their comprehension data bear directly on §1.3's point about prior insensitivity, which §4.1.5's
    override law addresses only qualitatively.
  - Running them would need a code change: a new cell, and their data vendored as Xiang et al.'s are.
- **The user's reason for Xiang et al.'s data:** they carry more unexpected patterns.

**Proposed §4.1.1 text** (not applied; the Degen bullet depends on Q66):

> ### 4.1.1 Set-up
>
> - **Two comparison states.**
>   - \(q_{\mathrm{lit}}\), obtained from \(\varphi_S=\ell_0-\varphi_L\), is the baseline of both shift criteria. The mode shift criterion compares the settled mode with the mode of \(\ell_0\), which under *some* is \(q_{\mathrm{lit}}\)'s mode; the mass shift criterion compares \(q_H\)'s mass on the cell of *all* with \(q_{\mathrm{lit}}\)'s (§4.1.2; nbtc 4, Parts C and D). It is a state of this network: the field it settles to with the utility level disconnected and the situation level keeping no prior of its own, \(\theta_u=0\) and \(\sigma_S\to\infty\). That it is one rests on the stipulated placement of \(\ell_0\) in \(g_L\) (§3.2).
>   - The tempered control, \(\tfrac12(\ell_0-\varphi_L)\) at \(\theta_u=0\) and the model's \(\sigma\), is the state from which learning starts, \(\theta_u(0)=0\), a stipulation (§3.4). It splits \(\Delta_{\textit{some}}\) into the tempering's share, from \(q_{\mathrm{lit}}\) to the tempered control, and the utility level's, from the tempered control to the settled field (nbtc 4, Part C). Its temperature, one half, follows from the stipulated unit variances (§3.3).
> - **Two choices of baseline, both stipulated.**
>   - *\(q_{\mathrm{lit}}\) rather than the tempered control.* The tempered control already includes the situation level's own prior term, part of this network's inference and of no RSA listener's. Measured from it, a shift would credit the network with the utility level's share only, and leave out the tempering's share, which takes either sign (§4.1.4). \(q_{\mathrm{lit}}\) is also the one comparison state with a counterpart in RSA (below).
>   - *\(q_{\mathrm{lit}}\) rather than the base world prior.* The shift criteria ask what inference does beyond the literal meaning. Measured from the prior, a shift would include the entry's own exclusion, which literal conditioning produces with no pragmatic contribution. Under *some* the two baselines nearly coincide, since the entry excludes only the cell of the count 0: the mode of \(\ell_0\) is \(q_{\mathrm{lit}}\)'s mode, and their masses on the cell of *all* agree in the table of §4.1.4 to the fourth decimal under four of the five priors, and are 0.0479 against 0.0504 under \(\mathrm{Beta}(1,1)\). The choice matters where the entry excludes more. §4.2 judges its H1 against the elicited prior instead, because that H1 asks whether belief moves toward an extreme, and literal conditioning is part of that movement.
> - **What calling \(q_{\mathrm{lit}}\) "the literal listener" entails.**
>   - The name makes \(q_{\mathrm{lit}}\) the counterpart of RSA's literal listener \(L_0\) (§1.2), and carries three stipulations:
>     - \(\ell_0\) plays the part of RSA's world state prior \(P(s)\) (§3.2).
>     - "Literal" means the entry applied to the prior at finite \(\Lambda\): a softened truth set, which coincides with \(L_0\)'s hard one only as \(\Lambda\to\infty\) (nbtc 4, Parts B and C).
>     - Through the override stipulation, the literal meaning is itself defeasible: a sufficiently concentrated prior overrides the entry (§3.2; §4.1.5).
>   - Contrast with RSA and wRSA. \(L_0\) excludes the states outside the truth set outright, so no prior overrides a literal meaning. Wonky-world RSA makes the prior defeasible against the utterance, through a latent choice between the elicited prior and a uniform fall-back that only the pragmatic listener reasons about (§1.3; Degen et al., 2015). Here the direction is reversed: the entry is defeasible against a fixed prior, and nothing in the network revises the prior.
>   - Justification. \(q_{\mathrm{lit}}\) is what this network computes with its pragmatic part removed, so shifts measured from it are the network's own contribution. It coincides with \(L_0\) in the limit, which keeps the mass criteria comparable with RSA's. And in every probabilistic account the literal listener is computed from a prior and a stipulated semantics, not measured; the baseline is a modelling construct, and a shift claim is relative to it (cf. §2.5).
> - **The lexical strength.** \(\Lambda=512\), because all entries hold under all five base world priors there (nbtc 4b). At \(\Lambda=8\), diffuse base world priors override *no* and *all*, so a result there would combine lexical override with the criteria.
> - **The five base world priors.**
>   - \(\mathcal N(0,1)\) in \(\zeta\), that is, \(s\) logit-normal: the stipulated default, symmetric about the scale's midpoint, unimodal, and positive at every node (§3.2; nbtc 4, Part D).
>   - \(\mathrm{Beta}(1,1)\), flat in \(s\), which is not flat in \(\zeta\) (nbtc 4, Part D).
>   - \(\mathrm{Beta}(1,3)\) and \(\mathrm{Beta}(3,1)\), a pair of skewed priors, low and high, each the other's mirror image under \(s\mapsto1-s\).
>   - \(\mathrm{Beta}(64,1)\), read as delta-like: [the existing bullet from §4.1.4, unchanged]. It is the case in which the literal listener's mode lies inside the cell of *all*, where RSA's prior insensitivity bites (§1.3), and the only row in which the architecture changes the mode position outcome that literal conditioning gives (§4.1.4).
>   - §4.1.5's \(\mathrm{Beta}(\alpha,1)\) plane extends the last row along the axis of concentration.
> - **Why no elicited priors here.** [Q66: R1 alone; R1 with the cost stated; or the user's own wording.] The elicited priors of Degen et al. (2015) are not used. Their own result is that listeners do not interpret with the elicited prior when *some* meets an extreme prior, and those high-prior items are where §4.1's criteria are decided. This architecture's \(\ell_0\) is fixed, so entering their prior as \(\ell_0\) would stipulate, for exactly those items, the identification their data argue against (cf. §2.5). Elicited priors enter only in §4.2, whose data, Xiang et al.'s (2022), carry more unexpected patterns, among them the asymmetry between the two absolute classes (§4.2.4). Whether H1 holds on elicited priors outside the \(\mathrm{Beta}(\alpha,1)\) family is not tested.
> - The settled field \(\varphi_S^\ast\) is read two ways (§3.6) … [unchanged]
> - RSA and wonky-world RSA are analytic baselines … [unchanged]

§4.1.4 loses its first two bullets.

**Q66.** Which reason for not using Degen et al.'s priors goes into the paper:
- (a) R1 alone;
- (b) R1 together with the cost: that H1 is not tested on elicited priors outside the Beta family;
- (c) the user's own wording, including the practical reason.

The draft uses (b).

**Q66 answered (2026-09-30).**

> From what I see, I think the principled reason is that I don't agree with how their data for the prior is collected. If each participant gives one number on the slider, then that, under the reasons given in section 2, likely does not represent the true prior well. So instead of having to deal with the interpretations, we make a model-primitive evaluation instead.
> Also, can you tell me more about R2?

**R2, in more detail** (the repository's own files; `agent/audits/2026-09-30-degen-priors/`).
- **The four-step task.** Its experiment file (`experiments/1c_prior_fourstep`) asks four questions per
  item: the lowest number, the highest number, a best guess (each from 0 to 15), and a confidence
  rating.
- **What its smoothed prior is built from.** Its R script
  (`analysis/1c_prior_fourstep/rscripts/sinking-marbles.r`) keeps the best guesses only and smooths
  them exactly as the give-a-number prior is smoothed. The lowest, highest and confidence answers are
  discarded.
- **What the comparison therefore shows.** Both smoothed priors are the same kind of object: a
  distribution of one best guess per participant, pooled across participants. They differ only in the
  task that elicited the guess. The two agree on the expected count and disagree on the mass at the
  all-state, 35 items against 16 above 0.5.
- **Why, unknown.** One possibility is that a slider invites answers at its end, where a guess typed
  after a stated highest does not. That is conjecture, and nothing in the repository tests it.
- **What R2 bears on.** It is an instance, on Degen et al.'s own items, of §2.5's point that an elicited
  prior varies with the method that elicits it. The instance falls on the quantity §4.1's criteria turn
  on.

**Found while answering: the objection applies to Xiang et al.'s prior too.** Their Experiment 1 asks
each participant for one choice per image set, the most likely of the five images. The relative
frequencies across participants are the prior (their §2.1.2). That is a pooled distribution of single
responses, like Degen et al.'s, and Xiang et al. raise the pooling caveat themselves. **Q67:** how the
paper reconciles using Xiang et al.'s priors in §4.2 with this reason for not using Degen et al.'s in
§4.1.

**The user's ruling (R2-96).**

> We include R2 in our paper and we cite their repo for this. Our notebook doesn't need to print data that comes from elsewhere. We should add it to the background section on wRSA and add pointer to the background section for 4.1.1.

**Applied (2026-09-30).**
- **§1.3, *Wonky-world RSA*, two bullets after the definition.**
  - How the elicited prior is collected, and how λ and P(w) are fitted.
  - The repository's second elicitation: the task, the prior built from best guesses only, and the
    numbers of R2, cited as Degen (2019), the repository at commit 827ba46.
- **§4.1.1, now "Set-up",** as proposed above, with two changes:
  - The last bullet, "No elicited prior", gives the user's reason. The evaluation is model-primitive;
    Degen et al.'s priors are pooled from single responses, and an elicited prior varies with the task
    (§§1.3, 2.5). Its closing sentence gives the user's reason for Xiang et al.'s data.
  - "Agree to the fourth decimal" became "agree within 0.0001": Beta(3,1) reads 0.1367 against 0.1368.
- **§4.1.4** loses its two set-up bullets, Λ = 512 and the prior rows. Beta(64,1)'s delta-like reading
  moves into §4.1.1's prior list word for word.
- **References.** Degen, J. (2019), the repository, is added, marked with the audit that computes the
  quoted numbers.
- **agent.md §3.3** records the exception to the print rule.
- **Q67 stays open.** Xiang et al.'s prior is pooled from single responses too, so §4.1.1's reason also
  touches §4.2's data. The agent recommends saying so in §4.2.1's stipulation (a), with §4.2's results
  conditional on it. Not applied.

**Q67 answered (R2-97, 2026-09-30).**

> yes, add the caveat to 4.2.1.

Applied to §4.2.1's stipulation (a). It says:
- the stipulation carries the doubt that led §4.1 to use no elicited prior (§4.1.1);
- Xiang et al.'s prior is pooled from one response per participant, the most likely of the five images;
- Xiang et al. raise this caveat themselves (their §2.1.2), and a slider task gave nearly uniform priors
  on the same image sets;
- §4.2 takes the prior as ℓ₀ because comparing with their posterior data requires their prior, and
  every result is conditional on that identification.

**Round S4 closed (2026-09-30).**
- The working record is folded into `agent/history.md` §23.
- The decisions are A23 (which supersedes A20) and B14 and B15, with dated findings on B1, C6, C7, A15,
  A18, I6 and O13.
- **Carried to the Sections 5–6 round:**
  - T5-3 to T5-8;
  - T6-2;
  - R3-T1 to R3-T4 and R3-T6 to R3-T9;
  - T5-1, T5-2, K12, K15, K16 and T6-1.
- **Still open:**
  - Q58: the flip audit's F3 and F4;
  - S4-d;
  - S4-e;
  - R2-90.

---

## 17. Round S5: Sections 5–6 (opened 2026-09-30)

### 17.0 Carried tasks
The tasks carried by §16's closing note: T5-1 to T5-8, T6-1, T6-2, R3-T1 to R3-T9 (R3-T5 on §§5–6 only),
K12, K15, K16, and the §6 half of S4-e. Still open beside them: S4-d and R2-90. The line numbers in the
older task texts are from earlier baselines; each site is re-anchored when its task is specified.

### 17.1 The flip audit in §4.2 (the user, 2026-09-30)

> Add a subsection to 4.2 reporting the flip audit results. Then add a pointer to this new subsection in 4.2.1 under the entry relevant. If the notebook needs to print it, then open a task for the notebook.

**Q58 settled (R2-98).** The flip findings go to §4.2 now. F2 and F5 are already there (§4.2.1, the
antonym relation; nb appdx. F §8, block F.12). F1, F3 and F4 form the new subsection.

- **S5-1 (outline; applied 2026-09-30).**
  - §4.2.6, *The antonym flip*, is appended after §4.2.5, so no subsection is renumbered. It covers:
    - the flip and its control: F1, with the prior mirror;
    - each class against its own truth judgements: F3, with \(R^2\) by class and by adjective;
    - the direction of the departure: F3's mean positions;
    - the flip read through the antonym: F4;
    - what the departure is bound to, and that the data cannot separate it further;
    - what it means for the architecture: F5's exact flip, direction only;
    - the caveats.
  - §4.2.1's antonym-relation entry gains a third sub-bullet pointing to §4.2.6.
  - A bracketed marker heads §4.2.6 until S5-2 is applied.
  - §4.2.4's antonym-relation bullet gains a pointer to §4.2.6 (the user, 2026-09-30: "yes, add the pointer in 4.2.4 too").
  - §4.2.6 gains pointers to nb appdx. F §9 on the four bullets that quote numbers (the user, 2026-09-30: "now add pointer to the nb in 4.2.6").
- **Not carried over from the audit.**
  - F3's architecture-side numbers (literal listener 3.44 and 3.36, full network 4.56 and 4.74) and
    the utility level's +1.12 and +1.38 come from the \(n=4\) Code Cell F, which A23 superseded.
    §4.2.6 compares only directions and points to §§4.2.4–4.2.5, whose numbers are current.
  - The reading of candidates (a) and (b) stays with T5-7: §4.2.6 points to §5.2 and takes no position.
- **S5-2 (notebook; applied 2026-09-30, see the note below).** The notebook must print these numbers. R2-96's exception does not apply
  here:
  - the empirical literal listener and the flipped complement are this paper's constructions;
  - they are built on data that Code Cell F already loads;
  - R2-94 set the precedent, when F.12 was added for F2.

  The task:
  - Code Cell F gains block F.13, `flip_report()`, called after `antonym_report()`; the docstring
    becomes "thirteen blocks". It prints:
    - (a) the prior mirror over the maximum–minimum pairs (largest difference);
    - (b) the empirical literal listener against Experiment 3, by class and image type and by
      adjective: \(R^2\), the mean positions (prior, empirical literal listener, data), and the
      posterior minus the empirical literal listener;
    - (c) \(R^2\) through the flip, both ways, over the antonym pairs, beside each class's own.
  - The audit script `agent/audits/2026-09-30-antonym-flip/flip.py` is the reference: F.13 must
    reproduce its output.
  - The mean data positions must agree with those F §4 already prints.
  - nb appdx. F gains §9, *The antonym flip*, with findings only and no position, and a
    table-of-contents entry in cell 0.
  - Run on a scratch copy with `runnb_tb.py`. Every earlier output must stay identical.
  - Check every number in §4.2.6 against F.13's print, then remove §4.2.6's bracketed marker.
  - Until then, §4.2.6's numbers are class (e) (`agent/agent.md`).
  - Done together with the next code change, as S4-F4 was.

**S5-2 application note (2026-09-30).**
- **Code Cell F.**
  - Gains `empirical_literal_listener()` and block F.13, `flip_report()`, called after
    `antonym_report()`.
  - The docstring now says "thirteen blocks", and the loader's comment names F.12 and F.13.
  - One departure from the specification: F.13 prints no prior mean positions. Nothing quotes them,
    and the cell prints only what is quoted.
- **nb appdx. F.**
  - Gains §9, *The antonym flip*: findings only, ending "This appendix offers no account of it."
  - Cell 0's table of contents gains §9's entry.
  - §8's "Block F.12 is the one place…" becomes "Blocks F.12 and F.13 are the only places…".
- **Run** on a scratch copy with `runnb.py` from the repository root: RUNNER OK, 0 error outputs,
  8 figures, 15/15 checks, 915 s.
  - Against HEAD, cells 9 and 25 differ in timings only.
  - Code Cell F gains F.13's 35 lines and changes no earlier line.
  - The run was carried back to `main.ipynb`.
- **Checks.**
  - F.13 reproduces the audit's output to every printed digit.
  - Its data positions (4.92, 4.83, 3.59, 4.42) agree with F.4's.
- **Corrections to §4.2.6.**
  - Two numbers in the draft were differences of rounded values. F.13 prints +0.30 for *spotted*
    (the draft had +0.29) and −0.03 for *closed*, so the maximum range is 0.03 to 0.13 (the draft
    had 0.04). Both are corrected.
  - Every other number in §4.2.6 was checked against F.13's print, and the bracketed marker is
    removed.

### 17.2 Tasks from the agent's reading of §§5–6 (the user, 2026-09-30: "yes, record those as tasks")

Found on reading §§5–6 at commit 402f77e. Line numbers are that commit's.

- **S5-3. "Verdict" in §§5.3 and 5.5.** Three sites: line 664 ("The implicature verdict arrives
  early"), line 665 ("a verdict that does not depend on an increasingly costly gain") and line 679
  ("the early verdict and the costly asymptote"). §4 no longer uses the word. Each is restated with
  the criterion it means, named (with T5-3).
- **S5-4. "Commitment 7" in §5.3** (line 664) is a stale reference. The only item 7 in the outline is
  §2's "Learning a relationship between levels" (line 217). The sentence means the growth of the cost
  of inference with the learned gain; the specification finds the place that now states it (§3.4, or
  nb appdx. G) and points there.
- **S5-5. §5.6, *Numerical substrate*: the scale-class \(R^2\) and \(Z\)** (line 688). "Less
  sensitive" is replaced by §4.2.2's half-width figures: the maximum class reads 0.992 to 0.993 at
  every \(Z\) from 5 to 10; the minimum class 0.418 at \(Z=5\), 0.456 at \(Z=6\) and 7, and
  0.459 and 0.460 at \(Z=8\) and 10 (nb appdx. F §3).
- **S5-6. §5.6, *Numerical substrate*: the criteria and \(Z\)** (line 688). "The position criteria
  and the conjunction therefore depend on \(Z\)" is restated with §4.1's finding: H1 is supported
  over its whole domain only at \(Z\le6\), and H0 holds over most of the domain from \(Z=7\)
  (§16.8). "The conjunction" goes with T5-3. To be specified together with S4-e.
- **S5-7. §5.6: "a useful lower range near \(K=61\)–81 at \(Z=6\)"** (line 689) is checked against
  what `main.ipynb` prints, and gets its pointer. If no cell prints it, the sentence is class (e).
- **S5-8. §6 item 4** (line 727). "At \(n=4\), the two absolute entries differ only on the even width
  coordinate" becomes "at every \(n\) of the ladder" (§4.2.5, parity). "The maximum class is fit by a
  hard entry, whereas the minimum class requires finite lexical strength and remains poorly fit" is
  restated with the located fit of §4.2.2. With T6-1.
- **S5-9. §6 does not mention the antonym relation or the flip.** Whether the conclusion should (the
  contradicted prediction of §4.2.1, and §4.2.6's departure of the minimum class) is a question for
  the user when §6 is specified.
- **S5-10. §0 item 3's pointer** (line 33): "see §§3.5 and 4.2.4" for the parity link. Parity now sits
  in §4.2.5. A pointer fix outside §§5–6, applied with this round.

### 17.3 §5.2, *Interpretation of the scale-class comparison* (specified 2026-09-30; not applied)

**Tasks covered:** T5-4, T5-6, T5-7, T5-8. Lines 636–644 at commit 97f300d.

**What is wrong with the current text.**
- Bullet 1 (line 638): "No position is taken on H1. The comparison uses one value of \(n\)…". "H1" is
  now Conjecture I (T5-4), and \(n\) is swept (T5-8).
- Bullet 3 (line 640): "nearly constant displacement… overshoots the observed displacement by 0.97 for
  shapes and 0.32 for artefacts". Both figures are from the \(n=4\) Code Cell F that A23 superseded.
  The displacement is now \(+0.58\) and \(+0.83\), so it is not nearly constant, and the full network
  lies \(+0.65\) and \(+0.03\) from the data (block F.10 (d)). The causal judgement has to be
  rewritten, not renumbered (T5-8).
- Bullet 4 (line 641): "already combines a fixed semantic threshold \(\theta_L\) with free-energy
  inference" presents \(\theta_L\) as a convention the architecture carries (T5-6).
- Bullet 5 (line 642): "stipulated \(n=4\)… A grid search brackets an optimum rather than locating it
  exactly" (T5-8).
- Bullet 6 (line 643): the \(\theta_L\)/\(\theta_A\) separation stands alone; T5-7 attaches the flip
  conjecture to it, and §4.2.6 already points here.

**Proposed text** (replaces lines 638–644; seven bullets become six, each with a lead).

> - **Conjecture I.** No position is taken on it. The comparison sweeps \(n\), but only across runs: the architecture clamps \(\varphi_L\), so no run varies a predicate's atomicity, and how stably a predicate fixes \(n\), which is what Conjecture I concerns, is not a quantity of any run (§4.2.1). What the sweep reports is where each class's fit lies in \((n,\Lambda)\). The maximum class is bounded from above in neither. The minimum class's full-network fit lies at the smallest \(n\) of the ladder, with a finite \(\Lambda\) of 23.11 (§4.2.2). This difference between the classes is reported and is not read for or against the conjecture, for three reasons. The minimum class is poorly fitted, at \(R^2=0.456\). Its literal listener, the read-out on which H1 is judged, leaves \(\Lambda\) flat over the searched range. And the result depends on commitments a later phase may revise, among them the one \(\theta_L\) that fixes both endpoints.
> - **The maximum class.** Both read-outs reach \(R^2=0.993\), and every \(\Lambda\ge16\) reads 0.992 at every \(n\) (§4.2.2). The data are consistent with the hard entry of the \(\Lambda\to\infty\) limit. They put a lower bound on \(\Lambda\) and do not fix \(n\). The result does not independently show that the threshold is anchored at an endpoint: partition R1 gives the degree-zero image the endpoint's cell by stipulation (§4.2.1).
> - **The minimum class.** The misfit is concentrated under shapes. Under artefacts the full network reaches \(R^2=0.879\) and lies \(+0.03\) from the data in mean scale position. Under shapes it reaches 0.094 and lies \(+0.65\) above them (§4.2.4; nb appdx. F §6). The utility level's displacement from the tempered control is \(+0.58\) under shapes and \(+0.83\) under artefacts, where the data lie \(-0.08\) and \(+0.80\) from that control (§4.2.5). The current interpretation is that the utility level's displacement accounts for the data under artefacts and overshoots them under shapes, where the elicited prior is concentrated at degree zero: 0.923 of its mass at position 1, against 0.461 under artefacts (nb appdx. F §4). The data's own departure from their truth judgements is likewise smaller under shapes, \(+0.30\) against \(+0.78\) (§4.2.6). This is a qualified causal judgement about the present implementation, not an established result.
> - **Semantic convention and scale structure.** Xiang et al. argue that Bayesian reasoning must be combined with semantic conventions about thresholds. In the architecture, the endpoint orientation they attribute to convention is not an addition: it is the scale structure, whose entries are anchored at the two ends of the closed scale as the Voronoi cells of the counts \(0\) and \(n\) (§§3.2–3.3, 4.2.1). \(\theta_L\) itself is not a convention; it is fixed by the atomicity \(n\). The models set their thresholds by different means, so no statistic of theirs is set beside these (§4.2.1). The broader value of the comparison is architectural: it locates what the scale structure reproduces without a threshold being inferred, the maximum class's profile, and what it does not, the minimum class and the relation between antonyms.
> - **What limits the inference.** \((n,\Lambda)\) are fitted per class and are the only fitted quantities in the paper. Every result is conditional on stipulations (a) to (c) and on partition R1 (§4.2.1). The fit is located to a band of 0.005 in \(R^2\), and only an interior coordinate is bounded on both sides by the data: of the four located coordinates of the full network, only the minimum class's \(\Lambda\) is interior, and its \(n\) lies at the ladder's end (§4.2.2). The minimum class's fit also depends on the grid half-width below \(Z=6\): 0.418 at \(Z=5\), and 0.456 to 0.460 from \(Z=6\) to 10 (§4.2.2).
> - **The flip, and a separation of thresholds.** With one \(\theta_L\), the architecture's flip is exact: a minimum adjective's truth region is exactly its maximum antonym's excluded region. Experiment 2 contradicts this, and the minimum class's posterior departs from its own truth judgements where the maximum class's does not (§§4.2.1, 4.2.6). The conjecture offered here is that the minimum-class asymmetry arises at the flip, the step by which a minimum-standard entry is the complement of an endpoint read in reverse, through a mechanism the present architecture does not contain. A candidate for that mechanism is a next phase that separates the lexical threshold from an alternatives-level threshold, with \(\theta_L\) for one endpoint and \(\theta_A\) for the other. On one physical scale, a maximum adjective's cut and its minimum antonym's are then two cuts at the same end, and a region between them, judged neither, becomes representable. This is a design intuition, not a derived commitment. Whether the separation is the mechanism the flip calls for cannot be known before that implementation is built, and the data cannot separate the flip from the minimum standard (§4.2.6). In the present implementation the reflected O corner, \(\{1\}\), is as representable as \(\{0\}\): one \(\theta_L\) fixes both endpoints, and the reflection \(s\mapsto1-s\) leaves the architecture unchanged. That symmetry need not survive the separation.

**Where each number is printed.**
- 0.456, 0.993, 0.992, 23.11, the flat \(\Lambda\) of the minimum class's literal listener, the band of
  0.005, the half-width figures: §4.2.2 (nb appdx. F §§3–5).
- 0.879 and 0.094: §4.2.4 (block F.10 (c)).
- \(+0.58\), \(+0.83\), \(-0.08\), \(+0.80\): §4.2.5 (block F.10 (d)).
- \(+0.65\), \(+0.03\) ("model − data"): block F.10 (d). New to the outline.
- 0.923 and 0.461 (the prior's mass at position 1): block F.4. New to the outline.
- \(+0.30\), \(+0.78\): §4.2.6 (block F.13 (b)).

**Not placed here.** T5-5 (the sweep against a model in which \(n\) varies) stays with §5.6, as its task
says; §4.2.1 already states it as future work.

**Questions.**
- **Q68. Conjecture I.** The draft reports the difference between the classes (no upper bound on
  \(\Lambda\) in the maximum class; a finite \(\Lambda\) in the minimum class) and does not read it for or
  against the conjecture. §5.7's last bullet calls a finite \(\Lambda\) a prediction of the conjecture for
  "predicates whose thresholds depend on information not supplied by the scale". A minimum-standard
  adjective's threshold is at its own zero point, which the scale does supply. Should §5.2 say (a) nothing
  more than the draft does (the agent's recommendation), or (b) that the direction is the one Conjecture I
  would lead one to expect?
- **Q69. The minimum class.** The old causal judgement (a nearly constant displacement causes the misfit)
  no longer holds. The draft's replacement is narrower: the utility level's displacement accounts for the
  data under artefacts and overshoots under shapes, where the prior is concentrated at degree zero. Is that
  the judgement the paper should make, or should §5.2 state the numbers and make no causal judgement?
- **Q70. "of the four located coordinates of the full network, only the minimum class's \(\Lambda\) is
  interior".** This is the agent's count from §4.2.2 (maximum: \(n\) flat, \(\Lambda\) band at the edge;
  minimum: \(n\) at the ladder's end, \(\Lambda\) interior). *Checked 2026-09-30 against block F.3's labels: correct for the full network
  (maximum: \(n\) flat, \(\Lambda\) band at the edge; minimum: \(n\) at the ladder's end, \(\Lambda\) interior). The
  literal listener's \(n\) in the minimum class is also interior (9, band 9 to 11), which the sentence does
  not cover. Closed; no ruling needed.*
- **Q71. The O-corner sentence** says the reflection "leaves the architecture unchanged". Side quest O9
  found the reflection exact with \(\mu_u\) the one asymmetry. Keep the sentence as it is (it was placed by
  S3-7), or add "apart from \(\mu_u\)"?

### 17.4 A new §5.1 (the user, 2026-09-30; opened, not yet specified)

> Before I answer your Q68, 69, and 71, I want to specify a discussion we want include in section 5. This new discussion should take numbering 5.1 and move every current subsections backward. To start, I want to first ask three questions:
>
> 1. are {0,1} and {1,0} isopmorphic and homeomorphic in Boolean space? If yes, what map(s) are they isomorphic on?
> 2. are [0,1] and [1,0] isomorphic and homeomorphic in Real number space? If yes, what map(s)?
> 3. what is the algebraic relationship between {0,1} and [0,1]?

- **Consequence for numbering.** The present §§5.1–5.7 become §§5.2–5.8. Every task in §§17.0–17.3 names
  the present numbers; they are renumbered, with the outline's pointers into §5, when the new §5.1 is
  applied. Until then this record keeps the present numbers.
- **Q68, Q69 and Q71 stay open** until the new §5.1 is specified.
- The three questions are answered in the conversation; the content of the new §5.1 awaits the user.

**The user's idea for the new §5.1 (2026-09-30, verbatim).**

> I have a vague idea about what I want to say, but I am not fluent in topology enough to articulate clearly, so I will need your aid on that. My rough idea is that, given we know the both the truth-conditional ({0,1} and {1,0}) and the scale([0,1] and [1,0]) are homeomorphic by complementation, we can locate the observed asymmetry to a structure that is not preserved by the homeomorphism.

The agent's articulation is given in the conversation and is not yet a specification.

### 17.5 The new §5.1 specified (2026-09-30; not applied)

**The user's instruction (verbatim).**

> include both framings; list the candidates, take no position in section 5.1.  My understanding is that a model only needs one to predict the asymmetry, but nothing stop a model from having both.In section 5.2(the current section 5.1), we introduce the alternatives level proposal and identify it as one resolution to the asymmetry mentioned in 5.1.

**Tasks.**
- **S5-11.** The new §5.1, as proposed below.
- **S5-12.** Renumbering: the present §§5.1–5.7 become §§5.2–5.8. Every pointer into §5 in the outline
  is moved with them (among them §4.2.2's "(§5.2)", §4.2.6's "taken up as a conjecture in §5.2", and
  §0's "(see §5.5)"), and so are the task labels of §§17.0–17.3.
- **S5-13.** The alternatives-level section (the present §5.1, to be §5.2) is introduced as one
  resolution of §5.1's asymmetry. Specified with that section's block.
- **T5-7 is absorbed by S5-11.** The conjecture that the asymmetry arises at the flip, and the
  \(\theta_L\)/\(\theta_A\) separation as a candidate, are now the new §5.1's argument and its second
  candidate. §17.3's sixth bullet shrinks to one sentence pointing to §§5.1–5.2.
- **The O-corner sentence** moves from the scale-class section to the new §5.1, where the symmetry is
  stated. Q71 moves with it.

**Terms the proposed text fixes.**
- *Negation*, \(\neg\): the map on truth values exchanging 0 and 1.
- *Reflection*, \(R\): \(s\mapsto1-s\) on the scale.
- *The flip*: the map on entries, \(\chi\mapsto\neg\circ\chi\circ R\). §4.2.6 already uses the word
  this way.
- "Complementation" is not used for any of the three, because it would name all of them.

**Proposed text.**

> ## 5.1 The antonym asymmetry and what the flip preserves
>
> - **Two reversals.** The truth values and the scale each have a reversal. On \(\{0,1\}\) it is negation, \(\neg\), which exchanges 0 and 1. On \([0,1]\) it is the reflection \(R\colon s\mapsto1-s\). \(\{0,1\}\) is the two-element Boolean algebra, and negation is the one map that carries it onto its dual, in which conjunction and disjunction change places, as do 0 and 1 (Givant & Halmos, 2009). The scale is not a Boolean algebra: it is a chain in which only 0 and 1 have complements. Many maps reverse its order, and \(R\) is the one among them that also preserves distances and midpoints. Each reversal is a homeomorphism, a map continuous in both directions, provided that every set of truth values counts as open.
> - **The flip.** A lexical entry assigns a truth value to each degree, so it is a map \(\chi\) from the scale to the truth values. The flip sends \(\chi\) to \(\neg\circ\chi\circ R\): reverse the scale, then negate. In the architecture, a minimum adjective's entry is its maximum antonym's entry, flipped, at every \(n\) (§4.2.1).
> - **The architecture is symmetric under the flip.** The grid and its measure are unchanged by \(R\), the two columns of the utility basis have definite parity (nb appdx. C), one \(\theta_L\) fixes both endpoints, and a minimum item's elicited prior is its antonym's reversed (§4.2.6). A minimum item is therefore its antonym's item, reflected, under the complementary entry. One consequence is that the reflected O corner, \(\{1\}\), is as representable as \(\{0\}\). Two things are not mirrored. One is \(\mu_u\), the terminating prior, whose sign does not reach the belief here (§4.2.5). The other is the pair \((n,\Lambda)\) fitted per class, which belongs to the comparison and not to the architecture (§4.2.2).
> - **The argument.** Whatever a model computes from structure the flip preserves, it computes for a flipped item as the flip of what it computes for the original. A model symmetric under the flip therefore cannot treat a maximum adjective and its minimum antonym differently, except in ways the flip itself carries over. An asymmetry observed between the two is thereby located: it rests on some structure the flip does not preserve. That the flip is a homeomorphism says little by itself, because a homeomorphism preserves only which sets are open. The argument's force comes from how much more \(R\) preserves: distance, midpoints, uniform measure, and the order up to a consistent reversal. Few structures are left to look at.
> - **Which asymmetry.** §4.2 found two.
>   - The minimum class's posterior departs from its own truth judgements, and the maximum class's does not (§4.2.6). This asymmetry does not require a broken symmetry. The flip does not preserve the size of a truth region: it sends a region of measure \(m\) to one of measure \(1-m\). A maximum adjective keeps the endpoint's cell, and literal conditioning leaves nothing further to settle. Its flip keeps everything but one cell. The architecture, whose flip is exact, produces the direction of this asymmetry (§§4.2.4–4.2.5).
>   - The truth regions of a maximum adjective and its minimum antonym are not complementary: some images are judged neither (§4.2.1). A model symmetric under the flip cannot produce this. It is the asymmetry the argument locates.
> - **First candidate: truth and falsity are not interchangeable.** Negation is a homeomorphism only if truth and falsity are treated alike. Suppose instead that only truth can be affirmed on finite evidence, so that \(\{\text{true}\}\) is an open set of truth values and \(\{\text{false}\}\) is not (Vickers, 1989 **[verify]**). A continuous entry then has an open truth region, and negation is not continuous, because the complement of an open region is closed. What can be affirmed as the negation of a region is the interior of its complement, and a region and that interior together omit the boundary between them. On a continuous scale, a maximum adjective, true at the endpoint alone, has a closed truth region with no interior, and its minimum antonym, true everywhere else, has an open one: the two are regions of different kinds. At a finite resolution the endpoint's region has a width, and so does the boundary that belongs to neither adjective. The architecture's grid makes every cell both open and closed. That erases the distinction, which is why its flip is exact.
> - **Second candidate: the two cuts are not mirror images.** \(R\) sends a cut at \(t\) to a cut at \(1-t\). With one \(\theta_L\), a maximum adjective's cut and its minimum antonym's are reflections of each other, so on one physical scale they are the same cut seen from its two sides. If the two cuts are fixed separately they need not coincide, and the degrees between them belong to neither adjective. This candidate changes nothing about truth values.
> - **How the candidates relate.** Either suffices for a gap between antonyms. The first places the gap at the boundary and gives it the width of the resolution. The second gives it whatever width separates the cuts. Nothing prevents a model from having both: two separate cuts are two open regions with a region of positive width between them.
> - **What the data add.** The gap comes from the minimum adjective, whose judged truth falls off toward the shared endpoint, while the maximum adjective is judged true at the endpoint image only. The gap spans several positions and is wider under artefacts (§4.2.1). Neither candidate predicts its width. *Full* and *empty*, both maximum-standard, are related by \(R\) alone, without negation, and they lie near the contraries the architecture predicts (§4.2.1). Every minimum adjective in the data has a maximum antonym on the same images, so the data cannot separate the flip from the minimum standard (§4.2.6).
> - **No position is taken** between the candidates. §5.2 introduces an alternatives level and identifies it as one resolution of the asymmetry.

**Status of each claim.**
- *Standard mathematics, no simulation needed:* negation as the isomorphism of the two-element Boolean
  algebra onto its dual; the unit interval as a chain with only 0 and 1 complemented; \(R\) as the one
  order-reversing map that is also an isometry; continuous maps into the two-point space with only
  \(\{\text{true}\}\) open being exactly the indicators of open sets; an open set and the interior of
  its complement omitting exactly the boundary.
- *The architecture's symmetry:* the entries' flip is printed (block F.12 (a)); the mirrored priors are
  printed (block F.13 (a)); the sign of \(\theta_u^\ast\) not reaching the belief is printed (block F.10
  (c)). The basis columns' parity is decision O9's finding 1 (\(Rb_1=-b_1\), \(Rb_2=+b_2\)); its pointer
  to nb appdx. C is to be checked at application. O9's \(7.11\times10^{-15}\) is class (e) and is not
  quoted.
- *"The architecture produces the direction of this asymmetry":* §4.2.5's displacements (block F.10
  (d)).
- *The data sentences:* §4.2.1's sums and block F.12 (c).

**New citation.** Vickers, S. (1989). *Topology via logic*. Cambridge University Press. It is the
agent's candidate for the reading of open sets as affirmable properties, from the agent's knowledge of
the literature and not checked against the source. Under §1.6 it enters the outline with **[verify]**
visible and enters the reference list only after the check. Givant and Halmos (2009) is already in the
list (the duality principle; the page is to be found at application).

**For the alternatives-level block (S5-13), the agent's observation.** The present §5.1 already says
that at one log-odds unit per level "complementation becomes an affine, order-reversing map
\(x\mapsto c-x\)", and lists "the reference point of the affine involution on the restricted domain" as
the first element that remains to be derived. In the log-odds coordinate \(R\) is \(\zeta\mapsto-\zeta\),
the case \(c=0\). An involution with \(c\ne0\) is a reflection about a point other than the scale's
midpoint, so the cut it produces is not \(R\)'s image of the original cut: this is the second candidate.
The alternatives level's unspecified reference point is therefore the place where its resolution of the
asymmetry would be fixed. To be confirmed by the user before it is written into S5-13.

**Questions.**
- **Q72. The user's understanding, made precise.** "A model only needs one to predict the asymmetry":
  the second candidate alone gives a gap of any width. The first alone gives a gap at the boundary whose
  width is the resolution's; on a continuous scale that is a single point. The draft says so under *How
  the candidates relate*. Is that the statement the paper should make?
- **Q73. The title.** "The antonym asymmetry and what the flip preserves", or another?
- **Q74. The citation** of Vickers (1989) for the first candidate: accept it as a **[verify]** entry, or
  state the first candidate without a citation?
- **Q71, restated.** The O-corner sentence now sits in the symmetry bullet, beside the sentence that
  \(\mu_u\) is not mirrored. That answers Q71 without a separate clause, if the user agrees.

### 17.6 The user's rulings on §17.5, and the citations verified (2026-09-30)

> Q72: confirmed.
> Q73: number this new section 5.0 instead and name it "locating the asymmetry between zero and one by elimination"
> Q74: confirmed. Citations looks good. Verify now.
> Q71: agreed.

**Amendments to §17.5 (R2-100).**
- **Number and title.** The new section is **§5.0, *Locating the asymmetry between zero and one by
  elimination***, headed as §3.0 is ("## 5.0 …"). The present §§5.1–5.7 keep their numbers.
- **S5-12 is withdrawn:** nothing is renumbered, and the task labels of §§17.0–17.3 stand as written.
- **Pointers that do change:**
  - §4.2.6's "is taken up as a conjecture in §5.2" becomes "§5.0";
  - the proposed text's last bullet reads "§5.1 introduces an alternatives level and identifies it as
    one resolution of the asymmetry";
  - §17.3's sixth bullet shrinks to a pointer to §§5.0–5.1.
- **S5-13** now names §5.1, the alternatives-level section, under its present number.
- **Q72:** *How the candidates relate* stands as drafted.
- **Q71:** closed. The O-corner sentence sits in §5.0's symmetry bullet, beside the sentence that
  \(\mu_u\) is not mirrored, and gains no further clause.

**Citations verified.**
- **Givant and Halmos (2009)**, read in `agent/literature/Halmos&Givant_2009.pdf`.
  - Chapter 4, "The Principle of Duality", pp. 20–22: the dual of a Boolean polynomial "results from
    interchanging 0 and 1, and at the same time interchanging ∧ and ∨", and the axioms come in dual
    pairs.
  - Chapter 12, Exercise 12, p. 100: a *dual isomorphism* is a bijection with
    \(f(p\wedge q)=f(p)\vee f(q)\), \(f(p\vee q)=f(p)\wedge f(q)\) and \(f(p')=f(p)'\).
  - The book does not state in one place that complementation is a dual isomorphism of an algebra onto
    itself. That follows from the De Morgan laws and the double-complement law, which it does state.
    That negation is the only such map on the two-element algebra is elementary: the only other
    bijection is the identity.
  - The in-text citation becomes "(Givant & Halmos, 2009, pp. 20–22, 100)".
- **Vickers (1989).**
  - *Bibliographic record:* verified against the publisher's title page and contents (the scan held by
    GBV, `gbv.de/dms/ilmenau/toc/21309293X.PDF`) and against the record of P. T. Johnstone's review in
    *The Journal of Symbolic Logic, 56*(3), 1101–1102: Steven Vickers, *Topology via logic*, Cambridge
    Tracts in Theoretical Computer Science, no. 5, Cambridge University Press, 1989, xiii + 200 pp.
    Chapter 2, "Affirmative and refutative assertions", runs from p. 5 to p. 11, under the summary "In
    which we see a Logic of Finite Observations and take this as the notion we want to study."
  - *Content:* **the book's own text was not read; no copy is available to the agent.** The claim is
    checked through a quotation in a secondary source (arXiv:cs/0007038, *Modal Logics for Topological
    Spaces*): Vickers defines "an assertion is affirmative iff it is true precisely in the circumstances
    when it can be affirmed"; affirmative and refutative assertions "are represented by opens and closed
    subsets, respectively"; affirmative assertions are closed under infinite disjunctions and refutative
    ones under infinite conjunctions.
  - *Not checked in the book:* whether Vickers states that the negation of an affirmative assertion is
    refutative, and whether he uses the two-point space with one open point. Both are standard facts
    (the complement of an open set is closed), so the proposed text no longer attributes them to him.
  - *Reference-list entry:* "Vickers, S. (1989). *Topology via logic* (Cambridge Tracts in Theoretical
    Computer Science, No. 5). Cambridge University Press. **[Record checked 2026-09-30 against the
    publisher's contents pages; chapter 2's content checked through a secondary quotation, the book's
    text not read.]**" The note is removed when the book itself is read (`agent/literature/`).

**Two bullets of the proposed text, reworded to cite only what was verified.**

> - **Two reversals.** The truth values and the scale each have a reversal. On \(\{0,1\}\) it is negation, \(\neg\), which exchanges 0 and 1. On \([0,1]\) it is the reflection \(R\colon s\mapsto1-s\). \(\{0,1\}\) is the two-element Boolean algebra. Its dual is the algebra in which conjunction and disjunction change places, as do 0 and 1, and negation is a dual isomorphism: it carries the algebra onto its dual (Givant & Halmos, 2009, pp. 20–22, 100). It is the only map that does, since the one other bijection of \(\{0,1\}\) is the identity. The scale is not a Boolean algebra: it is a chain in which only 0 and 1 have complements. Many maps reverse its order, and \(R\) is the one among them that also preserves distances and midpoints. Each reversal is a homeomorphism, a map continuous in both directions, provided that every set of truth values counts as open.

> - **First candidate: truth and falsity are not interchangeable.** Negation is a homeomorphism only if truth and falsity are treated alike. Suppose instead that an entry is affirmative in the sense of Vickers (1989, chap. 2): true precisely in the circumstances in which it can be affirmed on finite evidence. Affirmative assertions correspond to open sets, and refutative ones, those that can be refuted whenever they fail, to closed sets. Of the two truth values, then, only \(\{\text{true}\}\) is open. An affirmative entry has an open truth region, and negation is no longer continuous, because the complement of an open region is closed. What can be affirmed as the negation of a region is the interior of its complement, and a region and that interior together omit the boundary between them. On a continuous scale, a maximum adjective, true at the endpoint alone, has a closed truth region with no interior, and its minimum antonym, true everywhere else, has an open one: the two are regions of different kinds. At a finite resolution the endpoint's region has a width, and so does the boundary that belongs to neither adjective. The architecture's grid makes every cell both open and closed. That erases the distinction, which is why its flip is exact.

**Still open:** Q68 and Q69 (§17.3), and the agent's observation on the reference point \(c\) for S5-13
(§17.5). §5.0 is not applied.

### 17.7 Vickers (1989) read in the book (2026-09-30)

The user added `agent/literature/Vickers1989TopologyViaLogic.pdf` (a scan with no text layer, 211 pages;
untracked, as every file in that directory is). The agent read the title page, the copyright page, the
contents and pp. 6–9. This supersedes §17.6's "the book's own text was not read".

**Record.** Title page: *Topology via Logic*, Steven Vickers, Cambridge University Press. Copyright page:
"© Cambridge University Press 1989. First published 1989." ISBN 0 521 36062 5. Chapter 2, "Affirmative
and refutative assertions", begins on p. 5 and chapter 3 on p. 12.

**Content, each item read on the page.**
- **p. 6.** "An observation must be made in finite time, after a finite amount of work." On borderline
  cases: "If we say that for all borderline cases the assertion is false, then 'true' means 'affirmably
  true'. In the Venn diagram, this means that sets corresponding to truth are open." The definition: "An
  assertion is affirmative iff it is true precisely in the circumstances when it can be affirmed."
- **p. 7.** "On the other hand, we may count all the borderline cases as true, so that 'true' means
  'irrefutable' and the sets corresponding to truth are closed." The definition: "An assertion is
  refutative iff it is false precisely in the circumstances when it can be refuted." The example "Smith
  … is exactly six feet tall": "This is not affirmable, because we can never measure accurately enough…
  it is a refutative assertion".
- **pp. 7–8.** The example "Jones is between five foot eleven inches and six foot one": if Jones is
  exactly five foot eleven, "we shall never be able to do either. This is a boundary case. We can make
  the assertion affirmative or refutative by excluding or including the boundary cases, in other words by
  specifying whether 'between' means strictly or non-strictly between."
- **p. 8.** "negation transforms affirmative assertions into refutative ones and vice versa."
- **p. 9.** "Any disjunction, even an infinite one, of affirmative assertions is still affirmative", and
  "Any finite conjunction of affirmative assertions is still affirmative."

**What follows for §5.0.**
- Both points §17.6 listed as "not checked in the book" are now checked: the negation statement is on
  p. 8, and the open and closed sets are on pp. 6–7. The two-point space with one open point was not
  looked for, and the text does not attribute it to Vickers.
- The "exactly six feet" example is the case of a maximum adjective, true at one point of a continuous
  scale: refutative and not affirmable. The boundary-case passage is the strictness of a cut.
- **Reference-list entry, with no note:** "Vickers, S. (1989). *Topology via logic*. Cambridge University
  Press." The in-text citation carries pages: "(Vickers, 1989, pp. 6–8)".

**The first candidate's bullet, final wording** (replaces §17.6's):

> - **First candidate: truth and falsity are not interchangeable.** Negation is a homeomorphism only if truth and falsity are treated alike. Vickers (1989, pp. 6–8) distinguishes two readings of an assertion that is judged on finite observations. An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse, and an assertion with a boundary case becomes affirmative or refutative as the boundary is excluded or included. On this reading a maximum adjective and its minimum antonym are assertions of different kinds. On a continuous scale a maximum adjective is true at the endpoint alone. Like Vickers's example of a height of exactly six feet, it can be refuted and never affirmed, and its truth region is closed, with no interior. Its minimum antonym, true everywhere else, is affirmative, with an open truth region. In topological terms, only \(\{\text{true}\}\) is then an open set of truth values, and negation is not continuous. If each adjective is read affirmatively, what can be affirmed of each is an open region, and the two regions omit the boundary between them. At a finite resolution the endpoint's region has a width, and so does the boundary that belongs to neither adjective. The architecture's grid makes every cell both open and closed. That erases the distinction, which is why its flip is exact.

**Attribution in that bullet.** The first five sentences after the lead report Vickers. From "On this
reading" onward the application to adjectives, the two-point topology and the omitted boundary are this
paper's, and the last two are standard facts about open sets.

### 17.8 §5.2: the user's rulings on Q68 and Q69, and the final text (2026-09-30; not applied)

> Q68: do as you recommend. Mention the point about 5.0 with a pointer. However, a conclusion should be suspended until L is unlamped and this difference is viewed together with relative-class adjective.
>
> Q69: take (c) as you recommended. State the suspect but clarify that we do not have evidence to establish a causal claim.

**What the agent had put to the user on Q69, option (c):** state the pattern by image type, and that the
architecture has no means of making the utility level's contribution depend on the image type, without
saying that the prior's concentration is the cause.

**Final text of §5.2** (replaces lines 638–644 at commit 97f300d, and supersedes §17.3's proposal). Bullets
2, 4 and 5 are §17.3's, unchanged. Bullets 1 and 3 follow R2-101. Bullet 6 is shortened, because §5.0 now
carries the argument.

> - **Conjecture I.** No position is taken on it. The comparison sweeps \(n\), but only across runs: the architecture clamps \(\varphi_L\), so no run varies a predicate's atomicity, and how stably a predicate fixes \(n\), which is what Conjecture I concerns, is not a quantity of any run (§4.2.1). What the sweep reports is where each class's fit lies in \((n,\Lambda)\). The maximum class is bounded from above in neither. The minimum class's full-network fit lies at the smallest \(n\) of the ladder, with a finite \(\Lambda\) of 23.11 (§4.2.2). This difference is reported and is read neither for nor against the conjecture. The minimum class is poorly fitted, at \(R^2=0.456\), and the finite \(\Lambda\) appears only in the full network: the literal listener, the read-out on which H1 is judged, leaves \(\Lambda\) flat over the searched range. One observation may bear on the conjecture. Judged truth for a minimum adjective falls off toward the endpoint it shares with its antonym, which suggests that its cut does not sit at its own zero point (§5.0). A conclusion is suspended until \(\varphi_L\) is unclamped, so that \(n\) can vary within the model, and until this difference can be viewed together with the relative class, which the present inventory does not model (§4.2.1).
> - **The maximum class.** Both read-outs reach \(R^2=0.993\), and every \(\Lambda\ge16\) reads 0.992 at every \(n\) (§4.2.2). The data are consistent with the hard entry of the \(\Lambda\to\infty\) limit. They put a lower bound on \(\Lambda\) and do not fix \(n\). The result does not independently show that the threshold is anchored at an endpoint: partition R1 gives the degree-zero image the endpoint's cell by stipulation (§4.2.1).
> - **The minimum class.** The misfit is concentrated under shapes. Under artefacts the full network reaches \(R^2=0.879\) and lies \(+0.03\) from the data in mean scale position. Under shapes it reaches 0.094 and lies \(+0.65\) above them (§4.2.4; nb appdx. F §6). Measured from the tempered control, the utility level's displacement is \(+0.58\) under shapes and \(+0.83\) under artefacts, where the data lie \(-0.08\) and \(+0.80\) (§4.2.5). Under artefacts the data therefore lie at the full network. Under shapes they lie near the tempered control, as if the utility level contributed nothing. The architecture has no means of making the utility level's contribution depend on the image type. The suspect is the elicited prior, the one input of the model that differs between the two conditions. Under shapes it is concentrated at degree zero, with 0.923 of its mass at position 1 against 0.461 under artefacts (nb appdx. F §4), and the data's own departure from their truth judgements is likewise smaller there, \(+0.30\) against \(+0.78\) (§4.2.6). The comparison holds no evidence that establishes the prior as the cause. It rests on one contrast between two conditions, and the image types may differ in ways the prior does not record.
> - **Semantic convention and scale structure.** Xiang et al. argue that Bayesian reasoning must be combined with semantic conventions about thresholds. In the architecture, the endpoint orientation they attribute to convention is not an addition: it is the scale structure, whose entries are anchored at the two ends of the closed scale as the Voronoi cells of the counts \(0\) and \(n\) (§§3.2–3.3, 4.2.1). \(\theta_L\) itself is not a convention; it is fixed by the atomicity \(n\). The models set their thresholds by different means, so no statistic of theirs is set beside these (§4.2.1). The broader value of the comparison is architectural: it locates what the scale structure reproduces without a threshold being inferred, the maximum class's profile, and what it does not, the minimum class and the relation between antonyms.
> - **What limits the inference.** \((n,\Lambda)\) are fitted per class and are the only fitted quantities in the paper. Every result is conditional on stipulations (a) to (c) and on partition R1 (§4.2.1). The fit is located to a band of 0.005 in \(R^2\), and only an interior coordinate is bounded on both sides by the data: of the four located coordinates of the full network, only the minimum class's \(\Lambda\) is interior, and its \(n\) lies at the ladder's end (§4.2.2). The minimum class's fit also depends on the grid half-width below \(Z=6\): 0.418 at \(Z=5\), and 0.456 to 0.460 from \(Z=6\) to 10 (§4.2.2).
> - **The asymmetry between antonyms.** With one \(\theta_L\) the architecture's flip is exact, and Experiment 2 contradicts the complementary truth regions it predicts (§4.2.1). §5.0 locates that asymmetry and lists two candidates for it, and §5.1 proposes one resolution.

**What leaves §5.2.**
- The sentence on separating \(\theta_L\) from \(\theta_A\) ("A possible next phase would separate the
  lexical threshold from an alternatives-level threshold…") goes to §5.1 with S5-13, where the
  alternatives level is introduced as one resolution. §5.0's second candidate names no \(\theta_A\).
- The O-corner sentence goes to §5.0 (R2-100).

**Carried to the §5.7 block.** §5.7's last bullet ("Predicates anchored at their scale's endpoint should
behave like hard entries… This is a prediction of H1, on which this paper remains neutral") is renamed to
Conjecture I (T5-4) and is brought into line with the suspension above: as worded, it expects both
absolute classes to be hard, which the minimum class's finite \(\Lambda\) does not show.

**Not included.** The agent's remark that the data sit at the tempered control under shapes and at the
full network under artefacts, so that "the task is closer to literal judgement" (the user's intuition,
Q56) cannot be said of Experiment 3 as a whole. It was offered and not taken up.

**§5.2's specification is complete.** Q68, Q69, Q70 and Q71 are closed.

### 17.9 §5.1, *Specification of an alternatives level* (specified 2026-10-01; not applied)

**The user's ruling (verbatim, R2-102).**

> for 5.1, now the primary motivation should include both locality and asymmetry.

**Tasks covered:** S5-13, R3-T1, R3-T6, R3-T7, R3-T8, R3-T9, T5-1, T5-3 (the §5.1 sites), K12, K15,
K16, and R3-T5's sweep on §5.1. Lines 608–646 at commit 97f300d.

**The agent's observation on \(c\) (§17.5) is withdrawn as stated.**
- §17.5 said that the alternatives level's map \(x\mapsto c-x\) with \(c\ne0\) "is the second
  candidate", because the scale's reflection is \(\zeta\mapsto-\zeta\), the case \(c=0\).
- That conflates two coordinates. In §5.1, \(x\) is the log-odds *state* of an alternatives-level unit,
  the belief in one member of the pair against the other. \(\zeta\) is the log-odds *coordinate of the
  scale*. The level's map exchanges an entry with its kernel, so it is the level's counterpart of
  negation, not of the reflection \(R\).
- What stands: the flip is \(\neg\circ\chi\circ R\), and an alternatives level could break its symmetry
  on either factor: through its own threshold \(\theta_A\) (the second candidate), or through how its
  involution acts on truth values. Neither is derived. The proposed text therefore names \(\theta_A\)
  only, and adds a seventh item to *What remains to be derived*.

**Structure.** The five present subsections become six. *Binary branching and locality* is split: its
locality bullets go to the primary motivation, and the rest stay under a heading of their own.

| Present | Proposed |
|---|---|
| Primary motivation: a conditional complexity saving | **Primary motivation: locality and the asymmetry between antonyms** (new; R3-T1, R3-T6, S5-13) |
| Binary branching and locality | **Binary branching: one log-odds unit per level** (the remaining bullets; T5-3; R3-T7) |
| — | **What the proposal answers about alternatives** (new; K16) |
| Secondary motivation: consistent strengthening | **Secondary motivations** (the complexity saving, unchanged; consistent strengthening, T5-1) |
| What remains to be derived | the same, items 5 to 7 added (R3-T8, R3-T9, S5-13) |
| Status of the present gain | the same, with K15 and K12 |

**Proposed text.**

> ## 5.1 Specification of an alternatives level
>
> ### Primary motivation: locality and the asymmetry between antonyms
>
> - **The design.** Replace the flat three-member inventory with a cascade of complementary pairs. Each level holds a pair, and only a pair, of entries, each the kernel of the other (§3.4). Each level then contains one opposition, and the utility level requires one dimension, \(m=1\).
> - **Locality.** At \(m=1\), the plasticity rule is local (nb appdx. B). Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one cut per level, and one gain for the architecture. Two further routes stand beside it: giving each utility unit its own gain (Millidge et al., 2022), and approximating a shared weight by local means (Pogodin et al., 2021), whose transfer to units with different profiles is untested (§3.4).
> - **The asymmetry.** §5.0 locates the asymmetry between antonyms in structure the flip does not preserve. Its second candidate is that the cuts of a maximum adjective and its minimum antonym are fixed separately. An alternatives level is one resolution of that kind: it would separate the lexical threshold from an alternatives-level threshold, with \(\theta_L\) fixing one endpoint and \(\theta_A\) the other. This is a design intuition, not a derived commitment. The reflection would then no longer leave the architecture unchanged, and the equal representability of \(\{0\}\) and \(\{1\}\) need not survive (§5.0).
>
> ### Binary branching: one log-odds unit per level
>
> - A binary opposition can be represented by one log-odds coordinate. Complementation becomes an affine, order-reversing map \(x\mapsto c-x\), so no softmax normalization over alternatives is required.
> - Affine maps preserve the concavity proof if every new direction has a finite-variance anchor. An unanchored direction would remain flat.
> - The mass position criterion is already binary: \(q_H(\textit{all}\mid\textit{some})<1/2\) is equivalent to negative log-odds for the all-region against its complement. A level representing that opposition could report the criterion through the sign of one unit rather than through a global normalization.
> - This saving is partial. The cell log-odds still requires sums within the two regions unless the level directly represents the aggregate. The mass shift criterion also remains a comparison between two normalized beliefs and has no corresponding one-unit form.
> - What becomes of tilt and width (§3.5) is a conjecture, not a derived result. Within one level of three utterances, a single utility dimension either loses one of the two coordinates or fuses them in a ratio its column fixes (nb appdx. C §§5–6, 9). In a cascade, each opposition is carried by the log-odds unit of its own alternatives level. The conjecture is that tilt and width become patterns across those units: shifting the log-odds at the cut \(-\theta_L\) and at the cut \(+\theta_L\) towards the same end is a tilt, and shifting both outwards, or both inwards, is a change of width. Because the log-odds units are states inferred within the trial rather than learned gains, width would then be settled within the trial rather than fixed by a column. Whether the units' effects compose this simply depends on the items below that remain to be derived.
>
> ### What the proposal answers about alternatives
>
> - §1.6 puts four questions to any account that uses an alternatives set. The proposal's answers:
>   1. *Cardinality.* Exactly two members per level, an entry and its kernel. Two is both the minimum and the maximum.
>   2. *Every entry on the scale?* No. A level holds one pair, and the scale's other entries belong to other levels of the cascade.
>   3. *Selection.* By structure, not by context. The pair at a level is fixed by the level's domain, and the domain by the sign of the unit above it. What fixes the order of the cascade and the place of its cuts is not specified.
>   4. *Motivation.* The set is computed because one opposition per level is what a local learning rule supports, and, under the conditional argument below, because a cascade of binary cuts is the cheaper search.
> - [The comparison with Katzir (2007): Q78.]
>
> ### Secondary motivations
>
> - **A conditional complexity saving.**
>   - Treat scalar resolution as a negative search over the scale. Semantic content excludes a region, and pragmatic strengthening would exclude again within the remaining domain.
>   - The search space contains \(n+1\) distinguishable states. The inventory at a level determines the branching factor.
>   - A cascade of balanced binary cuts would resolve the scale in \(O(\log n)\) levels, provided that each level performs bounded work and cuts remain balanced at every depth. This is a conditional design argument, not a derived bound or an empirical result.
>   - The current inventory \(\langle\textit{no},\textit{some},\textit{all}\rangle\) does not demonstrate the logarithmic saving because its two cuts remove endpoint cells and leave the interior unresolved. An inventory containing *most*, whose threshold lies at the log-odds midpoint, is the first relevant test of a balanced interior cut.
> - **Consistent strengthening.**
>   - The mode position criterion is what the present architecture supplies: at \(Z=6\), H1 holds over its whole domain (§4.1.0). The settled field already determines a mode, subject to the further operation of locating it (§3.6). The shift criteria compare the settled belief with a constructed literal baseline and therefore require more machinery.
>   - The shift criteria are not met consistently. The utility level moves the settled mode downward only where the literal listener's mode lies near the cell of *all*, and upward elsewhere (§4.1.0). Across the concentration plane, sharpening the base world prior lowers the floor of the shift criteria and raises the floor of the position criteria, for the mode and for the mass read-out alike (§4.1.5). A drain keyed to an alternative rather than to the base world prior's mass could lower the first without raising the second. This is an inference from the measured floors, not a result from an implemented alternatives level.
>   - The working conjecture is relative to the present architecture: consistent shift is what the present architecture cannot supply and an alternatives level might supply. One architecture cannot establish that within-trial competition is necessary in general.
>   - The literal listener cannot be directly observed as a behavioural condition. It is computed from an elicited world state prior and stipulated semantics in every account that uses it. Empirical claims about strengthening are therefore relative to those assumptions (§4.1.1).
>
> ### What remains to be derived
>
> - Let \(\varphi_a\) be the real-valued log-odds state of the alternatives level, and let \(\chi_D\) identify the domain selected by its sign. The following elements remain unspecified:
>   1. the reference point of the affine involution on the restricted domain;
>   2. the new form and Jacobian of \(g_L\);
>   3. whether the exclusion-coding argument re-anchors at the new level;
>   4. the new error unit, variance, and proof that the composed maps remain affine and strictly concave;
>   5. the terminating prior. With one utility dimension, \(\mu_u\) is a single real value. If the exposure ensemble is one complementary pair, the lexical term cancels from the aggregate drive (§4.2.5), so a learned gain exists only if both \(\mu_u\) and the base world prior's projection on the one column are nonzero; a nonzero \(\mu_u\) is not enough;
>   6. what the one utility dimension does in a cascade: on which domain its single column is defined, and which contrast it carries once the oppositions are carried by the alternatives levels' log-odds units. One column separates one complementary pair on one domain (nb appdx. C §2); how one column serves several domains is not established; and
>   7. how the level breaks the symmetry of the flip (§5.0): where \(\theta_A\) is fixed relative to \(\theta_L\), and whether the involution of item 1 plays a part.
> - The alternatives level is therefore a specification with a proposed design, not an implemented result. No evaluation result depends on it.
>
> ### Status of the present gain
>
> - The learned gain \(\theta_u^\ast\) depends on the exposure ensemble, but it is shared across trials and consulted identically for each current utterance. Any implicature produced through this route is conventionalized across exposure rather than computed through current alternatives.
> - Within a trial, the lexical field depends only on the observed utterance, the utility level reaches the belief only through \(\varphi_u\), and the objective contains no unobserved utterance. These facts establish the absence of explicit within-trial competition in the present architecture, not in human processing.
> - Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024; §1.6). The present architecture can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial.
> - Levinson's (2000) default generalized conversational implicatures are the nearest precedent for an inference that is not recomputed from scratch. They still differ from the present gain, because they remain keyed to an alternative set at the utterance and are defeasible within the trial.

**Notes on the text, by task.**
- **R3-T1.** The task's wording was "one cut, and one gain, per level". Under R3-9 there is one utility
  level with one dimension, so "one gain per level" could be read as the rejected reading. The draft
  says "one cut per level, and one gain for the architecture" (Q76). "Without Appendix E's relay" is
  gone, as the task requires, and "a cascade of complementary pairs" carries R2-61's "a pair, and only
  a pair".
- **R3-T6.** Both routes are named in the locality bullet and point to §3.4, where `[^sharedgain]` sits.
- **R3-T7.** The restated conjecture of revision 3 §11.4, verbatim. Its two forward pointers are applied
  with it: §3.5's last bullet gains "What becomes of the two coordinates at one dimension per level is
  conjectured in §5.1", and §5.6's *m = 2* bullet gains "; what becomes of the two coordinates in a
  cascade is conjectured in §5.1".
- **R3-T8.** Item 5, revision 3 §11.4's text, with its pointer moved from "§4.2" to §4.2.5, where the
  cancellation now sits. The coupling point is the agent's algebra and is unchecked numerically; the
  item says "if", not "since".
- **R3-T9.** Item 6. It is not derived in this round, so it is listed as unspecified, as the task allows.
- **T5-1 and T5-3.** Every criterion in §5.1 is named. "Position is the result the present architecture
  comes closest to supplying" was written when the criterion was met under one prior of five. §4.1.0 now
  supports H1 over its whole domain at \(Z=6\), so the bullet says "supplies", with the half-width named.
  "Locating its peak" becomes "locating it", the mode. "Lowers the shift floor but raises the position
  floor" is restated for both read-outs, as §4.1.5 reports them.
- **K12.** "Differ from the present proposal" becomes "differ from the present gain": the sentence
  contrasts Levinson's defaults with the conventionalized gain, not with the alternatives level.
- **K16.** Answers 1 and 2 are the user's (R2-21). Answers 3 and 4 are the agent's drafts (Q78).
- **T5-5** (the sweep against a model in which \(n\) varies) is placed in §5.6, not here.
- **R3-T5 on §5.1.** No sentence of the proposed text rests on the relay, on "local at every \(m\)", or
  on S3R's retired wording.

**Consequence for §6 (R3-T4).** "Its primary motivation is that it would remove the locality departure of
§3.4, with a conditional complexity saving besides" becomes: "Its primary motivations are that it would
remove the locality departure of §3.4 and that it offers one resolution of the asymmetry between
antonyms; a conditional complexity saving and the conjecture that an explicit alternative could supply
consistent shift are secondary."

**Questions.**
- **Q75.** The observation on \(c\) is withdrawn as stated above. Does the user accept item 7 as the
  place where the open question is recorded?
- **Q76.** "One cut per level, and one gain for the architecture", in place of R3-T1's "one cut, and one
  gain, per level"?
- **Q77.** The complexity saving, formerly the primary motivation, is placed with consistent
  strengthening under *Secondary motivations*. Or should it keep a heading of its own between the two?
- **Q78. K16.**
  - Are answers 3 and 4 the proposal's answers?
  - The comparison with Katzir (2007): the record says only that "the user notes elements of Section 5.1
    that are quite similar to Katzir's proposal on this point", the point being how each reaches its
    asymmetry. The agent can see one parallel and one difference. Parallel: both bound the set by
    structure, Katzir by complexity relative to the prejacent, the proposal by one pair per level.
    Difference: Katzir's bound removes the symmetric alternative, whereas a level's pair is symmetric by
    construction, an entry and its kernel, and the choice between them falls to the sign of the unit.
    Which similarity did the user mean?

### 17.10 Two examples for §5.1 (the user, 2026-10-01; opened, not yet specified)

> we want to add two examples to 5.1.

**The user's note, transcribed from a handwritten image** (pasted into the conversation; no file is
kept in the repository).

```
Mary came  →  ¬u' = { Mary ¬came    ⇒  Mary didn't come / Mary left.
                      ¬Mary came    ⇒  Someone else came.
                      ¬Mary ¬came   ⇒  Someone else did not come.
                      … }

some (∃)   →  ¬u' { ¬∀
                    ∀ }

# binarity and locality
```

**The agent's reading, to be confirmed (Q79).**
- \(\neg u'\) is the set of alternatives to the utterance \(u\): what was not said.
- *Mary came.* The alternatives are formed by negating constituents: the predicate, the subject, or
  both, and so on for further constituents. Each constituent contributes one binary opposition, itself
  against its negation, and each opposition is formed at one constituent.
- *Some.* The alternatives are \(\forall\) and \(\neg\forall\): one opposition, whose two members are
  each other's kernel. On the cascade's terms, *some* selects its domain and the next level's pair is
  \(\{\forall,\neg\forall\}\).
- "Binarity and locality" names what the examples show and where they go: every alternative arises from
  a two-member opposition (binarity) formed at a single place (locality), which is §5.1's design of one
  pair per level.
- This may also be the similarity with Katzir (2007) that K16 records (Q78): alternatives generated by
  an operation on constituents, his substitution and deletion, here negation.

**Task S5-14.** Add the two examples to §5.1. Placement and wording follow Q79.

**The user's clarification (verbatim, 2026-10-01).**

> Firstly, neg(u') is THE alternative of the two-member alternative set, but there are sometimes multiple ways to solve neg(u'). I want to clarify that the Mary came example isn' a scalar resolution case. It is mainly there to demonstrate that there can be multiple possible alternatives when u is a compounded expression. In terms of scalar resolution, we only need to resolve negation along one axis. That being said, this structure doesn't force "all" to be the cut point of negation.  The cut point could have been some arbitrary number on the domain that L evaluates to 1. However, there are no lexicalized such cuts, so such cuts are usually hard to obtain in inference. There are exceptions nevertheless: with some effort, we might interpret some as not(most and all).

**The agent's first reading is corrected.**
- The alternative set always has two members, and \(\neg u'\) is *the* alternative. The agent had read
  \(\neg u'\) as a set of alternatives; it is one alternative that can be solved in more than one way.
- *Mary came* is not a case of scalar resolution. It shows that a compound expression admits several
  solutions of \(\neg u'\), one for each way negation can fall on its constituents. The agent had read
  it as one opposition per constituent, each a level; that is not what it shows.
- *Some.* Scalar resolution resolves negation along one axis, the scale. On the domain where the lexical
  entry evaluates to 1, a cut point divides the domain in two, and the two parts are the pair. With the
  cut at *all*, the pair is \(\{\neg\forall,\forall\}\).
- The structure does not force the cut to sit at *all*. It could be any point of that domain. Cuts that
  are not lexicalized are hard to obtain in inference. An exception, with effort: *some* read as not
  (*most* and *all*), a cut at *most*.

**Draft for §5.1** (S5-14), a bullet group in the primary motivation, after *The design*:

> - **Binarity: two examples.** An alternative set has two members: a meaning \(u'\) of the utterance \(u\), and its negation \(\neg u'\), the alternative. The set is binary by construction. What varies is how \(\neg u'\) is solved.
>   - *Mary came.* This is not a case of scalar resolution. It shows that a compound expression admits several solutions. With negation on the predicate, the alternative is *Mary did not come*, or *Mary left*. With negation on the subject, it is *someone else came*. With negation on both, it is *someone else did not come*. Each solution is still a single alternative.
>   - *Some.* Scalar resolution needs negation along one axis only, the scale. On the domain where the lexical entry is true, a cut point divides the domain in two, and the two parts are the pair. With the cut at *all*, the pair is \(\{\neg\forall,\forall\}\).
>   - The structure does not force the cut to sit at *all*. It could be any point of the domain on which the entry is true. Cuts that are not lexicalized are hard to obtain in inference, so the cut usually falls at a lexicalized one. There are exceptions: with some effort, *some* can be read as not (*most* and *all*), a cut at *most*.

**Consequence for K16's answers** (§17.9's *What the proposal answers about alternatives*).
- Answer 1 becomes: "Exactly two members: a meaning of the utterance and its negation. Two is both the
  minimum and the maximum."
- Answer 3 becomes: "By where negation cuts the domain on which the entry is true. The structure does not
  fix the cut. A lexicalized cut is readily obtained, and others only with effort."
- §17.9's sentence "What fixes the order of the cascade and the place of its cuts is not specified" is
  replaced by that answer.

**Questions (Q79, restated).**
- **(a) The notation.** Is \(u'\) the meaning the utterance is resolved to, so that the pair is
  \(\{u',\neg u'\}\): for *some* with the cut at *all*, \(u'=\neg\forall\) and \(\neg u'=\forall\)? The
  note lists both \(\neg\forall\) and \(\forall\) under \(\neg u'\), which the agent reads as the pair the
  cut produces, not as two solutions.
- **(b) The cut point and \(\theta_A\).** Is the cut point of negation the alternatives-level threshold
  \(\theta_A\) of the asymmetry bullet (§17.9)? If so, "the structure does not force the cut to sit at
  *all*" is also why \(\theta_A\) need not be the reflection of \(\theta_L\), and item 7 of *What remains
  to be derived* can say that \(\theta_A\) is a cut point within the entry's domain.
- **(c) Lexicalization and exposure.** "Hard to obtain unless lexicalized" reads as an effect of exposure:
  §5.1's *Status of the present gain* says accessibility is exposure-sensitive (Ronai & Xiang, 2024).
  Should the last sub-bullet point there?
- **(d) Placement:** in the primary motivation, after *The design*, as drafted?
- Q78's second part (the comparison with Katzir) is still open; Q79's earlier item 4 lapses with the
  agent's first reading.

### 17.11 §5.1: the user's rulings on Q75–Q78, and the comparison with Katzir (2026-10-01; not applied)

> Q75: approved.
> Q76: right. Nevertheless, we also have the option to retain the {-chi,chi} cut and formulate the theta_A cut as a cut within [-chi,chi]; however, this option would guarantee consistent strengthening but not asymmetry. So maybe let's leave that part open with the consequences for the to options stated.
> Q77: I think complexity and locality are two features of the same problem. My understanding is that locality was proposed to put an upper bound on complexity. Given that, we might want to state all four motivations together and not separate them with different entries. Just be clear with on what ground each motivation is founded and the robustness of that ground.
> Q78: we want to look more into the Katzir comparison.

**Q76: two options for \(\theta_A\), both left open.** The agent reads "the {-chi, chi} cut" as the two
lexical cuts at \(-\theta_L\) and \(+\theta_L\), and "[-chi, chi]" as the region between them (Q80).
- **(i) \(\theta_L\) fixes one endpoint and \(\theta_A\) the other.** The two cuts are fixed separately,
  which is §5.0's second candidate. This option resolves the asymmetry. Whether it also gives consistent
  strengthening is not established.
- **(ii) Both lexical cuts are kept, and \(\theta_A\) is a further cut between them.** The cut lies inside
  the domain the entry leaves open, whatever the base world prior, so this option would give consistent
  strengthening. One \(\theta_L\) still fixes both endpoints, so the flip stays a symmetry, and the
  asymmetry is not resolved.

**Q77: one subsection for the four motivations.** This supersedes §17.9's split into primary and
secondary motivations, and with it R2-102's "primary". §17.9's structure becomes:

| §17.9 | Now |
|---|---|
| Primary motivation (design, locality, asymmetry) | **The design: one opposition per level** (the design bullet, the two examples of S5-14, the log-odds bullets, the tilt-and-width conjecture) |
| Binary branching: one log-odds unit per level | folded into *The design* |
| Secondary motivations | **Motivations** (locality, complexity, the asymmetry, consistent strengthening; each with its ground and the robustness of that ground) |
| What the proposal answers about alternatives | the same, with the comparison with Katzir |
| What remains to be derived; Status of the present gain | the same |

**Proposed text of *Motivations*.**

> ### Motivations
>
> - Four considerations motivate the design. They rest on grounds of unequal strength, and each is stated with its ground and with how far that ground can be relied on.
> - **Locality.** *Ground: a derived result.* With one opposition per level, the utility level requires one dimension, and at \(m=1\) the plasticity rule is local (nb appdx. B). Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one cut per level, and one gain for the architecture. *How far it holds:* the result is about the present learning rule at \(m=1\). That a cascade's composed maps preserve it is not derived (items 2 to 4 and 6 below). Two further routes stand beside this one: giving each utility unit its own gain (Millidge et al., 2022), and approximating a shared weight by local means (Pogodin et al., 2021), whose transfer to units with different profiles is untested (§3.4).
> - **Complexity.** *Ground: a conditional design argument.* It is the same problem as locality, seen from its other side. Locality limits what a unit computes to its own afferents, and so bounds the work done at a level; the complexity argument asks how many such levels a resolution needs.
>   - Treat scalar resolution as a negative search over the scale. Semantic content excludes a region, and pragmatic strengthening would exclude again within the remaining domain.
>   - The search space contains \(n+1\) distinguishable states. The inventory at a level determines the branching factor.
>   - A cascade of balanced binary cuts would resolve the scale in \(O(\log n)\) levels, provided that each level performs bounded work and cuts remain balanced at every depth.
>   - *How far it holds:* this is not a derived bound or an empirical result. The current inventory \(\langle\textit{no},\textit{some},\textit{all}\rangle\) does not demonstrate the logarithmic saving, because its two cuts remove endpoint cells and leave the interior unresolved. An inventory containing *most*, whose threshold lies at the log-odds midpoint, is the first relevant test of a balanced interior cut.
> - **The asymmetry between antonyms.** *Ground: an observation and an argument.* Experiment 2's truth judgements leave a gap between antonyms (§4.2.1), and §5.0 shows that no model symmetric under the flip can produce it. An alternatives level brings a threshold of its own, \(\theta_A\), and two ways of placing it are open.
>   - In the first, \(\theta_L\) fixes one endpoint and \(\theta_A\) the other. The two cuts are then fixed separately, which is §5.0's second candidate, and the asymmetry is resolved. The reflection no longer leaves the architecture unchanged, so the equal representability of \(\{0\}\) and \(\{1\}\) need not survive. Whether this option also gives consistent strengthening is not established.
>   - In the second, both lexical cuts are kept, at \(-\theta_L\) and \(+\theta_L\), and \(\theta_A\) is a further cut between them. The cut then lies inside the domain the entry leaves open, whatever the base world prior, so this option would give consistent strengthening. The flip remains a symmetry, and the asymmetry is not resolved.
>   - The choice between them is left open. *How far the ground holds:* the argument is exact. The observation depends on reading a mean judgement as a truth value and rests on 11 and 12 image sets (§4.2.1). Neither placement is derived.
> - **Consistent strengthening.** *Ground: an inference from measured floors.*
>   - The mode position criterion is what the present architecture supplies: at \(Z=6\), H1 holds over its whole domain (§4.1.0). The settled field already determines a mode, subject to the further operation of locating it (§3.6). The shift criteria compare the settled belief with a constructed literal baseline and therefore require more machinery.
>   - The shift criteria are not met consistently. The utility level moves the settled mode downward only where the literal listener's mode lies near the cell of *all*, and upward elsewhere (§4.1.0). Across the concentration plane, sharpening the base world prior lowers the floor of the shift criteria and raises the floor of the position criteria, for the mode and for the mass read-out alike (§4.1.5). A drain keyed to an alternative rather than to the base world prior's mass could lower the first without raising the second.
>   - *How far it holds:* this is an inference from the measured floors, at \(Z=6\), and not a result from an implemented alternatives level. The working conjecture is relative to the present architecture: consistent shift is what the present architecture cannot supply and an alternatives level might supply. One architecture cannot establish that within-trial competition is necessary in general. The literal listener cannot be directly observed as a behavioural condition: it is computed from an elicited world state prior and stipulated semantics in every account that uses it, so empirical claims about strengthening are relative to those assumptions (§4.1.1).

**A point for the user on Q77 (Q81).** The user's understanding is that locality was proposed to put an
upper bound on complexity. The outline grounds locality differently: §0, §2.2 and §3.1 give it as
Bogacz's (2017) condition of biological plausibility, and nothing in Sections 0–3 says it bounds
complexity. The draft therefore states the link as this paper's own: locality limits a unit to its own
afferents, which is the "bounded work per level" that the complexity argument assumes. If the paper is to
say that locality was *proposed* for that purpose, it needs a source.

**Consequence for §6 (R3-T4), replacing §17.9's.** Item 5 would read: "The proposed alternatives level is
a next-step specification. Four considerations motivate it, on grounds of unequal strength: locality,
derived at \(m=1\); a conditional complexity saving; one resolution of the asymmetry between antonyms; and
the conjecture that an explicit alternative could supply consistent shift. Its algebra and empirical
consequences remain to be developed."

**Q78: Katzir (2007), read in `agent/literature/katzir07.pdf`.**

*What Katzir does.*
- **The symmetry problem (pp. 672–674).** For an utterance \(\phi\) and a stronger alternative \(\phi'\),
  "there is another alternative, \(\phi''=\phi\wedge\neg\phi'\), which is also stronger than \(\phi\), and
  which would license an inference in the opposite direction" (p. 673). His example: \(\phi\) = *John ate
  some of the cake*, \(\phi'\) = *all* (8), \(\phi''\) = *some but not all* (9). "Fixing (6), then, will
  require excluding (9) from the reasoning process" (p. 674).
- **Structural complexity (pp. 678–679).** \(\psi\lesssim\phi\) if \(\phi\) can be transformed into
  \(\psi\) "by a finite series of deletions, contractions, and replacements of constituents in \(\phi\) with
  constituents of the same category taken from \(L(\phi)\)" (19). The alternatives are
  \(A_{str}(\phi)=\{\phi':\phi'\lesssim\phi\}\) (20). The substitution source \(L(\phi)\) is at first the
  lexicon (18).
- **How the asymmetry is reached (p. 681).** *All* and *some* are of the same category and both in the
  lexicon, so \(\phi'\sim\phi\) and \(\phi'\in A_{str}(\phi)\). \(\phi''\) "is strictly more complex than
  \(\phi\)" and is not considered, "so no inference is made".
- **What the lexicon is for (p. 678, fn. 9).** "The use of the lexicon under the current proposal is done
  only for obtaining a set of easily accessible constituents for substitution."
- **The exception (pp. 685–686).** For Matsumoto's *It was warm yesterday, and it is a little bit more
  than warm today*, the more complex alternative is licensed because "its building blocks are already
  present in \(\phi\)". The substitution source becomes "the union of the lexicon of the language with the
  set of all subtrees of \(\phi\)" (41), and nearby discourse also serves (fn. 16). Speakers may differ in
  whether they allow substitutions outside the lexicon, "possibly subject to the requirement that
  substitutions outside the lexicon be prosodically marked" (fn. 15).
- **Scales and monotonicity are abandoned** (pp. 675, 688): "The only relevant factor, it seems, is
  structure."

*Where the proposal is close to Katzir.*
1. **It is the same pair.** Katzir's \(\phi'\) and \(\phi''\) for *some* are \(\forall\) and
   \(\neg\forall\) within the domain of *some*: exactly the pair the user's second example produces with
   the cut at *all*.
2. **Both reach the asymmetry through lexicalization.** For Katzir, *all* is an alternative because it is
   in the lexicon, and *some but not all* is not because no operation from the lexicon produces it. For
   the user, a cut is readily obtained only if it is lexicalized. Katzir's own gloss of the lexicon, "a set
   of easily accessible constituents", is the user's "hard to obtain in inference" from the other side.
3. **Both allow exceptions at a cost.** Katzir admits non-lexical alternatives when the material is
   present in the utterance or nearby, perhaps with prosodic marking. The user admits a non-default cut
   "with some effort".
4. **Neither takes a scale's membership as given.** Katzir abandons scales. The proposal keeps a scale as
   the one axis along which negation is resolved, but its alternative set is a binary cut, not a Horn
   scale.

*Where it differs.*
5. **Rivals or one cut.** For Katzir, \(\phi'\) and \(\phi''\) are two competing alternatives, and one must
   be excluded. In the proposal they are the two members of one set: \(\neg u'=\forall\) is the
   alternative, and \(u'=\neg\forall\) is what the utterance is resolved to. The symmetric partner is not
   excluded; it is the outcome. (This rests on Q79 (a).)
6. **Cardinality.** \(A_{str}\) has no fixed size. With the lexicon as source it holds *all*, *most*,
   *many* and every other determiner at once. The proposal has exactly one alternative per level.
7. ***Most*.** In Katzir's system *most* is in \(A_{str}(\textit{some})\) by default, by the same
   substitution that admits *all*, so *some* implicates *not most* without special effort. On the user's
   account a cut at *most* takes effort. The two accounts differ here in what they predict.
8. **Categorical or graded.** Katzir's bound is a definition: a structure is in the set or not. The
   user's is graded: a non-lexicalized cut is hard to obtain, not impossible.
9. **The operation.** Katzir substitutes any constituent of the same category and lets strength filter at
   use (21). The proposal negates along an axis, so the alternative is the complement on that axis; in
   *Mary came*, *Mary left* is one lexicalization of the negated predicate, where Katzir would admit any
   verb.
10. **Compound expressions.** Katzir's set contains all substitutions at all constituents together. In
    the user's first example each way of solving \(\neg u'\) is one alternative, and they are not
    considered together.
11. **What is compared.** Katzir compares parse trees; the grammar supplies the set, and the conversational
    principle uses it. The proposal cuts a domain of a scale by a threshold, in a level of a network.

**Questions.**
- **Q80.** Is the agent's reading of "{-chi, chi}" and "[-chi, chi]" right: the two lexical cuts at
  \(\pm\theta_L\), and the region between them?
- **Q81.** Locality and complexity: state the link as this paper's own, as drafted, or is there a source
  for "locality was proposed to bound complexity"?
- **Q82. Katzir.** Which of points 1 to 11 should §5.1 carry? In particular: is point 2, lexicalization,
  the similarity the user had in mind (K16)? And is point 7 a divergence the user accepts, or should the
  cut at *most* be described differently?
- **Q79 (a) to (d)** remain open.

### 17.12 The user's correction on the *some* example and on Katzir (2026-10-01)

> Your understanding is mostly correct, but you have misread something here. The Katzir problem does not arise here, whether the alternative cut sits at (all) or (not all), both are valid interpretations of [[some]], with the former giving [-theta_L, theta_A] and the second giving [-theta_L, theta_L].

**What the agent had misread.**
- In the note, \(\neg\forall\) and \(\forall\) under \(\neg u'\) are **two solutions** of \(\neg u'\), as
  the three lines under *Mary came* are. The agent had read them as the two members of the pair a single
  cut produces (Q79 (a), §17.10). That reading is withdrawn.
- **The symmetry problem does not arise.** Whether the alternative cut sits at *all* or at *not all*, the
  result is a valid interpretation of *some*: \([-\theta_L,\theta_A]\) in the first case and
  \([-\theta_L,\theta_L]\) in the second.

**What this settles.**
- **Q79 (a):** answered. \(\neg u'\) is the one alternative, and for *some* it can be solved as *all* or as
  *not all*.
- **Q79 (b):** answered in the user's notation. The alternative cut is \(\theta_A\), and the
  interpretation it gives is \([-\theta_L,\theta_A]\).

**What changes in §17.11's comparison with Katzir.**
- **Point 1 stands in a weaker form.** The two solutions are Katzir's \(\phi'\) and \(\phi''\), *all* and
  *some but not all*. They are the same two candidates. They are not "the pair one cut produces".
- **Point 2 is withdrawn.** The proposal does not break a tie between *all* and *not all* by
  lexicalization, because it has no tie to break. Lexicalization bears on which cut points are obtainable
  (*all*, *most*, against an arbitrary point), which is the user's separate remark.
- **Point 5 is rewritten.** For Katzir the two are rivals: negating both contradicts the utterance, only
  ignorance follows, and one of them must be excluded. In the proposal each is a solution of the one
  alternative, and each yields an interpretation of *some*. Nothing has to be excluded.
- K16's "how the proposal reaches its asymmetry" is therefore answered: it does not need one here.
- Points 3, 4 and 6 to 11 are unaffected.

**The *some* sub-bullet of §17.10's draft, rewritten.**

> - *Some.* Scalar resolution needs negation along one axis only, the scale. The alternative still has more than one solution. If it is *all*, the alternative cut \(\theta_A\) sits at *all*, and *some* is interpreted as \([-\theta_L,\theta_A]\). If it is *not all*, *some* is interpreted as \([-\theta_L,\theta_L]\). Both are valid interpretations of *some*.
> - The symmetry problem (Katzir, 2007, pp. 672–674) does not arise. There, *all* and *some but not all* are two alternatives negated together, which contradicts the utterance and leaves only an ignorance inference, so one of them has to be excluded. Here there is one alternative, and each way of solving it gives an interpretation.

**Questions (Q83).**
- **(a)** The agent reads \([-\theta_L,\theta_L]\) as the whole region between the two lexical cuts, with
  the upper end included, so that the second interpretation is *some* with *all* not excluded, and the
  first, \([-\theta_L,\theta_A]\), is *some but not all*. Is that right? In the architecture's
  coordinates the cell of *all* lies above \(+\theta_L\), so the text needs to say whether
  \([-\theta_L,\theta_L]\) contains it.
- **(b)** "Here there is one alternative, and each way of solving it gives an interpretation" is the
  agent's gloss of why the problem does not arise. Is that the user's reason?

### 17.13 Q80 confirmed; Q81, a survey of the literature on locality and complexity (2026-10-01)

> Q80 is correct interpretation. Q81: can you survey the literature to see if there is anything relevant?

**Q80: closed.** "{-chi, chi}" is the two lexical cuts at \(\pm\theta_L\), and "[-chi, chi]" the region
between them. §17.11's two options for \(\theta_A\) stand as written.

**Q81: the survey.** The question was whether any literature says that locality was proposed in order to
bound complexity. Nothing below is in the reference list. Each entry states how it was checked.

*A. Linguistics: locality conditions motivated by efficient computation.*
- **Chomsky (2008), "On Phases".** Read in the text of a PDF of the chapter (a copy hosted at Caltech;
  page numbers of the printed volume not checked). Two passages:
  - On the Phase Impenetrability Condition: "For minimal computation, as soon as the information is
    transferred it will be forgotten, not accessed in subsequent stages of derivation: the computation will
    not have to look back at earlier phases as it proceeds, and cyclicity is preserved in a very strong
    sense."
  - On binarity: "arguably restriction of computational resources limits n for Merge to two, as Luigi
    Rizzi suggests, thus yielding the 'unambiguous paths' structure postulated by Kayne (1981)."
  - Record, from the agent's knowledge and to be checked: in R. Freidin, C. P. Otero, & M. L. Zubizarreta
    (Eds.), *Foundational issues in linguistic theory: Essays in honor of Jean-Roger Vergnaud*
    (pp. 133–166). MIT Press.
- **Chomsky (2000, 2001).** Secondary sources only (search summaries of papers that quote him): derivation
  proceeds by phase to ensure a "reduction of computational burden", and probe–goal relations are local
  "to minimise search". Not read.
- **Berwick and Weinberg (1984), *The grammatical basis of linguistic performance*.** Secondary sources
  only: Subjacency, a locality condition, is given a functional source in the parsing mechanism. Not read.

*B. Cognitive science: restricted access as the condition of tractable computation.*
- **Fodor (1983), *The modularity of mind*.** Secondary source only (the Stanford Encyclopedia's entry):
  informational encapsulation reduces a system's informational load, which is why modules are fast, and
  unencapsulated central processes resist computational explanation. Not read; the wording attributed to
  Fodor there was not confirmed.
- **Simon (1962), "The architecture of complexity".** Secondary sources only: in a nearly decomposable
  hierarchy, interactions within a subsystem are stronger than those between subsystems, so each
  subsystem's short-run behaviour is approximately independent of the others'. Not read.
- **van Rooij (2008), "The tractable cognition thesis"; Kwisthout, Wareham and van Rooij (2011).**
  Secondary sources only: cognitive models must be tractable, and intractable Bayesian models are made
  tractable by restricting their domains, not by approximation.
- **Kwisthout and van Rooij (2020), "Computational resource demands of a predictive Bayesian brain".**
  Abstract seen in a search summary only: the properties that make predictive processing tractable are
  partly topological, concerning the structure of the causal models, and partly the number of competing
  hypotheses per level of the hierarchy. This is the entry closest to this paper's setting. Not read.

*C. Probabilistic inference.*
- **Pearl (1988); Lauritzen and Spiegelhalter (1988), "Local computations with probabilities on graphical
  structures".** Secondary sources only: inference by local message passing exploits local structure for
  efficient computation.
- **Predictive coding as a learning algorithm.** Search summaries of the machine-learning literature:
  layer-local updates make the algorithm parallelizable. Millidge et al. (2022) is already in the reference
  list for another purpose; what it claims on this point was not re-read.

**What the survey finds.**
1. The claim that a locality condition is there to bound computation has clear precedent, in syntax
   (Chomsky; Berwick and Weinberg) and in the modularity and tractability literatures (Fodor; van Rooij).
2. Those are other senses of "local": a bounded domain for syntactic operations, or restricted access to
   information. This paper's locality is Bogacz's (2017): a unit computes from its own afferents, and a
   synapse changes from the activities it connects. Bogacz gives biological plausibility as its ground
   (§2.2). **No source was found that grounds Bogacz's locality in a bound on complexity.** The outline
   already separates its sense of "local" from the grammatical one (`[^local]`, §1.4).
3. Chomsky's (2008) remark that limited computational resources restrict Merge to two is a direct precedent
   for binarity as a consequence of a resource bound, which is the heading of the user's note, "binarity
   and locality".
4. Kwisthout and van Rooij (2020) say that the tractability of predictive processing depends on the
   number of hypotheses per level. One opposition per level is the smallest such number.

**The agent's recommendation.** Keep §17.11's sentence, which states the link as this paper's own
(locality limits a unit to its own afferents, which is the bounded work per level the complexity argument
assumes). Add one sentence of precedent after it, citing Chomsky (2008) for locality and binarity as
consequences of minimal computation, and Kwisthout and van Rooij (2020) for hypotheses per level, and
saying that these concern other senses of locality. Both citations enter as **[verify]** under §1.6 until
read. The paper should not say that Bogacz's locality "was proposed" to bound complexity.

**Q84.** Does the user accept that recommendation, and which of the sources should be pursued (read and
verified)?

### 17.14 The footnote on locality and complexity (the user, 2026-10-01; not applied)

> This should be in a footnote. We want to decide later whether we want to promote this content to text in section 2. For the footnote, refer to the two lines of literature from both syntax and from cognitive science.

**Where it attaches.** §5.1, *Motivations*, the complexity bullet (§17.11), on the sentence that states
the link:

> Locality limits what a unit computes to its own afferents, and so bounds the work done at a level;[^localcomplexity] the complexity argument asks how many such levels a resolution needs.

**The footnote.**

> [^localcomplexity]: That a locality condition serves to bound computation has precedent in two lines of literature, each with a sense of "local" other than this paper's. In syntax, locality conditions are motivated by efficient computation. Subjacency is given a functional source in the parser (Berwick & Weinberg, 1984 **[verify]**). Chomsky (2008 **[verify]**) derives the Phase Impenetrability Condition from minimal computation, since material once transferred need not be looked back at, and attributes binary Merge to a restriction of computational resources. In cognitive science, restricted access to information is a condition of tractable computation. Encapsulated modules are fast because they consult limited information (Fodor, 1983 **[verify]**). In a nearly decomposable hierarchy, each subsystem's short-run behaviour is approximately independent of the others' (Simon, 1962 **[verify]**). Cognitive models are required to be tractable (van Rooij, 2008 **[verify]**), and for predictive processing tractability depends on the structure of the model and on the number of competing hypotheses per level (Kwisthout & van Rooij, 2020 **[verify]**). This paper's locality is Bogacz's (2017), whose stated ground is biological plausibility (§2.2). The link to complexity drawn in the text is this paper's own.

**Notes.**
- The third line the survey found, local computation in probabilistic inference (Pearl, 1988; Lauritzen &
  Spiegelhalter, 1988), is left out: the user asked for the two lines.
- All six citations are new and enter with **[verify]** visible (§1.6). Only Chomsky (2008) has been read,
  and only in an online copy whose pagination was not checked. None enters the reference list until it is
  checked against its source.
- **S5-15 (open).** Decide whether this content is promoted from the footnote to text in Section 2, where
  locality is introduced (§2.2 and §2.4). Not for this round unless the user says so.
- **S5-16 (open).** Verify the six citations against their sources; the user may add PDFs to
  `agent/literature/`.

### 17.15 The footnote, amended (the user, 2026-10-01; not applied)

> include the probabilistic inference line too. We will later examine the concept of locality mentioned in all these papers. My intuition is that a good number of these are pretty much the same sense as (or predecessors of) the locality that Bogacz names.

**What changes in §17.14's footnote.**
- The third line, local computation in probabilistic inference, is added.
- "each with a sense of 'local' other than this paper's" is removed, and so is "The link to complexity
  drawn in the text is this paper's own". §17.13's finding 2 had said the cited senses are other senses
  than Bogacz's. That was the agent's judgement from secondary sources, and it is withdrawn as a claim of
  the paper: how the senses relate is left open until the sources are examined. The agent notes that the
  probabilistic-inference line is the closest in form: a node that computes from its neighbours' messages
  is local computation in Bogacz's first sense.

**The footnote, as amended** (replaces §17.14's):

> [^localcomplexity]: That a locality condition serves to bound computation has precedent in three lines of literature. In syntax, locality conditions are motivated by efficient computation. Subjacency is given a functional source in the parser (Berwick & Weinberg, 1984 **[verify]**). Chomsky (2008 **[verify]**) derives the Phase Impenetrability Condition from minimal computation, since material once transferred need not be looked back at, and attributes binary Merge to a restriction of computational resources. In cognitive science, restricted access to information is a condition of tractable computation. Encapsulated modules are fast because they consult limited information (Fodor, 1983 **[verify]**). In a nearly decomposable hierarchy, each subsystem's short-run behaviour is approximately independent of the others' (Simon, 1962 **[verify]**). Cognitive models are required to be tractable (van Rooij, 2008 **[verify]**), and for predictive processing tractability depends on the structure of the model and on the number of competing hypotheses per level (Kwisthout & van Rooij, 2020 **[verify]**). In probabilistic inference, a network's local structure is what makes exact inference efficient: each node computes from the messages of its neighbours (Pearl, 1988 **[verify]**; Lauritzen & Spiegelhalter, 1988 **[verify]**). Bogacz (2017) states his two locality constraints as conditions of biological plausibility (§2.2). How the senses of "local" in these literatures relate to his is not examined here.

**The sentence in the text** (§17.11's complexity bullet) is unchanged: "Locality limits what a unit
computes to its own afferents, and so bounds the work done at a level;[^localcomplexity] the complexity
argument asks how many such levels a resolution needs."

**Tasks.**
- **S5-17 (open, for later).** Examine the concept of locality in each of these sources against Bogacz's
  two constraints: which are the same sense, which are predecessors, and which differ. Its result decides
  S5-15 (promotion to Section 2) and the footnote's last sentence.
- **S5-16** now covers eight citations.

### 17.16 Three loose thoughts on level A, exclusion and \(\theta_A\) (the user, 2026-10-01; under discussion)

> good. I have some new thoughts that are worth looking into now. I will state them loosely because I am not sure how to articulate them yet:
>
> 1. returning to the left unspecified point on whether level A should also carry exclusion like L does:
> 2. I wonder the non-affirmable quality of 0 can be realized as the variational theta_A that hovers near 0. Returning to my earlier point that the minimum class involves a flip: how theta_A approaches 0 may be different from how theta_A approaches 1 due to 0's non-affirmability.
> 3. if so, it is unclear whether {-theta_L, theta_L} forms a tight bound on theta_A or that theta_A might cross the bound when being resolved.

**The agent's articulation, to be confirmed. Nothing here is derived, and none of it is specified for the
outline.**

*Terms the agent assumes (Q85).*
- "0" is the shared endpoint of an antonym pair: the minimum adjective's zero degree, where the minimum
  adjective is false and its maximum antonym is true. It is not \(\zeta=0\), the scale's midpoint.
- "Variational \(\theta_A\)" is a cut that is a state settled within the trial, as the alternatives
  level's log-odds unit is (revision 3 §11.4), not a fixed or learned constant.
- "Approaching 0" and "approaching 1" are approaches to that one physical endpoint in the two
  orientations: as the place where the adjective is false (minimum) and as the place where it is true
  (maximum).

*Thought 1: does level A carry exclusion as L does?* This is item 3 of *What remains to be derived*.
- L codes an entry by the region it excludes, \(\varphi_L=\Lambda\chi\). If A does the same, A is a second
  exclusion inside the domain L leaves open: §17.11's second placement of \(\theta_A\), and the "negative
  search" of the complexity argument.
- **A link to §5.0's first candidate.** Coding an entry by what it excludes specifies where it is refuted
  and leaves every borderline case unpenalized. That is Vickers's refutative reading ("we may count all
  the borderline cases as true", p. 7). Coding it by what it affirms would be his affirmative reading
  (p. 6). So "should A carry exclusion like L?" is also the question whether A is read refutatively or
  affirmatively. Two levels of the same polarity agree on the boundary. Two levels of opposite polarity
  leave the boundary to neither, or to both. This is one way the first candidate could be realized in the
  architecture. It is the agent's suggestion and is not derived.

*Thought 2: the non-affirmability of 0 as a variational \(\theta_A\) near 0.*
- Exact zero cannot be affirmed (Vickers's "exactly six feet", p. 7). A cut that separates zero from
  nonzero therefore cannot sit at zero; at a finite resolution it sits at some distance from it.
- The architecture already has such a distance, fixed: \(\theta_L=\log(2n-1)\) is the boundary of the
  Voronoi cell of the count 0, set by the atomicity \(n\). A variational \(\theta_A\) near 0 would let
  that distance be settled within the trial. On this reading it is \(n\) varying within the model for the
  cut at the zero end, which is what §5.2's Conjecture I bullet says is awaited, and what Conjecture I's
  "unstable atomicity" would look like.
- This refines §17.11's first placement: \(\theta_L\) fixes the cut where the adjective is true at the
  endpoint, and \(\theta_A\) is the cut where it is false at the endpoint, hovering.
- **What the data already show** (block F.12 (c); no new computation). Read each mean truth judgement as
  the share of participants whose cut lies below that position. In each adjective's own orientation,
  positions 1 to 5:
  - maximum adjectives: 0.00, 0.00, 0.00, 0.01, 1.00 (shapes) and 0.00, 0.00, 0.01, 0.10, 1.00
    (artefacts). The cut sits against the endpoint for nearly everyone.
  - minimum adjectives: 0.01, 0.80, 0.84, 0.86, 0.92 (shapes) and 0.01, 0.46, 0.62, 0.76, 0.96
    (artefacts). The cut lies above the zero image and is spread over the whole scale, more widely under
    artefacts.
  - So the two approaches to the endpoint do differ in the data: tight where the adjective is true at the
    endpoint, hovering where it is false there. Reading a mean judgement as a distribution of cuts assumes
    each participant has one sharp cut, which is the caveat §4.2.6 already states.
- **What this does not explain.** The images next to the endpoint are judged not to be at zero (the maximum
  adjective is false there at 0.90 to 0.99), so their nonzero degree is affirmable, and still the minimum
  adjective is true of them only at 0.46 to 0.80. Non-affirmability of exact zero does not by itself give
  a cut that far from zero.

*Thought 3: is \(\theta_A\) bounded by the lexical cuts?*
- In the data, at the zero end: the minimum adjective is true of the zero image at 0.01, so its cut
  essentially never falls below the zero image's cell. On partition R1 that cell is the lexical zero cell.
  The cut respects \(-\theta_L\) there and lies above it by a variable amount. The other end cannot be
  tested: the far image has no endpoint status (§4.2.1).
- In a model, the agent's expectation, to be derived: inside the region L excludes, the belief holds
  almost no mass when \(\Lambda\) is large, so moving \(\theta_A\) within that region changes almost
  nothing, and the energy is flat in \(\theta_A\) there. The lexical cut would then be a bound of
  indifference, not a barrier: \(\theta_A\) could cross it without consequence, unless it has an anchor of
  its own. At a finite \(\Lambda\) the crossing would have consequences. §5.1 already says that "an
  unanchored direction would remain flat".

**What could be done now.**
- A model probe: add a soft cut \(\theta_A\) with an anchor as a state of a small test network, and see
  where it settles relative to \(\pm\theta_L\) at large and at finite \(\Lambda\). It would be an audit in
  `agent/audits/`, off the notebook, and no result of it could be quoted in the paper (class (e)).
- The data reading above could be added to §4.2.6 or §5.0, with its numbers already printed.

### 17.17 The model probe on \(\theta_A\) (2026-10-01; an audit, not a result)

> That sounds right. Thank you. Go ahead with a model probe.

The user confirmed the three assumptions of §17.16 (Q85 closed). The probe is
`agent/audits/2026-10-01-theta-A-probe/` (`probe.py`, `output.txt`). It loads Code Cell 1 unmodified and
does not touch the notebook. Nothing in it may be quoted in the paper: it is class (e), and its set-up
contains stipulations the paper has not made.

**What the probe stipulates.**
- Level A carries one exclusion field, \(\varphi_A=\Lambda_A\cdot\) a soft step at \(\theta_A\) of width
  0.05, either "lower" (excluding \(\zeta<\theta_A\)) or "upper" (excluding \(\zeta>\theta_A\)).
  \(\theta_A\) is a state, with no anchor.
- Two placements, because the paper leaves it open where A enters the chain:
  - **P1, stacked with L** on the clamped side: \(r_L=(\varphi_L+\varphi_A)-(\ell_0-\varphi_S)\). This is
    "A carries exclusion like L does" in the most literal sense.
  - **P2, a top-down prediction of \(\varphi_S\)**: \(r_S=\varphi_S-(\theta_uB\varphi_u-\varphi_A)\).
- Both placements lower the settled belief by \(\varphi_A/2\) on A's excluded region. They differ in the
  energy: with \(f=\ell_0-\varphi_L\), the reduced free energy depends on \(D=f-\varphi_A\) under P1 and
  on \(D=f+\varphi_A\) under P2.
- \(K=601\), \(Z=6\), \(n=10\) (\(\theta_L=2.944\)); priors \(\mathcal N(0,1)\), \(\mathrm{Beta}(1,1)\),
  \(\mathrm{Beta}(64,1)\); \(\Lambda\in\{8,512\}\); \(\Lambda_A\in\{4,16\}\); \(\theta_u\) held at 0 or at
  the base network's learned value. 144 configurations.

**Checks.** With \(\varphi_A=0\) the reduction reproduces `closed_form_fixed_point` and `free_energy`
exactly. With \(\varphi_A\) on, the reduced \(F^\ast\) equals the three residual terms written out, to
\(2.8\times10^{-14}\). At \(\theta_u=0\) a sharp-cut formula for the slope matches the sweep (for example
\(-6.838\) against \(-6.849\)).

**Findings.**
1. **The agent's expectation in §17.16 was wrong.** It said that inside the region L excludes the energy
   would be flat in \(\theta_A\), because the belief holds almost no mass there. The architecture's free
   energy is quadratic in the fields under a uniform measure and is not weighted by belief mass. The slope
   of \(F^\ast\) in \(\theta_A\) is not zero inside L's region: it jumps there, by
   \(\Lambda\Lambda_A/S\) (formula 1024.0 at \(\Lambda=512\), \(\Lambda_A=4\); the sweep goes from
   \(\mp1030\) below the cut to \(\mp16.5\) and \(+8.5\) above it). The lexical cut is not a bound of
   indifference. It is where the force on \(\theta_A\) changes.
2. **Stacked with L (P1), at \(\theta_u=0\): no resting point.** In all 36 configurations \(F^\ast\) has no
   interior maximum. Exclusion by A is costly everywhere, more so inside L's region, and \(\theta_A\) runs
   until A excludes nothing. The lexical cut does not hold it.
3. **As a top-down prediction (P2), at \(\theta_u=0\): the lexical cut is a one-sided bound.**
   - Under *some* with a lower cut, \(\theta_A\) is driven out of L's excluded region and rests where
     \(f\) rises through \(-\Lambda_A/2\): at the lexical cut when \(\ell_0\) there is already above
     \(-\Lambda_A/2\), and above it otherwise. For \(\mathcal N(0,1)\): \(-1.47\) at \(\Lambda_A=4\), and
     the lexical cut at \(\Lambda_A=16\) (the sweep's \(-2.70\) at \(\Lambda=512\) is the soft cut's width:
     it moves to \(-2.84\) and \(-2.89\) as the width goes to 0.02 and 0.01).
   - The resting point above the cut does not depend on \(\Lambda\): \(-1.47\) at \(\Lambda=8\) and at 512.
     It depends on the prior and on \(\Lambda_A\) (\(-1.65\) under \(\mathrm{Beta}(1,1)\)).
   - **The cut crosses the bound at weak lexical strength.** With \(\Lambda_A=16\), it rests below
     \(-\theta_L\) at \(\Lambda=0.5\), 1 and 2 (\(-3.63\), \(-3.49\), \(-3.19\)), and at or above it from
     \(\Lambda=4\). The condition is \(\Lambda<\Lambda_A/2+\ell_0(-\theta_L)\), here 2.76.
4. **Only the cut of the entry uttered acts.** Under *some*, nothing in the energy marks \(+\theta_L\). P2's
   upper cut rests at \(+1.47\) (\(\Lambda_A=4\)) and at \(+3.76\) (\(\Lambda_A=16\)), beyond
   \(+\theta_L=2.944\). The pair \(\{-\theta_L,\theta_L\}\) is not a bound on \(\theta_A\).
5. **The two ends differ (the user's second thought), and the grid has no affirmability in it.** Under P2
   at \(\theta_u=0\):
   - for *some*, false at the zero end, the cut hovers above \(-\theta_L\) by an amount the prior sets,
     and is tight only for a strong \(\Lambda_A\);
   - for *all*, true at the top, the cut sits at \(+\theta_L\) when the prior supports the top cell
     (\(\mathrm{Beta}(64,1)\): \(+2.90\) to \(+3.28\)) or when \(\Lambda_A\) is strong; otherwise there is
     no resting point and A excludes the whole cell (4 of 12 configurations).
   - The source is the size of the region the entry leaves open, a wide domain against one cell, which is
     §5.0's first asymmetry again. The probe does not test non-affirmability: on a grid every cell is both
     open and closed.
6. **With the learned \(\theta_u\) the landscape changes, and no single pattern holds.** For example, at
   \(\mathcal N(0,1)\), \(\Lambda=512\) (\(\theta_u^\ast=1578\)), P1's lower cut gains a resting point at
   \(-1.90\) and P2's rests at \(-2.88\); at \(\Lambda=8\) (\(\theta_u^\ast=-28.4\)) P2 has none at
   \(\Lambda_A=4\). Findings 2 to 5 are for the tempered control. What the utility level does to
   \(\theta_A\) needs a derivation, not a sweep.

**A caution on reading finding 3 against Experiment 2** (reasoning only; not computed with the elicited
priors). The resting rule puts the cut farther from zero where the prior just above zero is lower. The
minimum class's prior under shapes holds 0.923 of its mass at position 1, so the rule would put the cut
farther from zero under shapes than under artefacts. Experiment 2 has it closer under shapes (0.80
against 0.46 at position 2). In this form P2 would get the image-type difference the wrong way round.

**What the probe bears on.**
- **Thought 1** (should A carry exclusion like L?): literally stacked with L, an exclusion at A cannot be
  held without an anchor. Placed as a prediction from above, it is held, and it agrees with L where both
  exclude. The placement of A in the chain decides the answer, and that placement is items 2 to 4 of
  *What remains to be derived*.
- **Thought 3** (is \(\{-\theta_L,\theta_L\}\) a tight bound?): no. Under P2 the cut of the entry in play is
  a one-sided bound at adequate \(\Lambda\), tight for strong \(\Lambda_A\), and it is crossed at weak
  \(\Lambda\). The other lexical cut plays no part.
- **Thought 2**: the hovering-against-tight difference appears under P2, from the size of the open region.
  Whether non-affirmability adds to it cannot be probed on a grid.

**Not done.** No anchor on \(\theta_A\) was tried, no sharpness other than a soft step, and no derivation
of the learned-\(\theta_u\) case. No elicited prior was used.

### 17.18 The conjecture on \(\theta_A\), stated as it is; the suspension on affirmability (2026-10-01; not applied)

> No need for the derivation. It is outside the scope of this paper. Our conjecture should be stated as is in section 5, with things that still need to be derived stated explicitly.
> For affirmability, my understanding is that we do not want to establish any causal claim nor lack of any thereof. A claim on this can only be established after we derived the dynamics in full and compare it to what Vickers proposes about affirmability. Our suspension of position regarding this should also be explicitly stated in the paper.

**What follows for the record.**
- **The probe (§17.17) is not used in the paper.** It stays an audit. In particular its finding 5, that the
  hovering-against-tight difference comes "from the size of the region the entry leaves open", is a
  statement about the probe's stipulated model only. It is not a claim about what causes the asymmetry in
  the data, and it does not enter the outline.
- **No derivation of \(\theta_A\)'s dynamics is undertaken.** S5-18 below lists what the paper says remains
  to be derived.
- **The data reading of §17.16** (mean judgements as a distribution of cuts) was offered and not taken up.
  It is not added.

**Task S5-18: §5.1 gains a subsection for the conjecture**, placed after *Motivations* and before *What
the proposal answers about alternatives*.

> ### A conjecture on the alternative cut
>
> - **The conjecture.** The alternative cut \(\theta_A\) is a state settled within the trial, and the non-affirmable character of zero (§5.0) may be realized in it: a \(\theta_A\) that hovers near zero without resting on it. The minimum class involves a flip and the maximum class does not (§5.0). On this conjecture, how \(\theta_A\) approaches zero may differ from how it approaches one, because zero cannot be affirmed.
> - **What is suspended.** No claim is made here that non-affirmability causes the asymmetry between antonyms, and no claim that it does not. Either could be established only after the dynamics of the alternatives level are derived in full and compared with what Vickers (1989) proposes about affirmability. Until then the conjecture is stated and not assessed.
> - **What it leaves open.** If the conjecture holds, it is unclear whether the lexical cuts \(-\theta_L\) and \(+\theta_L\) form a tight bound on \(\theta_A\), or whether \(\theta_A\) may cross them while it is being resolved.

**"Zero" and "one" in that text.** Per Q85, zero is the shared endpoint taken as the place where the
adjective is false, and one the same endpoint taken as the place where it is true. The draft keeps the
user's own words, "zero" and "one", which are §5.0's title. Q86 asks whether a gloss is wanted.

**Task S5-19: *What remains to be derived* states the open derivations explicitly.** Items 3 and 7 of
§17.9 are rewritten, and the list's closing bullet is kept.

> 3. whether the alternatives level carries exclusion as the lexical level does, that is, whether the exclusion-coding argument re-anchors at the new level;
>
> 7. the dynamics of the alternative cut \(\theta_A\), on which the conjecture above depends:
>    - the term of the free energy that \(\theta_A\) enters, and what anchors it;
>    - where \(\theta_A\) is placed relative to \(\theta_L\), in either of the two placements above;
>    - whether its approach to zero differs from its approach to one;
>    - whether \(\pm\theta_L\) bound it, or it may cross them while it is being resolved;
>    - whether the involution of item 1 plays a part in breaking the symmetry of the flip (§5.0).

**Task S5-20: §5.0 states the suspension too.** The first candidate's bullet (§17.7's wording) gains a
closing sentence, and the last bullet of §5.0 is extended.

> … That erases the distinction, which is why its flip is exact. Whether non-affirmability is what produces the asymmetry is not claimed here, and neither is its absence (§5.1).

> - **No position is taken** between the candidates, and none on whether either is the cause of the asymmetry. §5.1 introduces an alternatives level, identifies it as one resolution, and states a conjecture on how the first candidate might be realized in it.

**Questions.**
- **Q86.** Should the conjecture's text gloss "zero" and "one" (the shared endpoint as the place where the
  adjective is false, and as the place where it is true), or keep the two words as the user stated them?
- **Q87.** Is the placement right: the conjecture as its own subsection of §5.1, after *Motivations*?

### 17.19 Two corrections by the user: what zero and one are, and what is suspended about Vickers (2026-10-01; not applied)

> Q86: that is not what I mean by zero and one in the 5.0 title. I meant it as the two endpoints of a scale. A minimum-class adjective is truer towards zero, and a maximum-class is truer towards one.
> Secondly, the point about Vickers is not whether affirmability causes the asymmetry, but whether the two solutions pointed to in 5.0 are essentially the same solution.

**What is withdrawn (R2-107).**
- **The agent's gloss of zero and one.** §17.16's first and third assumptions (Q85) and §17.18's note read
  zero and one as one physical endpoint taken twice: as the place where the adjective is false and as the
  place where it is true. That is not the user's meaning. Zero and one are the two endpoints of a scale.
  The asymmetry between zero and one is the asymmetry between the two classes: the minimum class is
  truer towards zero and the maximum class truer towards one.
- **The suspension as §17.18 drafted it.** S5-18's second bullet and S5-20's two sentences said that no
  claim is made on whether non-affirmability causes the asymmetry. That is not the question. The question
  is whether the two candidates of §5.0 are essentially the same solution. R2-106's sentence on a causal
  claim is replaced accordingly; the rest of R2-106 stands (no derivation; the conjecture stated as it is;
  what remains to be derived listed; the probe not used).

**Task S5-21: §5.0 says what zero and one are.** A lead bullet, before *Two reversals*, in the user's
words:

> - **Zero and one.** Zero and one are the two endpoints of a scale. A minimum-class adjective is truer towards zero, and a maximum-class adjective truer towards one. The reflection \(R\) exchanges the two endpoints, so an asymmetry between the two classes is an asymmetry between zero and one.

The third sentence is the agent's, and ties the title to the argument that follows. The second sentence
is the user's and depends on Q88.

**Task S5-18, redrafted** (replaces §17.18's text; the placement is still Q87).

> ### A conjecture on the alternative cut
>
> - **The conjecture.** The alternative cut \(\theta_A\) is a state settled within the trial, and the non-affirmable character of zero may be realized in it: a \(\theta_A\) that hovers near zero without resting on it. The minimum class involves a flip and the maximum class does not (§5.0). On this conjecture, how \(\theta_A\) approaches zero may differ from how it approaches one, because zero cannot be affirmed.
> - **What the conjecture connects.** §5.0 lists two candidates: that truth and falsity are not interchangeable, and that the two cuts are not mirror images. The conjecture has the first candidate's non-affirmability realized in the second candidate's cut.
> - **What is suspended.** Whether the two candidates are essentially the same solution is not decided here: the paper claims neither that they are one nor that they are distinct. That could be established only after the dynamics of the alternatives level are derived in full and compared with what Vickers (1989) proposes about affirmability.
> - **What it leaves open.** If the conjecture holds, it is unclear whether the lexical cuts \(-\theta_L\) and \(+\theta_L\) form a tight bound on \(\theta_A\), or whether \(\theta_A\) may cross them while it is being resolved.

*What the conjecture connects* is the agent's articulation of why the Vickers question arises from the
conjecture; to be confirmed (Q89).

**Task S5-19, amended.** Item 3 stands. Item 7's last sub-bullet is joined by one more:

> 7. the dynamics of the alternative cut \(\theta_A\), on which the conjecture above depends:
>    - the term of the free energy that \(\theta_A\) enters, and what anchors it;
>    - where \(\theta_A\) is placed relative to \(\theta_L\), in either of the two placements above;
>    - whether its approach to zero differs from its approach to one;
>    - whether \(\pm\theta_L\) bound it, or it may cross them while it is being resolved;
>    - whether the involution of item 1 plays a part in breaking the symmetry of the flip (§5.0);
>    - whether the derived dynamics are what Vickers (1989) proposes about affirmability, that is, whether §5.0's two candidates are essentially one solution.

**Task S5-20, redrafted** (replaces §17.18's two sentences).
- The first candidate's bullet keeps §17.7's wording and gains no closing sentence.
- *How the candidates relate* gains a closing sentence:

> - **How the candidates relate.** Either suffices for a gap between antonyms. The first places the gap at the boundary and gives it the width of the resolution. The second gives it whatever width separates the cuts. Nothing prevents a model from having both: two separate cuts are two open regions with a region of positive width between them. Whether the two are essentially the same solution is left open (§5.1).

- The last bullet:

> - **No position is taken** between the candidates, and none on whether they are essentially one solution. §5.1 introduces an alternatives level, identifies it as one resolution of the asymmetry, and states a conjecture that connects the two candidates.

**A point the correction raises (Q88).** "A minimum-class adjective is truer towards zero" can be read on
two scales, and the paper's present wording fits only one of them.
- *Reading A, one scale for an antonym pair.* Take *bent* and *straight* on the scale of straightness.
  One is the perfectly straight end, where *straight* is true. *Bent* is true everywhere else, and is
  judged truer the nearer the image lies to zero. Zero and one are opposite ends of one physical scale.
  This is the literal reading of the user's sentence, and it is what the judgements show: the maximum
  class's mean judgements rise to 1.00 at one, and the minimum class's rise towards zero (block F.12 (c),
  read on the pair's scale).
- *Reading B, each adjective on its own scale.* Zero is the adjective's own lowest degree. *Bent*'s
  standard lies at its zero (no bend) and *straight*'s at its one. For a pair, *bent*'s zero and
  *straight*'s one are the same image.
- §4.2.6, as applied, orders positions on reading B: "its degree zero is the image at which its antonym is
  maximal", and under Conjecture II "a minimum adjective's truth region is everything but its own zero
  point". On reading A that image is one, not zero, and §4.2.6's two uses of "zero" would be reworded so
  that the word means one thing throughout Sections 4 and 5.
- The conjecture's text depends on the reading too. On A, a \(\theta_A\) near zero lies at the end away
  from the pair's shared endpoint. On B it lies just above the image of no bend. §17.16's remark "exact
  zero cannot be affirmed", and its link to the cell of the count 0, assumed B.

**Questions.**
- **Q88.** Reading A or reading B?
- **Q89.** Is *What the conjecture connects* the right statement of why the Vickers question arises, or
  should the conjecture and the suspension stand without it?
- **Q87** stays open.

### 17.20 The shared scale, and the partition by kernel (the user, 2026-10-01; not applied)

> Q88: Sharing one scale does not entail "bent" and "straight" are partitions of the scale. The partition always rest on ker, not antonymy. My conjecture is that they share the same scale but the pair is not a partition of the scale. Also, antonyms sharing the same scale is defined on the scale's identity, not the antonym pair's presence in the same ensemble during inference.
> Q89: agreed.
> Q87: yes, as its own subsection.

**Rulings (R2-108).**
- **Q88.** Antonyms share one scale. Zero and one are that scale's two endpoints.
  - Sharing a scale does not make the pair a partition of it. A partition of the scale always rests on an
    entry and its kernel, \(\{\chi,\ker\chi\}\), not on antonymy.
  - The user's conjecture: an antonym pair shares the scale, and the pair is not a partition of it.
  - What makes the scale shared is the scale's identity, not the presence of both adjectives in one
    ensemble during inference.
- **Q89.** *What the conjecture connects* stays in S5-18 as §17.19 drafted it.
- **Q87.** The conjecture is its own subsection of §5.1, after *Motivations*.

**What is withdrawn.**
- §17.19's reading A said "*Bent* is true everywhere else". That is the partition, which the user does not
  assume. Reading B, each adjective on its own scale, is not the user's meaning either.
- §17.16's remark "exact zero cannot be affirmed", its comparison with Vickers's "exactly six feet", and
  its link to the cell of the count 0 assumed reading B. They are not carried into any text.

**Task S5-21, redrafted: §5.0's lead bullet.**

> - **Zero and one.** Zero and one are the two endpoints of a scale. An adjective and its antonym share one scale. What makes it shared is the scale's identity, not the presence of both adjectives in one ensemble during inference. In a pair of a minimum-class and a maximum-class adjective, the minimum-class adjective is truer towards zero and the maximum-class adjective truer towards one. The conjecture of this section is that the pair shares the scale without partitioning it: a partition of the scale rests on an entry and its kernel, \(\{\chi,\ker\chi\}\) (§3.4), not on antonymy. The reflection \(R\) exchanges the two endpoints, so an asymmetry between the two classes is an asymmetry between zero and one.

- "In a pair of a minimum-class and a maximum-class adjective" is the agent's qualifier (Q91). The last
  sentence is the agent's, as in §17.19.

**Task S5-23: §5.0's symmetry bullet says where the architecture's partition comes from.** In *The
architecture is symmetric under the flip*, the sentence "A minimum item is therefore its antonym's item,
reflected, under the complementary entry." is replaced by:

> A minimum item is therefore its antonym's item, reflected, under the kernel of its antonym's entry. On the shared scale the flip leaves negation alone, so in the architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. That is a consequence of one \(\theta_L\) fixing both endpoints (§4.2.1), not a property of antonymy, and it is what the conjecture above denies.

This restates §4.2.1's *exposure ensemble* bullet, which already says that the antonym's coinciding with
the kernel is "a consequence of one \(\theta_L\) fixing both endpoints, not a general claim about
antonymy", and that "the ensemble is the inventory's, not the experiment's".

**Task S5-22: "zero" means one thing in Sections 4 and 5.** Three applied passages call the shared
endpoint image (a straight nail, a plain circle) "degree zero" or the minimum adjective's "own zero
point". On the shared scale that image is one, where the maximum adjective is true. Proposed rewordings;
no number changes.
- **§4.2.1, the linking stipulations.** "On the absolute scales one extreme image is exactly degree zero,
  a straight nail or a plain circle." becomes "On the absolute scales one extreme image is an exact
  endpoint of the scale, a straight nail or a plain circle, at which the maximum adjective is true."
- **§4.2.6, *The flip*.**
  - "so a minimum item's scale is its antonym's read in reverse, and its degree zero is the image at which
    its antonym is maximal" becomes "so a minimum item's positions are its antonym's read in reverse, and
    its position 1 is the image at which its antonym is maximal".
  - "Under Conjecture II, a minimum adjective's truth region is everything but its own zero point, the
    endpoint at which its antonym is true." becomes "Under Conjecture II, a minimum adjective's truth
    region is everything but the endpoint at which its antonym is true."
- **`main.ipynb`.** Cell 22 has the same two phrases ("exactly degree zero", "the minimum adjective's
  degree zero is the image at which its antonym is maximal"), and Code Cell F has one comment ("The
  degree-zero image takes the…"). They are reworded the same way. No output changes.

**Two points the ruling raises.**
- **The background's definition of a scale (Q90).** §2's table reports Kennedy and McNally (2005) and
  Kennedy (2007): a scale is a triple of degrees, ordering and dimension, and "*tall* and *short* share
  degrees and dimension and differ in ordering". On that definition antonyms lie on two scales that
  differ in ordering. The user's shared scale has one order, from zero to one, and the adjective's
  orientation belongs to its entry. Section 2 reports its sources and is not changed. §5.0 would say in
  one sentence that "scale" there means the degrees and the dimension under one order, and point to §2's
  row.
- **Full and empty (Q91).** Both are maximum-class and share one scale, so *empty* is a maximum-class
  adjective that is truer towards zero. "A maximum-class adjective is truer towards one" therefore holds
  within a pair of a minimum and a maximum adjective, which is how the lead bullet is scoped. On that
  pair's scale both endpoints are images of exact degree. On the mixed pairs' scales only the shared
  endpoint is: §4.2.1 says the other extreme "is not evidently the end of a closed scale". Whether that is
  what the non-affirmable character of zero refers to is the user's to say; the agent does not write it
  in.

**Questions.**
- **Q90.** Should §5.0 carry the one sentence on what "scale" means there, against §2's triple?
- **Q91.** Is the scoping to a minimum–maximum pair right, with *full* and *empty* as the case in which a
  maximum-class adjective is truer towards zero?
- **Q92.** Should the conjecture that an antonym pair shares the scale without partitioning it carry a
  number, beside Conjectures I and II, or stay unnumbered in §5.0?
- **Still open on §5.1:** Q79 (c) and (d), Q82, Q83 (a) and (b).

### 17.21 The user's four replies; scale identity examined against two sources (2026-10-01; not applied)

> 1. I do not see why the remark "exact zero cannot be affirmed" have to go. Can you explain more?
> 2. Q90: that's what I mean. However, we have not examined the well-definedness of this identity. So maybe we should look more into that.
> 3. Q91: can you say more? By what source are full and empty both maximum-classes? Is it by Xiang et al.?
> 4. Q92: yes, refer back to my answer to Q90 above.

**Rulings (R2-109).**
- **Q90.** In §5.0 "scale" means the degrees and the dimension under one order, and the adjective's
  orientation belongs to its entry. The well-definedness of that identity has not been examined and is to
  be looked into (task S5-24, begun below).
- **Q92.** The conjecture that an antonym pair shares a scale without partitioning it carries a number,
  beside Conjectures I and II. Its wording waits on S5-24.

**Sources read for this section.** Both were fetched from their authors' pages on 2026-10-01 and read as
text. Neither is in `agent/literature/`.
- **Kennedy and McNally (2005)**, *Language, 81*(2), the published pages, from
  `semantics.uchicago.edu/kennedy/docs/km-scales05.pdf`. Pages read: 351, 354–359, 361.
- **Rotstein and Winter (2004)**, the authors' manuscript, from
  `phil.uu.nl/~yoad/papers/RotsteinWinter.pdf`. Its page numbers are the manuscript's, not those of
  *Natural Language Semantics, 12*. A new citation: **[verify]**, journal pages not checked.

**Reply 3: the source of the classes.**
- The class of every adjective in `data/xiang_2022/xiang_items.csv` is taken from Xiang et al.'s own file
  `Expt1.priors/adj_info.csv` in their OSF repository (`data/xiang_2022/README.md`). It gives
  `absolute_max` to *closed*, *empty*, *full*, *plain*, *smooth*, *straight* and `absolute_min` to *bent*,
  *bumpy*, *curved*, *open*, *spotted*, *striped*. So yes: *full* and *empty* are both maximum-class by
  Xiang et al. The article's text was not reread for this in the present session.
- Kennedy and McNally (2005) agree. *Full* is among their maximum standards ((30a), p. 356). Their (37a),
  p. 359, treats "Your glass is empty" as entailing a glass that is 100% empty. *Full*/*empty* is their
  example of a totally closed scale ((28a), p. 355), and of polarity: "if a cup is maximally full, then it
  is minimally empty" (p. 354).
- Of the mixed pairs, they place *bent*/*straight* on a lower closed scale ((26a), p. 355: "The pipe is
  fully ??bent/straight") and *open*/*closed* on a totally closed one ((28b)), with *open* a minimum
  standard ((29c)) and *closed* and *straight* maximum standards ((30c), (30d), p. 356).
- **What follows for Q91.** The agent suggested that zero's non-affirmable character might be the open
  end of a scale closed at one end only. That cannot be general: *open* is a minimum adjective on a scale
  closed at both ends. The suggestion is withdrawn as a reading of the user's words.

**Reply 2: is scale identity well defined (S5-24)? What the two sources give.**
- **A criterion exists, and it uses neither truth regions nor an ensemble.** Kennedy and McNally, p. 351:
  a scale has "a set of degrees", "a dimension" and "an ordering relation", each "specified in the lexical
  entry". Antonym pairs "make use of the same dimension and degrees … but express inverse ordering
  relations", which "explains why examples like (15) are tautologous": the Sears Tower is taller than the
  Empire State Building if and only if the latter is shorter than the former. The test is on comparatives.
  It does not mention where either positive form is true, so sharing a scale and partitioning it are
  independent, as the user holds. It is a fact about lexical entries, so it does not depend on which
  utterances are in an ensemble during inference.
- **The user's wording has the source's own precedent.** The same paper speaks of "pairs of antonyms that
  share the same scale" (p. 354) and of "a minimal positive degree" corresponding "to a maximal negative
  degree on the same scale" (p. 359). So §2's row (antonyms differ in ordering) and "antonyms share a
  scale" are both Kennedy and McNally's, the second in a looser sense. §5.0 can say so.
- **What the identity does not fix.**
  1. *Which end is zero.* Kennedy and McNally orient the scale by the positive member of the pair. For
     *bent*/*straight* that is *bent*, and the scale is \(D_{[0,1)}\): the straight end is 0. Rotstein and
     Winter likewise speak of "the zero degree of danger" for *safe* (ms. p. 2). Under the user's
     sentence, the maximum adjective is truer towards one, so the straight end is 1. Two labellings of
     one scale are in play (reply 1).
  2. *Whether an end is a degree.* The typology of p. 354 turns on it: an open end has degrees that
     "approach the limit" and no extreme degree.
  3. *A metric.* The criterion is an order on objects. The reflection \(s\mapsto1-s\) needs a coordinate,
     which the architecture has and the adjective's scale, so defined, does not. On a shared scale this
     matters less than it did: the flip there is negation alone (S5-23), and the second candidate reads
     "the two cuts are two different points of one order", with no reflection needed. That is the agent's
     observation.
- **Where identity is not well defined per adjective.**
  - In the data *plain* is paired with *striped* and with *spotted*, and *straight* with *bent* and with
    *curved*. The comparative test cannot hold for *plain* against both partners over objects that have
    stripes and objects that have spots. Identity holds per image set, on which one property varies.
  - Kennedy and McNally allow for it: "what we are really classifying are adjectives on a given
    interpretation or interpretations, because it is possible for an adjective to be interpreted with
    respect to more than one kind of scale and standard" (fn. 10, p. 356).
  - "Dimension" is a primitive with no stated criterion of identity. On a small domain two dimensions can
    order the objects alike.
- **An alternative in the literature: two scales that meet.** Rotstein and Winter do not put a total
  adjective and its partial antonym on one scale. The partial adjective's scale is "an interval that is
  open on both sides, bounded by \(P_{\min}\) from below", and the total adjective has its own, with the
  inverse order (ms. p. 15). A clean dress "is no longer located on the scale of dirtiness" (ms. p. 16).
- **In the architecture** the question does not arise: every entry is a field on the one grid of the
  situation level.

**Two sources on whether the pair partitions the scale. Both bear on the conjecture.**
- *For the partition.* Kennedy and McNally, (39), p. 359: "The door is not open ⊨ The door is closed",
  and the reverse, because "a minimal positive degree corresponds to a maximal negative degree on the same
  scale". This is the architecture's prediction (§4.2.1), and Experiment 2 contradicts it.
- *Against it, and close to the conjecture.* Rotstein and Winter:
  - "we do not claim that all total/partial adjective pairs are complementary … in some contexts a moist
    towel may be considered neither wet nor dry" (ms. p. 8);
  - "the standard value of a total adjective is always fixed as the lower bound of the corresponding
    partial adjective. By contrast, the standard value of partial adjectives can take any point on the
    relative scale" (abstract);
  - the pairs are complementary by default: "any partial adjective \(P\) has a default standard value
    \(P_{\min}\), identical to the standard of its total antonym. This default standard value can be
    overridden by the context" (ms. p. 23).
  So the maximum (total) adjective's cut is fixed at the shared endpoint, the minimum (partial)
  adjective's cut is free to lie away from it, and the gap comes from the minimum adjective. §4.2.1
  reports the same of Experiment 2: "the gap comes from the minimum adjective". Whether this is the
  user's conjecture, or a precedent for it, is the user's to say (Q94).

**Reply 1: why the remark was withdrawn, and why it need not be.**
- The fact stands. Vickers's point (p. 7) covers any exact degree: an assertion that a quantity has
  exactly one value can be refuted and never affirmed. It holds at zero and at one alike.
- What the agent could not keep was both the word and the image. §17.16 made the remark about the image of
  the straight nail and called that image zero. Under R2-107 the maximum adjective is truer towards one,
  so that image is one. Kept about the image, the remark reads "exact one cannot be affirmed", and it is
  §5.0's first candidate as drafted (the maximum adjective as Vickers's "exactly six feet"). Kept about
  the word, it is about the far end.
- The two labellings, for *bent* and *straight*:

  | | the straight nail is | *straight* is true | *bent* is true | both standards lie |
  |---|---|---|---|---|
  | **Labelling K** (Kennedy & McNally; Rotstein & Winter; §§4.2.1 and 4.2.6 as applied) | zero: no bend | at zero | above zero, truer towards one | at zero |
  | **Labelling U** (the user's sentence, R2-107) | one | at one | below one, truer towards zero | at one |

- On labelling K the user's second thought (§17.16) reads directly: exact zero cannot be affirmed, and the
  minimum adjective's cut hovers above zero without resting on it. It is then close to Rotstein and
  Winter, whose partial scale is open at \(P_{\min}\). But on K "a maximum-class adjective is truer towards
  one" is false of *straight*.
- On labelling U the user's sentence of R2-107 holds, and the hovering cut is near one, not near zero.
- The user's two statements therefore fit different labellings as the agent reads them. Which labelling
  the paper uses decides S5-21's lead bullet, S5-22's rewordings and the conjecture's "near zero" (Q93).

**S5-22, corrected.** §4.2.1 has two more uses of "the degree-zero image" (the mapping bullet and *Why
this mapping*), beside the one §17.20 listed. If labelling K is chosen, S5-22 is withdrawn and the applied
text stands.

**Task S5-25.** §2's row cites "Kennedy and McNally (2005) [verify]". The row's three claims are on the
pages read: the triple and the antonyms (p. 351), the four scale types ((23), p. 354), and the lexical
specification (p. 351). The mark can be removed, with the pages, when the user says so.

**Questions.**
- **Q93.** Labelling K or labelling U? On K, zero is the endpoint the pair shares, as in the two sources
  and in §4.2 as applied, and R2-107's sentence would become "a minimum-class adjective's standard lies
  at zero, and a maximum-class adjective is true at it". On U, the conjecture's cut hovers near one.
- **Q94.** Is Rotstein and Winter's proposal (the total adjective's standard fixed at the bound, the
  partial adjective's free, complementary only by default) to be cited in §5.0 or §5.1 as a precedent?
- **Q95.** For S5-24, is the comparative test the criterion of identity the paper states, with its limit
  (identity per interpretation, not per adjective)? Or should the examination go further first: Kennedy
  (2007), Cresswell (1976) and measurement theory are not yet read.

### 17.22 Identity as an algebraic property; the half-shut door; affirmability; why *empty* is maximum-class (the user, 2026-10-01; not applied)

> The dergree-semantics literature are worth looking into for inspiration. But the well-definedness of an identity is an algebraic property, and in fact there could be multiple ways to define the identity of a scale and each is well-defined.
> Secondly, I disagree that "the door is not open" is equivalent to "the door is closed". The door can be left half-shut, at which the door is neither closed nor open.
> Thirdly, on non-affirmability. Boolean logic has that everything that is not false is true, so we have statements that are vacuously true. But if we take a step back and examine our intuition, we cannot comfortably affirm that a statement that is not false to be true. So affirmability can be mapped to Boolean logic, but it should not be reduced to Boolean logic. That being said, I have not looked closely at what Vickers suggests about affirmability, so I understand affirmable as what I know.
> Fourthly, check Xiang et al. to see why they classified empty as maximum class. Is their decision based on the pattern of the result fitting better with maximum-class? Epistemologically, I do not feel comfortable asserting that empty is minimum-class, because its affirmation rests on the affirmation of absence of the substance in question, namely the zero of the scale.

**Rulings (R2-110).**
- The degree-semantics literature is a source of inspiration. It is not what makes scale identity well
  defined. Well-definedness is an algebraic property, and there can be several definitions of a scale's
  identity, each well defined. §17.21's framing of S5-24 (one criterion, taken from Kennedy and McNally)
  is withdrawn, and Q95 with it.
- The user rejects the equivalence of "the door is not open" and "the door is closed": a door left
  half-shut is neither.
- Affirmability is used in the user's own sense: that a statement is not false does not suffice to affirm
  it as true. Affirmability can be mapped to Boolean logic and is not reduced to it. The user has not
  looked closely at Vickers, so the paper's notion is not Vickers's by definition.

**S5-24, restated algebraically (the agent's articulation; to be confirmed).**
- *What well-definedness is.* An identity for scales is fixed by naming the maps that count as "the same
  scale": its isomorphisms. They must include the identity maps and be closed under composition and
  inverse, so that "the same scale" is an equivalence. Any class of maps with those properties gives a
  well-defined identity. A notion stated on a scale (an endpoint, a cut, a kernel, a class) is well
  defined under that identity exactly when every isomorphism carries it to itself.
- *Several identities, each well defined.* For a scale on a set of degrees, from coarse to fine:

  | identity | isomorphisms | what becomes well defined at this level |
  |---|---|---|
  | 1. set | all bijections | an entry's truth region and its kernel; a partition; whether an antonym pair partitions the scale |
  | 2. unoriented order | monotone bijections, increasing or decreasing | betweenness; the two endpoints as a pair; whether a region is open or closed; a cut as a point; whether two cuts coincide |
  | 3. oriented order | increasing bijections | which endpoint is zero and which is one; "truer towards zero"; the classes |
  | 4. metric | isometries | distance and midpoint; the reflection \(R\); "mirror image" of a cut |
  | 5. coordinate | the identity map alone | everything; this is the architecture's grid |

  Level 2 is also the topological identity: every homeomorphism of an interval onto itself is monotone.
  It is Kennedy and McNally's "same dimension and degrees" with the ordering left to the adjective.
- *Where the paper's notions sit.*
  - "A partition rests on an entry and its kernel" and "the pair does not partition the scale" are well
    defined at level 1, hence under every identity. The conjecture does not depend on which is chosen.
  - §5.0's first candidate (open against closed truth regions) is well defined from level 2. So is the
    second, stated on the shared scale: the two cuts are two points. As "not mirror images" it needs
    level 4.
  - "The asymmetry between zero and one" needs level 3. At level 2 a decreasing map is an isomorphism and
    exchanges the endpoints, so nothing can be said of zero that is not said of one. That is §5.0's
    elimination argument in these terms: an asymmetry between zero and one exists only under an identity
    for which the reversal is not an isomorphism.
- *The truth values have an identity too.* An entry is a map from the scale to the truth values, and the
  flip acts on both. With \(\{0,1\}\) a Boolean algebra, negation is the dual isomorphism (§17.6). If true
  is distinguished from false by something negation does not carry over, negation is no longer an
  isomorphism of the truth values. The first candidate is a statement about the identity of the truth
  values. The second is a statement about the pair of entries on the scale.

**Affirmability in the user's sense, and what was read in Vickers.**
- The user's distinction is between a statement that is not false and a statement that can be affirmed as
  true. On the pages the agent read (§17.7) Vickers draws the same line. Counting borderline cases as
  false, "'true' means 'affirmably true'" (p. 6); counting them as true, "'true' means 'irrefutable'"
  (p. 7). Irrefutable is the user's "not false". Vickers grounds the distinction in observation in finite
  time; the user grounds it in intuition about what can be affirmed. Whether the two notions coincide
  beyond these pages is not established, and the user has not adopted Vickers's.
- "Mapped to Boolean logic, not reduced to it", made precise on what was read: affirmative assertions are
  closed under any disjunction and under finite conjunction (p. 9), and negation takes an affirmative
  assertion to a refutative one (p. 8). So the affirmative assertions do not contain their own negations
  and are not a Boolean algebra. Each still has a truth region, a subset of the circumstances, and the
  subsets do form one. Sending an assertion to its truth region maps affirmability into Boolean logic.
  The map is not onto, and the Boolean negation of a truth region is in general not the truth region of
  any affirmative assertion.
- The half-shut door is the case. Read in Boolean terms, "not open" is everything outside the region where
  "open" holds, so the half-shut door is closed, vacuously. Read by affirmability, the door is neither
  affirmed open nor affirmed closed.

**Task S5-26: §5.0's first candidate states affirmability in the paper's own terms.** The bullet's opening
is redrafted; from "On this reading" it continues as in §17.7.

> - **First candidate: truth and falsity are not interchangeable.** In Boolean logic whatever is not false is true, and some statements are true only vacuously. To affirm a statement asks for more: that it is not false does not suffice to affirm it as true. Affirmability can be mapped to Boolean logic and is not reduced to it. Negation is a dual isomorphism only if truth and falsity are treated alike, and on this view they are not. Vickers (1989, pp. 6–8) gives one formal account of such a distinction, for assertions judged on finite observations. An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse. …

The suspension of §17.19 stands: whether the two candidates are essentially one solution is decided only
after the dynamics are derived and compared with Vickers.

**The half-shut door in the data.** Mean truth judgements for *closed* and *open*, positions 1 to 5 in
*closed*'s orientation (`agent/audits/2026-10-01-pair-tvj/`; class (e), two items per cell, not quoted in
the paper):
- shapes: *closed* 0.00, 0.00, 0.00, 0.01, 1.00; *open* 0.92, 0.83, 0.82, 0.81, 0.01; sums 0.92, 0.83,
  0.82, 0.82, 1.01.
- artefacts: *closed* 0.00, 0.00, 0.00, 0.14, 1.00; *open* 0.99, 0.68, 0.64, 0.55, 0.01; sums 0.99, 0.68,
  0.64, 0.69, 1.01.

At the image next to the closed one under artefacts, about three judgements in ten call the door neither
open nor closed. Kennedy and McNally's (39) is the position the conjecture denies.

**Why Xiang et al. class *empty* as maximum: read in the article.** The article was fetched from the
journal (`semprag.org`, *Semantics and Pragmatics, 15*(9)) and read as text.
- The classification is made before any experiment, on semantic grounds. §1.1, p. 9:5: "The adjectives
  *straight*, *empty* and *flat* in (4) … have uses in which they are true of their arguments just in case
  the objects in question have maximal degrees of the relevant property, and false otherwise." §1.2.1,
  p. 9:7, gives the modifier test: "completely straight/empty/flat" against "slightly bent/open/striped".
  The materials are then built from the classes, p. 9:21: "6 maximum adjectives (*straight*, *closed*,
  *plain*, *smooth*, *empty*, *full*), 6 minimum adjectives (*curved*, *open*, *striped*, *spotted*,
  *bent*, *bumpy*)", in pairs that include "full-empty".
- So the decision is not based on how the results fall. It follows the literature they cite there (Rotstein
  & Winter 2004; Kennedy & McNally 2005; Kennedy 2007).
- "Maximal degrees of the relevant property" is said in the adjective's own ordering. For *empty* the
  property is emptiness, and its maximum is the absence of content. On the scale of content *empty* lies at
  zero.
- The data (same audit): *empty* is judged true at the zero image at 1.00 and at 0.00 at every other
  position, in both image types. *Full* is judged true at its endpoint at 1.00 and 0.99, and at the
  neighbouring image at 0.18 and 0.34.

**The user's epistemological point, and where it leads (the agent's observation; Q93 restated).**
- The user: affirming *empty* rests on affirming the absence of the substance, which is the zero of the
  scale. That fixes zero by content: zero is the absence of the substance in question. It is an
  orientation of the scale (level 3) given by the substance, not by either adjective's own ordering.
- The agent reads the user's last sentence as written: *empty* is truer towards zero, and the user would
  still not call it minimum-class, because what it affirms is an absence. To be corrected if
  "maximum-class" was meant.
- If zero is the absence of the substance, *empty* is not alone. *Straight* affirms the absence of bend,
  *plain* of pattern, *closed* of aperture, *smooth* of bumps. Of Xiang et al.'s six maximum adjectives
  only *full* affirms a presence. This is Rotstein and Winter's description of total adjectives, which
  "describe lack of danger, dirt, malady" (abstract). It is labelling K of §17.21.
- On that labelling "a maximum-class adjective is truer towards one" holds of *full* alone, and R2-107's
  sentence would be restated: five of the six maximum adjectives are affirmed at zero, and the minimum
  adjectives are affirmed above it.
- The alternative keeps R2-107's sentence and takes the substance of *straight* to be straightness. Then
  zero is not "absence of the substance" in one sense across adjectives, since for *empty* the user takes
  it to be the absence of content.

**Questions.**
- **Q93, restated.** Is zero, for every scale, the absence of the substance in question (no bend, no
  pattern, no aperture, no content)? If so, R2-107's sentence about the classes is reworded and S5-22 is
  withdrawn.
- **Q96.** Is the table of identities the examination of well-definedness the user has in mind, and should
  §5.0 state at which level its notions are defined?
- **Q97.** Is S5-26's opening the right statement of affirmability in the paper's own terms, with Vickers
  as one formal account?
- **Q94** (Rotstein and Winter as a precedent) stays open.

### 17.23 The class sentence withdrawn by the user; Q97 approved (2026-10-01; not applied)

> I see. That makes sense. I mis-remembered what a minimum-class adjective means. In this case then, I agree that full and empty occupy the same scale and that they have different orderings.
> Q97: approved.

**Rulings (R2-111).**
- **R2-107's sentence on the classes is withdrawn by the user.** "A minimum-class adjective is truer
  towards zero, and a maximum-class is truer towards one" rested on a misremembered meaning of
  minimum-class. The rest of R2-107 stands: zero and one are the two endpoints of a scale, and what is
  suspended about Vickers is whether §5.0's two candidates are one solution.
- **Full and empty occupy the same scale and have different orderings.** This is Kennedy and McNally's
  statement of antonymy (p. 351), and it holds of every antonym pair in the data. The scale is the
  degrees and the dimension; the ordering belongs to the adjective. R2-109's "under one order" is
  corrected to this.
- **Q97.** S5-26's opening of the first candidate is approved.

**What follows.**
- **S5-22 is withdrawn.** §§4.2.1 and 4.2.6 as applied use "degree zero" for the absence of the property
  (a straight nail, a plain circle), and that is the labelling that stands (labelling K of §17.21). No
  applied text changes, in the outline or in `main.ipynb`.
- **Q93 is taken as answered yes**, on the user's "that makes sense" and the user's own words in §17.22
  ("absence of the substance in question, namely the zero of the scale"): the scale's zero is the absence
  of the substance. To be corrected if that is not what was meant.
- **Q91's scoping** ("in a pair of a minimum-class and a maximum-class adjective") is no longer needed.
- **§17.16's remark** that exact zero cannot be affirmed is no longer withdrawn on grounds of labelling.
  It stays out of the conjecture's text all the same, which keeps the user's wording (§17.19).

**The facts the lead bullet can now state, none of them a choice.**
- A scale is a set of degrees along a dimension. Its zero is the absence of the substance it measures.
- An adjective and its antonym occupy the same scale and order it in opposite directions.
- A minimum-class adjective is true of whatever exceeds the minimum of its own ordering. A maximum-class
  adjective is true of what reaches the maximum of its own ordering.
- For *bent*/*straight*, *curved*/*straight*, *striped*/*plain*, *spotted*/*plain*, *open*/*closed* and
  *bumpy*/*smooth*, the minimum adjective's minimum and the maximum adjective's maximum are one degree:
  the scale's zero. For *full*/*empty*, *empty*'s maximum is the scale's zero and *full*'s is its other
  end.

**Task S5-21, redrafted (replaces §17.20's).**

> - **Zero and one.** Zero and one are the two endpoints of a scale. An adjective and its antonym occupy the same scale, the same degrees along the same dimension, and order it in opposite directions (Kennedy & McNally, 2005, p. 351). What makes the scale shared is its identity, not the presence of both adjectives in one ensemble during inference. In its own ordering, a minimum-class adjective is true above zero and a maximum-class adjective is true at one. The reflection \(R\) exchanges the two, so an asymmetry between the two classes is an asymmetry between zero and one. For a minimum adjective and its maximum antonym, the one's zero and the other's one are the same degree, the absence of the substance the scale measures. The conjecture of this section is that such a pair occupies the scale without partitioning it: a partition of the scale rests on an entry and its kernel, \(\{\chi,\ker\chi\}\) (§3.4), not on antonymy.

- "In its own ordering … true at one" reads the title's zero and one as the minimum and the maximum of an
  adjective's own ordering. That is how §5.0's argument uses them: the architecture's \(R\) exchanges the
  cell \(\chi_{\textit{some}}\) excludes with the cell \(\chi_{\textit{all}}\) keeps. It is the agent's
  reading of the title after the withdrawal, to be confirmed (Q98).
- Kennedy and McNally (2005) is cited with **[verify]** removed for p. 351 only if S5-25 is approved.

**The numbered conjecture, a proposed wording (waits on Q96).**

> **Conjecture III.** An adjective and its antonym occupy the same scale, with opposite orderings, and their truth regions need not partition it. A partition of a scale is an entry's truth region and its kernel.

**Questions.**
- **Q98.** In §5.0's title, are zero and one the minimum and the maximum of an adjective's own ordering,
  as the redraft has it?
- **Still open:** Q94 (Rotstein and Winter as a precedent), Q96 (the table of identities, and whether
  §5.0 states the level of its notions); on §5.1, Q79 (c) and (d), Q82, Q83 (a) and (b).

### 17.24 Q98, Q96, Q94 ruled; the three open questions on §5.1, elaborated (2026-10-01; not applied)

> Q98: approved. Q96: yes. Q94: cite as footnote. Can you elaborate the three open questions on 5.1 given our current theoretical stance?

**Rulings (R2-112).**
- **Q98.** In §5.0's title, zero and one are the minimum and the maximum of an adjective's own ordering.
  S5-21's lead bullet stands as §17.23 drafted it.
- **Q96.** The table of identities (§17.22) is the examination of well-definedness, and §5.0 states at
  which level its notions are defined (task S5-28). S5-24 is closed by it. Conjecture III's wording
  (§17.23) no longer waits.
- **Q94.** Rotstein and Winter (2004) is cited in a footnote, as a precedent (task S5-27).

**Task S5-28: §5.0 states the identity of a scale and the level of each notion.** A bullet after *Zero and
one*:

> - **What a scale's identity is.** A scale can be identified in more than one way, and each way is well defined once it names the maps under which two scales count as the same. As a set of degrees, they are the bijections. As an order without a direction, the monotone bijections, increasing or decreasing; for an interval these are also the homeomorphisms. As an order with a direction, the increasing ones. With a metric, the isometries. A notion is well defined under an identity when those maps preserve it.
>   - An entry's truth region, its kernel, and whether two entries partition the scale need only the set. The conjecture above is therefore independent of which identity is chosen.
>   - Whether a truth region is open or closed, and whether two cuts coincide, need the order without a direction.
>   - Which endpoint is zero needs the direction. Under the order without a direction the reversal is an isomorphism and exchanges the endpoints, so nothing can be said of zero that is not said of one.
>   - The reflection \(R\) and the mirror image of a cut need the metric, which the architecture's grid supplies.

**Task S5-27: the footnote**, attached to the conjecture's sentence in *Zero and one*.

> [^totalpartial]: Rotstein and Winter (2004) **[verify]** propose that a pair of a total and a partial adjective, such as *dry* and *wet*, is complementary only by default. The total adjective's standard is fixed at the lower bound of the partial adjective's scale, the partial adjective's standard can lie anywhere on that scale, and in some contexts an object is neither: a moist towel may be considered neither wet nor dry. Kennedy and McNally (2005, p. 359) hold the opposite for such pairs: *the door is not open* entails *the door is closed*.

Rotstein and Winter was read in the authors' manuscript; the journal's pages are to be checked before the
mark is removed (S5-16's list gains it).

**The three open questions, on the present stance.** The stance, in five lines:
- an alternative set has two members, \(u'\) and \(\neg u'\); \(\neg u'\) is the alternative, and it can
  have several solutions (§17.10);
- a partition of a scale rests on an entry and its kernel, never on antonymy (R2-108);
- affirming a statement asks for more than its not being false (R2-110);
- \(\theta_A\) is a state settled within the trial, and whether \(\pm\theta_L\) bound it is open (§17.19);
- two placements of \(\theta_A\) are left open (R2-103).

*Question 1 (Q83): what \([-\theta_L,\theta_L]\) covers, and why the symmetry problem does not arise.*
- **(a), the coordinates.** In the architecture the cell of the count 0 is \(\zeta\le-\theta_L\) and the
  cell of *all* is \(\zeta\ge+\theta_L\). \(\chi_{\textit{some}}\) excludes only the first, so its open
  domain runs from \(-\theta_L\) to the top of the scale and contains the cell of *all*. Two readings of
  the user's second interval follow.
  - **Reading A, the top included.** \([-\theta_L,\theta_L]\) is the whole domain *some* leaves open. The
    two solutions then give *some* with *all* excluded and *some* with *all* not excluded: strengthened
    and unstrengthened. The present stance offers a ground for this reading. Solving the alternative as
    *not all* and denying it yields "not not all". In Boolean logic that is *all*. On the user's notion
    of affirmability it does not affirm *all*; it only fails to exclude it. *Some* would then keep its
    whole domain. This is the agent's suggestion, not the user's statement.
  - **Reading B, the architecture's coordinates.** \([-\theta_L,\theta_L]\) stops at the lower edge of the
    cell of *all*. Both solutions then exclude *all*, and they differ in which cut does it: the lexical
    cut \(+\theta_L\), fixed by \(n\), or the alternative cut \(\theta_A\), settled within the trial. On
    this reading the two solutions are the two placements of *Motivations*: both lexical cuts kept, or
    \(\theta_L\) fixing one endpoint and \(\theta_A\) the other. The conjecture's open point, whether
    \(\theta_A\) may cross \(+\theta_L\), then decides whether \([-\theta_L,\theta_A]\) lies inside
    \([-\theta_L,\theta_L]\), equals it, or reaches into the cell of *all*.
  - **What R2-108 adds.** *All* and *not all* are an entry and its kernel, so they do partition the scale.
    At one level, "the cut at *all*" and "the cut at *not all*" are one point. Two different intervals can
    therefore come only from reading A, or from two cuts at two levels, which is reading B.
- **(b), the reason.** Three reasons are now available, and they are not the same reason.
  - *Cardinality.* The set has two members, so *all* and *some but not all* are never denied together.
    This was the agent's gloss.
  - *Kernel.* Katzir's \(\phi'\) and \(\phi''\) are *all* and its kernel within the domain of *some*. In
    his account both are alternatives of *some*. Here the pair is the alternative set itself, so his
    symmetric partner is not a rival to be excluded.
  - *Affirmability.* Katzir's problem is Boolean: denying both alternatives contradicts the utterance. If
    denying a statement does not affirm its negation, the contradiction is not reached in the same way.
    This is the agent's suggestion and is not derived.
  The text of §17.12 gives the first. Which is the user's?

*Question 2 (Q82): which of Katzir's eleven points §5.1 carries.*
- **What the stance changes.**
  - *A new point: the alternative is a kernel, not a lexical item.* Katzir's alternatives are built from
    the lexicon. Here the alternative of an entry is its kernel, whether or not a word names it. The
    alternative of *bent* is *not bent*, and by R2-108 that is not *straight*. §4.2.1 already notes that
    the kernel of \(\chi_{\textit{all}}\) "is a field that no utterance of the inventory names". In
    Katzir's system *straight*, a lexical item of the same category, is an alternative of *bent*.
  - *Point 9 is reworded.* It said the alternative is "the complement on that axis". On the present stance
    it is the kernel, and whether what can be affirmed of the two covers the domain is suspended (§5.0).
  - *Point 7, most, is stated without a second alternative.* In Katzir's system *most* enters the set by
    the substitution that admits *all*, so *some* implicates *not most* by default. Here a cut at *most*
    is a position of the one cut \(\theta_A\), obtained with effort because it is not the default. The
    difference in prediction stands. The paper has no data on it, so it would be stated and not
    evaluated.
- **The agent's proposal for what §5.1 carries**, in *What the proposal answers about alternatives*:
  - similarities: point 1 in its weak form (the two solutions are Katzir's \(\phi'\) and \(\phi''\)),
    and point 3 (both allow a non-default alternative at a cost);
  - differences: point 5 as rewritten (nothing has to be excluded), point 6 with point 10 (one
    alternative, not a set of substitutions), the new kernel point with point 9, point 7 as a stated
    difference in prediction, and point 8 (graded, not categorical);
  - left out: points 4 and 11, which describe the frameworks and not the proposal; point 2 is withdrawn.

*Question 3 (Q79 (c) and (d)): the examples, exposure, and placement.*
- **(c), the pointer to exposure.** The user's remark has two parts: non-lexicalized cuts "are usually hard
  to obtain in inference", and some are obtained "with some effort".
  - *Status of the present gain* says accessibility "behaves like an exposure-sensitive quantity" (Ronai
    & Xiang, 2024) and that the present architecture encodes exposure across trials, in \(\theta_u\).
    Katzir's gloss of the lexicon, "a set of easily accessible constituents" (fn. 9), is the same notion.
  - The present stance puts the cut on two time scales. Which cut points are available is a matter of
    exposure, across trials. Where \(\theta_A\) settles is within the trial, and "with effort" belongs
    there. What anchors \(\theta_A\) is item 7 of *What remains to be derived*.
  - A pointer is therefore consistent, provided it claims no mechanism: the sentence would point to
    *Status of the present gain* for accessibility and to item 7 for the anchor. Saying that lexicalized
    cut points *are* the anchors exposure supplies would be a new claim, and R2-106 rules out deriving it
    here.
  - One observation. The two solutions for *some* differ in lexicalization: *all* is a word, and *not all*
    is the O corner, which §5.1 mentions. The user holds that both are valid interpretations, so
    lexicalization bears on how readily a cut is obtained and not on whether a solution is valid.
- **(d), placement.** The examples now carry three things, and they belong in three places.
  - Binarity and the several solutions (*Mary came*, *some*): in *The design: one opposition per level*,
    after the design bullet, as drafted.
  - That the cut is not forced to sit at *all*: the same place, with a pointer forward to *A conjecture on
    the alternative cut*, since it is the cut that the conjecture makes a state.
  - That the symmetry problem does not arise: in *What the proposal answers about alternatives*, with the
    comparison with Katzir.

**Questions, as they now stand.**
- **Q83 (a).** Reading A or reading B?
- **Q83 (b).** Cardinality, kernel or affirmability?
- **Q82.** Is the proposed selection right, with the kernel point added and the difference on *most*
  stated as a prediction?
- **Q79 (c).** The pointer without a claim of mechanism?
- **Q79 (d).** The three-way placement?

### 17.25 Reading A; a third solution for *some*; Q82 and Q79 approved (the user, 2026-10-01; not applied)

> 1. Reading A sounds good. But I have one question: if we take Reading A, what would be the status of the locality claim? Can we still have m=1 by this reading? For the three reasons you gave on why the symmetry problem doesn't arise, I agree. For the first reason on cardinality, I want to say that it is possible to resolve the cut such that the negation include the conjunction of both all and not all (just like the third entry of the Mary came example in my handwritten note, but I forgot to add it to the some example), in which case theta_A would sit at -theta_L, making the resolved region universally false on the scale. My conjecture is that this outcome would be resisted by utility; this needs to be verified when the dynamics is explicitly derived
> 2. approved.
> 3. approved.

**Rulings (R2-113).**
- **Q83 (a): reading A.** The second interpretation is the whole domain *some* leaves open, with *all* not
  excluded.
- **Q83 (b): all three reasons** (cardinality, kernel, affirmability) are accepted, the first with a
  qualification.
- **A third solution for *some*.** The alternative can be solved so that the negation takes in both *all*
  and *not all*, as the third line of the *Mary came* example negates both constituents. \(\theta_A\) then
  sits at \(-\theta_L\), and the resolved region is false everywhere on the scale. The user's conjecture
  is that the utility level resists this outcome. It is to be verified when the dynamics are derived.
- **Q82:** the selection of Katzir's points is approved, with the kernel point added and *most* stated as a
  difference in prediction.
- **Q79 (c):** the pointer to exposure, with no claim of mechanism. **Q79 (d):** the three-way placement.

**The user's question: on reading A, is \(m=1\) still available, and what is the status of the locality
claim?**
- *What \(m\) counts.* \(m\) is the number of utility dimensions needed to separate the entries a level
  holds. One column separates one complementary pair on one domain (nb appdx. C §2). A second dimension is
  forced when the inventory contains two pairs of entries whose differences have opposite parity, which
  with symmetric thresholds takes three utterances (§3.5).
- *What reading A adds.* The three solutions for *some* are three positions of the one cut \(\theta_A\): at
  the top of the domain (*not all*, nothing excluded), at *all* (*all* excluded), and at \(-\theta_L\)
  (everything excluded). At each position the level holds one pair, the region below the cut and its
  kernel above. The number of oppositions at the level is one. So \(m=1\) is still available.
- *The condition.* The solutions must be positions that one cut takes, one at a time. If *all*, *not all*
  and their conjunction were held at one level together, as three entries, the level would have a
  three-member inventory, and the argument that forces \(m=2\) on the present inventory would apply to
  it. The user's wording carries the condition: \(\neg u'\) is *the* alternative, and it is solved in one
  way or another.
- *The status of the claim.* It is unchanged, and it is no stronger than before. The locality of the
  plasticity rule is derived at \(m=1\) for the present rule and a fixed pair of entries. That it holds
  when the pair's cut is a state settled within the trial is not derived. It falls under items 6 and 7 of
  *What remains to be derived*: one fixed column separates one pair on one domain, and whether it serves
  the pair at every position of the cut is not established.
- **Task S5-29.** *Motivations*, *Locality*, *How far it holds* gains: "The result is for a fixed pair. The
  alternative of an entry can be solved in more than one way (the examples above), and the claim requires
  that the solutions be positions of one cut, taken one at a time, not entries held together at a level.
  That one column serves the pair at every position of the cut is not derived (items 6 and 7 below)."

**A point of notation that reading A raises (Q99).** In the architecture's coordinates \(+\theta_L\) is the
lower edge of the cell of *all*, not the top of the scale. On reading A the *not all* solution gives the
whole domain, so its upper end is the top of the scale, above \(+\theta_L\). The text will therefore write
the second interpretation as "the whole domain *some* leaves open" and not as \([-\theta_L,\theta_L]\).
The conjecture's last bullet asks whether \(-\theta_L\) and \(+\theta_L\) "form a tight bound on
\(\theta_A\)". On reading A the three solutions run from \(-\theta_L\) to the top of the scale. Q99 asks
whether that bullet's upper bound should be the top of the scale too.

**The *some* example, with the third solution** (replaces §17.12's two sub-bullets).

> - *Some.* Scalar resolution needs negation along one axis only, the scale. The alternative still has more than one solution, and each is a position of the alternative cut \(\theta_A\).
>   - If the alternative is *all*, the cut sits at *all*, and *some* is interpreted as \([-\theta_L,\theta_A]\): *some*, with *all* excluded.
>   - If it is *not all*, *some* keeps the whole domain its entry leaves open, with *all* not excluded.
>   - Both are valid interpretations of *some*.
>   - The alternative can also be solved so that the negation takes in both *all* and *not all*, as the third solution for *Mary came* negates both constituents. The cut then sits at \(-\theta_L\), and the resolved region is false everywhere on the scale. The conjecture is that the utility level resists this outcome. It is to be verified when the dynamics of the alternatives level are derived (item 7 below).

**The symmetry-problem bullet, with the three reasons** (replaces §17.12's; placed in *What the proposal
answers about alternatives*).

> - **The symmetry problem** (Katzir, 2007, pp. 672–674) takes a different form here. For Katzir, *all* and *some but not all* are two alternatives of *some*. Denying both contradicts the utterance, only an ignorance inference follows, and one of the two has to be excluded from the set.
>   - *Cardinality.* The set here has two members, the meaning the utterance is resolved to and its negation, so the two are not two alternatives. The contradictory outcome is still a possible solution: the one in which the cut sits at \(-\theta_L\). It is not excluded by the structure. The conjecture is that the utility level resists it.
>   - *Kernel.* Katzir's two alternatives are *all* and its kernel within the domain of *some*. Here that pair is the alternative set itself.
>   - *Affirmability.* The contradiction is Boolean: denying *not all* is taken to affirm *all*. If denying a statement does not affirm its negation (§5.0), denying *not all* leaves *all* not excluded and does not affirm it. This is stated and not derived.

**Task S5-19, amended again.** Item 7 gains a sub-bullet:

>    - whether the utility level resists the solution in which \(\theta_A\) sits at \(-\theta_L\) and the resolved region is empty;

**The comparison with Katzir, as approved (Q82).** Point 5 of §17.12 is amended by the above: the
contradictory outcome is not excluded by the structure, and what resists it is conjectured.

**Questions.**
- **Q99.** In the conjecture's last bullet, is the upper bound in question the top of the scale?
- Every other question on §5.0 and §5.1 is closed. The specification is spread over §§17.5–17.25, and a
  consolidated text of the two sections follows as §17.26 for the user's word to apply.

### 17.26 §5.0 and §5.1: the consolidated text (2026-10-01; not applied; awaits the user's word)

This section collects what §§17.5–17.25 specify into one text for each section. It adds nothing that is
not ruled or drafted above, except the four points listed under *Changes made in consolidating*. Where
this text and an earlier subsection differ, this text is the later one. Amended in place by §17.27 (R2-114): the solution at \(-\theta_L\) is not a
contradiction; by §17.28 (R2-115): no readmission holds at high lexical strength; by §17.30 (R2-116): the upper cut
is treated as the lower; by §17.31 (R2-117): \(\theta_A\) is inclusive; by §17.32 (R2-118): a minimum adjective is true on
\([\theta_A,\theta_L]\); by §17.36 (R2-121): Conjecture II heads the conjecture subsection; by §17.41 (R2-122): a conjecture on
the O corner is added; by §17.42 (R2-123): what separates *not all* from a minimum adjective is the type;
and by §17.44 (R2-125): two footnotes citing Chierchia (2010).

**Changes made in consolidating.**
1. *Zero and one* names the conjecture "Conjecture III", and §17.23's separate statement of it is folded
   into that bullet.
2. In the first candidate, "Its minimum antonym, true everywhere else, is affirmative" assumed the
   partition, which Conjecture III denies. It becomes "A minimum adjective, true of whatever exceeds its
   zero, is affirmative".
3. In the second candidate, "on one physical scale" becomes "on the scale they share".
4. The comparison with Katzir is written out from the selection approved in R2-113. It had been a list of
   points, not text.

**§5.0.**

> ## 5.0 Locating the asymmetry between zero and one by elimination
>
> - **Zero and one.** Zero and one are the two endpoints of a scale. An adjective and its antonym occupy the same scale, the same degrees along the same dimension, and order it in opposite directions (Kennedy & McNally, 2005, p. 351). What makes the scale shared is its identity, not the presence of both adjectives in one ensemble during inference. In its own ordering, a minimum-class adjective is true above zero and a maximum-class adjective is true at one. The reflection \(R\) exchanges the two, so an asymmetry between the two classes is an asymmetry between zero and one. For a minimum adjective and its maximum antonym, the one's zero and the other's one are the same degree, the absence of the substance the scale measures. Conjecture III is that such a pair occupies the scale without partitioning it: a partition of the scale rests on an entry and its kernel, \(\{\chi,\ker\chi\}\) (§3.4), not on antonymy.[^totalpartial]
> - **What a scale's identity is.** A scale can be identified in more than one way, and each way is well defined once it names the maps under which two scales count as the same. As a set of degrees, they are the bijections. As an order without a direction, the monotone bijections, increasing or decreasing; for an interval these are also the homeomorphisms. As an order with a direction, the increasing ones. With a metric, the isometries. A notion is well defined under an identity when those maps preserve it.
>   - An entry's truth region, its kernel, and whether two entries partition the scale need only the set. Conjecture III is therefore independent of which identity is chosen.
>   - Whether a truth region is open or closed, and whether two cuts coincide, need the order without a direction.
>   - Which endpoint is zero needs the direction. Under the order without a direction the reversal is an isomorphism and exchanges the endpoints, so nothing can be said of zero that is not said of one.
>   - The reflection \(R\) and the mirror image of a cut need the metric, which the architecture's grid supplies.
> - **Two reversals.** The truth values and the scale each have a reversal. On \(\{0,1\}\) it is negation, \(\neg\), which exchanges 0 and 1. On \([0,1]\) it is the reflection \(R\colon s\mapsto1-s\). \(\{0,1\}\) is the two-element Boolean algebra. Its dual is the algebra in which conjunction and disjunction change places, as do 0 and 1, and negation is a dual isomorphism: it carries the algebra onto its dual (Givant & Halmos, 2009, pp. 20–22, 100). It is the only map that does, since the one other bijection of \(\{0,1\}\) is the identity. The scale is not a Boolean algebra: it is a chain in which only 0 and 1 have complements. Many maps reverse its order, and \(R\) is the one among them that also preserves distances and midpoints. Each reversal is a homeomorphism, a map continuous in both directions, provided that every set of truth values counts as open.
> - **The flip.** A lexical entry assigns a truth value to each degree, so it is a map \(\chi\) from the scale to the truth values. The flip sends \(\chi\) to \(\neg\circ\chi\circ R\): reverse the scale, then negate. In the architecture, a minimum adjective's entry is its maximum antonym's entry, flipped, at every \(n\) (§4.2.1).
> - **The architecture is symmetric under the flip.** The grid and its measure are unchanged by \(R\), the two columns of the utility basis have definite parity (nb appdx. C), one \(\theta_L\) fixes both endpoints, and a minimum item's elicited prior is its antonym's reversed (§4.2.6). A minimum item is therefore its antonym's item, reflected, under the kernel of its antonym's entry. On the shared scale the flip leaves negation alone, so in the architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. That is a consequence of one \(\theta_L\) fixing both endpoints (§4.2.1), not a property of antonymy, and it is what Conjecture III denies. One consequence is that the reflected O corner, \(\{1\}\), is as representable as \(\{0\}\); why no language has a word for that corner is the subject of a conjecture in §5.1. Two things are not mirrored. One is \(\mu_u\), the terminating prior, whose sign does not reach the belief here (§4.2.5). The other is the pair \((n,\Lambda)\) fitted per class, which belongs to the comparison and not to the architecture (§4.2.2).
> - **The argument.** Whatever a model computes from structure the flip preserves, it computes for a flipped item as the flip of what it computes for the original. A model symmetric under the flip therefore cannot treat a maximum adjective and its minimum antonym differently, except in ways the flip itself carries over. An asymmetry observed between the two is thereby located: it rests on some structure the flip does not preserve. That the flip is a homeomorphism says little by itself, because a homeomorphism preserves only which sets are open. The argument's force comes from how much more \(R\) preserves: distance, midpoints, uniform measure, and the order up to a consistent reversal. Few structures are left to look at.
> - **Which asymmetry.** §4.2 found two.
>   - The minimum class's posterior departs from its own truth judgements, and the maximum class's does not (§4.2.6). This asymmetry does not require a broken symmetry. The flip does not preserve the size of a truth region: it sends a region of measure \(m\) to one of measure \(1-m\). A maximum adjective keeps the endpoint's cell, and literal conditioning leaves nothing further to settle. Its flip keeps everything but one cell. The architecture, whose flip is exact, produces the direction of this asymmetry (§§4.2.4–4.2.5).
>   - The truth regions of a maximum adjective and its minimum antonym are not complementary: some images are judged neither (§4.2.1). A model symmetric under the flip cannot produce this. It is the asymmetry the argument locates.
> - **First candidate: truth and falsity are not interchangeable.** In Boolean logic whatever is not false is true, and some statements are true only vacuously. To affirm a statement asks for more: that it is not false does not suffice to affirm it as true. Affirmability can be mapped to Boolean logic and is not reduced to it. Negation is a dual isomorphism only if truth and falsity are treated alike, and on this view they are not. Vickers (1989, pp. 6–8) gives one formal account of such a distinction, for assertions judged on finite observations.[^supervaluation] An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse, and an assertion with a boundary case becomes affirmative or refutative as the boundary is excluded or included. On this reading a maximum adjective and its minimum antonym are assertions of different kinds. On a continuous scale a maximum adjective is true at the endpoint alone. Like Vickers's example of a height of exactly six feet, it can be refuted and never affirmed, and its truth region is closed, with no interior. A minimum adjective, true of whatever exceeds its zero, is affirmative, with an open truth region. In topological terms, only \(\{\text{true}\}\) is then an open set of truth values, and negation is not continuous. If each adjective is read affirmatively, what can be affirmed of each is an open region, and the two regions omit the boundary between them. At a finite resolution the endpoint's region has a width, and so does the boundary that belongs to neither adjective. The architecture's grid makes every cell both open and closed. That erases the distinction, which is why its flip is exact.
> - **Second candidate: the two cuts are not mirror images.** \(R\) sends a cut at \(t\) to a cut at \(1-t\). With one \(\theta_L\), a maximum adjective's cut and its minimum antonym's are reflections of each other, so on the scale they share they are the same cut seen from its two sides. If the two cuts are fixed separately they need not coincide, and the degrees between them belong to neither adjective. This candidate changes nothing about truth values.
> - **How the candidates relate.** Either suffices for a gap between antonyms. The first places the gap at the boundary and gives it the width of the resolution. The second gives it whatever width separates the cuts. Nothing prevents a model from having both: two separate cuts are two open regions with a region of positive width between them. Whether the two are essentially the same solution is left open (§5.1).
> - **What the data add.** The gap comes from the minimum adjective, whose judged truth falls off toward the shared endpoint, while the maximum adjective is judged true at the endpoint image only. The gap spans several positions and is wider under artefacts (§4.2.1). Neither candidate predicts its width. *Full* and *empty*, both maximum-standard, are related by \(R\) alone, without negation, and they lie near the contraries the architecture predicts (§4.2.1). Every minimum adjective in the data has a maximum antonym on the same images, so the data cannot separate the flip from the minimum standard (§4.2.6).
> - **No position is taken** between the candidates, and none on whether they are essentially one solution. §5.1 introduces an alternatives level, identifies it as one resolution of the asymmetry, and states a conjecture that connects the two candidates.
>
> [^totalpartial]: Rotstein and Winter (2004, pp. 259, 265, 280) propose that a pair of a total and a partial adjective, such as *dry* and *wet*, is complementary only by default. The total adjective's standard is fixed at the lower bound of the partial adjective's scale, the partial adjective's standard can lie anywhere on that scale, and in some contexts an object is neither: a moist towel may be deemed neither wet nor dry. Kennedy and McNally (2005, p. 359) hold the opposite for such pairs: *the door is not open* entails *the door is closed*.
>
> [^supervaluation]: Supervaluation gives another. A vague predicate has a positive extension, a negative extension and a gap between them, and a statement is definitely true when it is true on every way of making the context fully precise (Chierchia, 2010, pp. 118–119). What is not false is then not thereby definitely true, and a case in the gap is neither. The two accounts treat negation differently. Under supervaluation negation is classical on each way of making the context precise, so a tautology is definitely true even where the predicate has no stable value. On Vickers's account negation turns an affirmative assertion into a refutative one (1989, p. 8), so the negation of what can be affirmed is not itself something that can be affirmed. No choice is made between the two here.

**§5.1.**

> ## 5.1 Specification of an alternatives level
>
> ### The design: one opposition per level
>
> - **The design.** Replace the flat three-member inventory with a cascade of complementary pairs. Each level holds a pair, and only a pair, of entries, each the kernel of the other (§3.4). Each level then contains one opposition, and the utility level requires one dimension, \(m=1\).
> - **Binarity: two examples.** An alternative set has two members: a meaning \(u'\) of the utterance \(u\), and its negation \(\neg u'\), the alternative. The set is binary by construction. What varies is how \(\neg u'\) is solved.
>   - *Mary came.* This is not a case of scalar resolution. It shows that a compound expression admits several solutions. With negation on the predicate, the alternative is *Mary did not come*, or *Mary left*. With negation on the subject, it is *someone else came*. With negation on both, it is *someone else did not come*. Each solution is still a single alternative.
>   - *Some.* Scalar resolution needs negation along one axis only, the scale. The alternative still has more than one solution, and each is a position of the alternative cut \(\theta_A\), which for *some* is the upper end of the resolved region. The cut is inclusive: the region contains the degree at which the cut sits. If the alternative is *all*, \(\theta_A\) lies below \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_A]\), with *all* excluded. If it is *not all*, \(\theta_A\) sits at \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_L]\), with *all* admitted. Both are valid interpretations of *some*.
>   - *A third solution.* The alternative can also be solved so that the negation takes in both *all* and *not all*, as the third solution for *Mary came* negates both constituents. The cut then sits at \(-\theta_L\), and the resolved region is false everywhere on the scale. This is not a contradiction: at high lexical strength, whatever the solution of \(\theta_A\), the alternatives level does not readmit the region below \(-\theta_L\), which the lexical level excludes. The conjecture is that the utility level resists this outcome. It is to be verified when the dynamics of the alternatives level are derived (item 7 below).
>   - *Where the cut sits.* The structure does not force the negation to cut at *all*. It could cut at any point of the domain on which the entry is true. Cuts that are not lexicalized are hard to obtain in inference, so the cut usually falls at a lexicalized one. There are exceptions: with some effort, *some* can be read as not (*most* and *all*), a cut at *most*. How accessible a cut is belongs with exposure (*Status of the present gain*), and what anchors the cut within a trial is not derived (item 7). The cut as a state is the subject of *A conjecture on the alternative cut*.
> - A binary opposition can be represented by one log-odds coordinate. Complementation becomes an affine, order-reversing map \(x\mapsto c-x\), so no softmax normalization over alternatives is required.
> - Affine maps preserve the concavity proof if every new direction has a finite-variance anchor. An unanchored direction would remain flat.
> - The mass position criterion is already binary: \(q_H(\textit{all}\mid\textit{some})<1/2\) is equivalent to negative log-odds for the all-region against its complement. A level representing that opposition could report the criterion through the sign of one unit rather than through a global normalization.
> - This saving is partial. The cell log-odds still requires sums within the two regions unless the level directly represents the aggregate. The mass shift criterion also remains a comparison between two normalized beliefs and has no corresponding one-unit form.
> - What becomes of tilt and width (§3.5) is a conjecture, not a derived result. Within one level of three utterances, a single utility dimension either loses one of the two coordinates or fuses them in a ratio its column fixes (nb appdx. C §§5–6, 9). In a cascade, each opposition is carried by the log-odds unit of its own alternatives level. The conjecture is that tilt and width become patterns across those units: shifting the log-odds at the cut \(-\theta_L\) and at the cut \(+\theta_L\) towards the same end is a tilt, and shifting both outwards, or both inwards, is a change of width. Because the log-odds units are states inferred within the trial rather than learned gains, width would then be settled within the trial rather than fixed by a column. Whether the units' effects compose this simply depends on the items below that remain to be derived.
>
> ### Motivations
>
> - Four considerations motivate the design. They rest on grounds of unequal strength, and each is stated with its ground and with how far that ground can be relied on.
> - **Locality.** *Ground: a derived result.* With one opposition per level, the utility level requires one dimension, and at \(m=1\) the plasticity rule is local (nb appdx. B). Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one cut per level, and one gain for the architecture. *How far it holds:* the result is about the present learning rule at \(m=1\), for a fixed pair. The alternative of an entry can be solved in more than one way (the examples above), and the claim requires that the solutions be positions of one cut, taken one at a time, not entries held together at a level. That one column serves the pair at every position of the cut is not derived, and neither is that a cascade's composed maps preserve the result (items 2 to 4, 6 and 7 below). Two further routes stand beside this one: giving each utility unit its own gain (Millidge et al., 2022), and approximating a shared weight by local means (Pogodin et al., 2021), whose transfer to units with different profiles is untested (§3.4).
> - **Complexity.** *Ground: a conditional design argument.* It is the same problem as locality, seen from its other side. Locality limits what a unit computes to its own afferents, and so bounds the work done at a level;[^localcomplexity] the complexity argument asks how many such levels a resolution needs.
>   - Treat scalar resolution as a negative search over the scale. Semantic content excludes a region, and pragmatic strengthening would exclude again within the remaining domain.
>   - The search space contains \(n+1\) distinguishable states. The inventory at a level determines the branching factor.
>   - A cascade of balanced binary cuts would resolve the scale in \(O(\log n)\) levels, provided that each level performs bounded work and cuts remain balanced at every depth.
>   - *How far it holds:* this is not a derived bound or an empirical result. The current inventory \(\langle\textit{no},\textit{some},\textit{all}\rangle\) does not demonstrate the logarithmic saving, because its two cuts remove endpoint cells and leave the interior unresolved. An inventory containing *most*, whose threshold lies at the log-odds midpoint, is the first relevant test of a balanced interior cut.
> - **The asymmetry between antonyms.** *Ground: an observation and an argument.* Experiment 2's truth judgements leave a gap between antonyms (§4.2.1), and §5.0 shows that no model symmetric under the flip can produce it. An alternatives level brings a threshold of its own, \(\theta_A\), and two ways of placing it are open.
>   - In the first, \(\theta_L\) fixes one endpoint and \(\theta_A\) the other: a minimum adjective is true on \([\theta_A,\theta_L]\), with \(\theta_A\) at its zero end. The two cuts are then fixed separately, which is §5.0's second candidate, and the asymmetry is resolved. The reflection no longer leaves the architecture unchanged, so the equal representability of \(\{0\}\) and \(\{1\}\) need not survive. Whether this option also gives consistent strengthening is not established.
>   - In the second, both lexical cuts are kept, at \(-\theta_L\) and \(+\theta_L\), and \(\theta_A\) is a further cut between them. The cut then lies inside the domain the entry leaves open, whatever the base world prior, so this option would give consistent strengthening. The flip remains a symmetry, and the asymmetry is not resolved.
>   - The choice between them is left open. *How far the ground holds:* the argument is exact. The observation depends on reading a mean judgement as a truth value and rests on 11 and 12 image sets (§4.2.1). Neither placement is derived.
> - **Consistent strengthening.** *Ground: an inference from measured floors.*
>   - The mode position criterion is what the present architecture supplies: at \(Z=6\), H1 holds over its whole domain (§4.1.0). The settled field already determines a mode, subject to the further operation of locating it (§3.6). The shift criteria compare the settled belief with a constructed literal baseline and therefore require more machinery.
>   - The shift criteria are not met consistently. The utility level moves the settled mode downward only where the literal listener's mode lies near the cell of *all*, and upward elsewhere (§4.1.0). Across the concentration plane, sharpening the base world prior lowers the floor of the shift criteria and raises the floor of the position criteria, for the mode and for the mass read-out alike (§4.1.5). A drain keyed to an alternative rather than to the base world prior's mass could lower the first without raising the second.
>   - *How far it holds:* this is an inference from the measured floors, at \(Z=6\), and not a result from an implemented alternatives level. The working conjecture is relative to the present architecture: consistent shift is what the present architecture cannot supply and an alternatives level might supply. One architecture cannot establish that within-trial competition is necessary in general. The literal listener cannot be directly observed as a behavioural condition: it is computed from an elicited world state prior and stipulated semantics in every account that uses it, so empirical claims about strengthening are relative to those assumptions (§4.1.1).
>
> ### A conjecture on the alternative cut
>
> - **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, the form \([\theta_A,\theta_L]\) of a flipped *some*. The classes differ in where the cut lies: just above zero for the minimum class, in the interior for the relative class, probably as for *most*, and at one for the maximum class, where the form coincides with *all*. On the scale an antonym pair shares, the minimum adjective then has the form of a flipped *some* and its maximum antonym the form of *some*. The conjecture follows the comparison of §4.2 and is not tested by it. What §4.2 ran is the class-to-entry map (§4.2.1), which has no alternatives level: it is the case of the conjecture in which each class's cut rests on a lexical cut.
> - **The cut as a state.** The alternative cut \(\theta_A\) is a state settled within the trial. For a minimum adjective it lies at the zero end, with the lexical cut at the other: that is the point of the flip (§5.0), which the minimum class involves and the maximum class does not. The non-affirmable character of zero may be realized in that cut: a \(\theta_A\) that hovers near zero without resting on it. How \(\theta_A\) approaches zero may then differ from how it approaches one, because zero cannot be affirmed.
> - **What this connects.** §5.0 lists two candidates: that truth and falsity are not interchangeable, and that the two cuts are not mirror images. A cut that hovers has the first candidate's non-affirmability realized in the second candidate's cut.
> - **What is suspended.** Whether the two candidates are essentially the same solution is not decided here: the paper claims neither that they are one nor that they are distinct. That could be established only after the dynamics of the alternatives level are derived in full and compared with what Vickers (1989) proposes about affirmability.
> - **What it leaves open.** If the cut is such a state, it is unclear whether the lexical cuts \(-\theta_L\) and \(+\theta_L\) form a tight bound on \(\theta_A\), or whether \(\theta_A\) may cross them while it is being resolved. The proposal is that at high lexical strength a crossing of either cut is resisted, and that at low lexical strength it is possible. At the lower cut this is the design's refusal to readmit: the region below \(-\theta_L\), which the lexical level excludes, is not readmitted at the alternatives level. Neither half of the proposal is derived (item 7 below).
>
> ### A conjecture on the O corner
>
> - **The gap.** Of the four corners of the square of opposition, *all*, *some*, *no* and *not all*, the last, the O corner, is not lexicalized as one word, in the quantifiers or in the other categories that have such a square (Horn, 1972, as reported by Katzir & Singh, 2013 **[verify]**).
> - **What the corner is here.** *Not all* is the reflection of *some*, and the kernel of *all* (§5.0). *Some* is resolved as \([-\theta_L,\theta_A]\), with the lexical cut at the zero end and the alternative cut, inclusive, towards one. Its reflection is \([\theta_A,\theta_L]\): the lexical cut at the *all* end, and the alternative cut towards zero. That is the form of a minimum adjective (Conjecture II). In the present architecture the two are equally representable (§5.0), so the gap is not produced by it.
> - **Conjecture IV.** *Some* and *not all* differ in what their literal readings require. *Some* admits *all* when \(\theta_A\) sits at \(+\theta_L\), and the cut can sit there. *Not all* admits *none* only when \(\theta_A\) sits at \(-\theta_L\). If the alternative cut hovers near zero without resting on it, as conjectured above, the literal reading of *some* can be settled and that of *not all* cannot. The conjecture is that an entry of the type of a quantifier requires a settled literal reading to be lexicalized, and that an adjective does not. A minimum adjective has the form of *not all*, and its cut hovers in the same way. Being an adjective, it is lexicalized all the same.
> - **Beside Horn's account.** For Horn the O corner need not be lexicalized because *some* implicates it. By the same reasoning *some* need not be lexicalized if the O corner is, and the tie is broken by counting negations: of two inventories that cover the same ground, the one with fewer negations is lexicalized (Katzir & Singh, 2013 **[verify]**). That takes as given which corners are the negative ones. On Conjecture IV the choice of *some* over the O corner would follow from the asymmetry between zero and one.
> - **What remains to be derived for it.**
>   - That \(\theta_A\) can rest at \(+\theta_L\) and cannot rest at \(-\theta_L\). This is the dynamics of the alternative cut, which are not derived (item 7 below).
>   - Why an entry of the type of a quantifier requires a settled literal reading and an adjective does not. The architecture does not distinguish the two types: under Conjecture II a quantifier and an adjective take entries of one form on a scale. Conjecture I, on which predicates with unstable atomicity have weaker lexical strength (§5.2), may bear on the difference; the link is not derived.[^countmeasure]
>   - What it is for an entry to be lexicalized. In the present architecture the inventory is stipulated and the lexical level is clamped (§3.3), so nothing in it says which entries a lexicon holds. The conjecture needs an account of how an entry is acquired, in which a quantifier whose literal reading cannot be settled fails to be acquired.
>   - A criterion for which end of a scale is zero that does not rest on which items are lexicalized. §5.0 takes zero to be the absence of the substance the scale measures; what fixes the substance is not specified.
>   - Why the complex form *not all* is available while a single word is not.
>   - Whether the conjecture carries over to the connectives and the modal verbs, which have the same gap and are not scales of degrees in the architecture.
>
> ### What the proposal answers about alternatives
>
> - §1.6 puts four questions to any account that uses an alternatives set. The proposal's answers:
>   1. *Cardinality.* Exactly two members: a meaning of the utterance and its negation. Two is both the minimum and the maximum.
>   2. *Every entry on the scale?* No. A level holds one pair, and the scale's other entries belong to other levels of the cascade.
>   3. *Selection.* By where negation cuts the domain on which the entry is true. The structure does not fix the cut. A lexicalized cut is readily obtained, and others only with effort.
>   4. *Motivation.* The set is computed because one opposition per level is what a local learning rule supports, and, under the conditional argument above, because a cascade of binary cuts is the cheaper search.
> - **The symmetry problem** (Katzir, 2007, pp. 672–674) does not arise here. For Katzir, *all* and *some but not all* are two alternatives of *some*. Denying both contradicts the utterance, only an ignorance inference follows, and one of the two has to be excluded from the set.
>   - *Cardinality.* The set here has two members, the meaning the utterance is resolved to and its negation, so the two are not two alternatives.
>   - *No readmission.* The solution that denies both exists here too: the cut sits at \(-\theta_L\). It is not a contradiction. The alternatives level cuts only within the domain the lexical level leaves open, and at high lexical strength, whatever the solution of \(\theta_A\), the region below \(-\theta_L\) is not readmitted. In Katzir's case the contradiction arises because denying *some but not all* reaches outside *some*, into what the utterance excludes. Here the denial stays inside the domain, and the outcome is a resolved region that is false everywhere on the scale. The conjecture is that the utility level resists that outcome. At low lexical strength the lexical exclusion is itself defeasible (§3.2), and the cut may still cross \(-\theta_L\).
>   - *Kernel.* Katzir's two alternatives are *all* and its kernel within the domain of *some*. Here that pair is the alternative set itself.
>   - *Affirmability.* The contradiction is Boolean: denying *not all* is taken to affirm *all*. If denying a statement does not affirm its negation (§5.0), denying *not all* leaves *all* not excluded and does not affirm it. This is stated and not derived.
> - **Beside Katzir's structural alternatives.** Katzir (2007, pp. 678–679) builds the alternatives of an utterance by deleting constituents and by replacing them with items of the same category from the lexicon.
>   - *Shared.* The two interpretations of *some* above answer to his two symmetric alternatives. Both accounts admit a non-default alternative at a cost: he admits material from outside the lexicon when it is present in the utterance or nearby (pp. 685–686), and here a cut that is not lexicalized is obtained with effort.
>   - *One alternative, not a set.* His set has no fixed size. With the lexicon as source it holds every determiner that can replace *some*, and for a compound expression every substitution at every constituent together. Here each solution is one alternative.
>   - *A kernel, not a lexical item.* His alternatives are built from the lexicon. Here the alternative of an entry is its kernel, whether or not a word names it. The alternative of *bent* is *not bent*, which under Conjecture III is not *straight*. In his system *straight*, an item of the same category, is in the set.
>   - *Most.* In his system *most* enters the set by the substitution that admits *all*, so *some* implicates *not most* by default. Here a cut at *most* is a position of the one cut and is obtained with effort. The two accounts differ in what they predict, and the difference is not evaluated here.
>   - *Graded, not categorical.* His bound is a definition: a structure is in the set or it is not. Here a cut that is not lexicalized is hard to obtain, not impossible.
>
> ### What remains to be derived
>
> - Let \(\varphi_a\) be the real-valued log-odds state of the alternatives level, and let \(\chi_D\) identify the domain selected by its sign. The following elements remain unspecified:
>   1. the reference point of the affine involution on the restricted domain;
>   2. the new form and Jacobian of \(g_L\);
>   3. whether the alternatives level carries exclusion as the lexical level does, that is, whether the exclusion-coding argument re-anchors at the new level;
>   4. the new error unit, variance, and proof that the composed maps remain affine and strictly concave;
>   5. the terminating prior. With one utility dimension, \(\mu_u\) is a single real value. If the exposure ensemble is one complementary pair, the lexical term cancels from the aggregate drive (§4.2.5), so a learned gain exists only if both \(\mu_u\) and the base world prior's projection on the one column are nonzero; a nonzero \(\mu_u\) is not enough;
>   6. what the one utility dimension does in a cascade: on which domain its single column is defined, and which contrast it carries once the oppositions are carried by the alternatives levels' log-odds units. One column separates one complementary pair on one domain (nb appdx. C §2); how one column serves several domains is not established;
>   7. the dynamics of the alternative cut \(\theta_A\), on which the conjecture above depends:
>      - the term of the free energy that \(\theta_A\) enters, and what anchors it;
>      - where \(\theta_A\) is placed relative to \(\theta_L\), in either of the two placements above;
>      - whether its approach to zero differs from its approach to one;
>      - whether \(\pm\theta_L\) bound it: the proposal is that a crossing of either is resisted at high lexical strength and possible at low lexical strength;
>      - whether the utility level resists the solution in which \(\theta_A\) sits at \(-\theta_L\) and the resolved region is empty;
>      - whether the involution of item 1 plays a part in breaking the symmetry of the flip (§5.0);
>      - whether the derived dynamics are what Vickers (1989) proposes about affirmability, that is, whether §5.0's two candidates are essentially one solution; and
>   8. for Conjecture IV, the points listed with it above.
> - The alternatives level is therefore a specification with a proposed design, not an implemented result. No evaluation result depends on it.
>
> ### Status of the present gain
>
> - The learned gain \(\theta_u^\ast\) depends on the exposure ensemble, but it is shared across trials and consulted identically for each current utterance. Any implicature produced through this route is conventionalized across exposure rather than computed through current alternatives.
> - Within a trial, the lexical field depends only on the observed utterance, the utility level reaches the belief only through \(\varphi_u\), and the objective contains no unobserved utterance. These facts establish the absence of explicit within-trial competition in the present architecture, not in human processing.
> - Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024; §1.6). The present architecture can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial.
> - Levinson's (2000) default generalized conversational implicatures are the nearest precedent for an inference that is not recomputed from scratch. They still differ from the present gain, because they remain keyed to an alternative set at the utterance and are defeasible within the trial.
>
> [^localcomplexity]: (the text of §17.15.)
>
> [^countmeasure]: A precedent for a difference of this kind is Chierchia (2010). Counting requires a property with stable minimal entities, "the same ones in every precisification" (p. 122), and numerals presuppose such a property (p. 124). Measuring does not: with a property whose atoms are vaguely specified, "we don't know what to count, not even in principle (although we will of course be able to measure)" (p. 118). The comparison takes a quantifier to count atoms and an adjective to measure a degree, which is this paper's reading. Chierchia's claim concerns which nouns combine with numerals, not which quantifiers are lexicalized, and he does not discuss the O corner.

**What is applied with these two sections.**
- §4.2.6's last sentence of *What it means for the architecture*: "is taken up as a conjecture in §5.2"
  becomes "is taken up in §5.0".
- Section 4's changes are those of §17.36 (the class-to-entry map as a stipulation; the conjectures
  moved to Section 5). §4.2.0 does not name Conjecture III, which stands behind no part of the set-up.
- R3-T7's two forward pointers (§3.5's last bullet; §5.6's *m = 2* bullet), as §17.9 lists them.
- The present §5.1's text and the O-corner sentence of the present §5.2 are replaced by the above. §5.2's
  own text is §17.8's and is applied with it or separately, on the user's word.
- Reference list: Vickers (1989) enters, verified (§17.7). Rotstein and Winter (2004) and Kennedy and
  McNally (2005) enter, verified in the user's copies (§§17.37–17.38). The eight
  citations of `[^localcomplexity]` likewise (S5-16).
- §6's item 5 is R3-T4's, in §17.11's wording, and is applied with §6.

**Not in these texts, by ruling:** the probe of §17.17; the data reading of §17.16; any claim on what
causes the asymmetry; any derivation of \(\theta_A\)'s dynamics.

### 17.27 The solution at \(-\theta_L\) is not a contradiction (the user, 2026-10-01; §17.26 amended)

> Another correction, theta_A sitting at -theta_L is not contradictory at all. Unlike Katzir, our structure forbids the region below -theta_L to be readmitted at the A level whatsoever the solution of theta_A is.

**Ruling (R2-114).**
- A \(\theta_A\) at \(-\theta_L\) is not contradictory. The structure forbids the region below \(-\theta_L\)
  from being readmitted at the alternatives level, whatever the solution of \(\theta_A\). This is where
  the proposal differs from Katzir.

**What was wrong.** §17.25 called this solution "the contradictory outcome" and said "it is not excluded by
the structure". Both phrases are withdrawn. §17.25's amendment to point 5 of the comparison with Katzir is
withdrawn with them.

**The agent's articulation of the user's point, to be corrected if wrong.** In Katzir's case the
utterance is \(\phi\) = *some*, and the two alternatives are \(\phi'\) = *all* and \(\phi''\) = *some but
not all*. Denying \(\phi''\) gives *none or all*. With *all* denied too, what is left is *none*, which
\(\phi\) itself excludes: the contradiction comes from a denial that reaches outside the utterance's own
content. Here negation at the alternatives level is taken within the domain the lexical level leaves
open. Denying both yields no part of that domain, and never the region below \(-\theta_L\). The outcome is
a resolved region that is false everywhere on the scale, which is an outcome and not a clash between
levels.

**Changes to §17.26, made in place.**
- *A third solution* (in *The design*) gains: "This is not a contradiction: whatever the solution of
  \(\theta_A\), the alternatives level does not readmit the region below \(-\theta_L\), which the lexical
  level excludes."
- *The symmetry problem* opens "does not arise here" in place of "takes a different form here". Its
  *Cardinality* reason loses the sentences on a contradictory outcome, and a fourth reason, *No
  readmission*, is added between *Cardinality* and *Kernel*.
- The user's conjecture that the utility level resists the outcome stands, and so does item 7's
  sub-bullet on it.

**A consequence for the conjecture's last bullet** (*What it leaves open*; Q99 is still open). The bullet
asks whether \(\theta_A\) may cross the lexical cuts while it is being resolved. By R2-114, a \(\theta_A\)
below \(-\theta_L\) would admit nothing more than a \(\theta_A\) at \(-\theta_L\): the crossing is open as a
question about the state, and closed as a question about what is admitted. The bullet can say so in one
clause, if the user wants it (Q100).

### 17.28 No readmission holds at high lexical strength (the user, 2026-10-01; §17.26 amended)

> By this framing we have denied crossing at high lexical strength. At soft lexical strength, crossing may still happen.

**Ruling (R2-115).** R2-114's "whatever the solution of \(\theta_A\)" holds at high lexical strength. There
the framing denies a crossing of \(-\theta_L\). At soft lexical strength a crossing may still happen. This
answers Q100.

**Where this sits in the architecture.** Lexical strength is \(\Lambda\). At a finite \(\Lambda\) the entry is
a softened truth set, and under the override stipulation a sufficiently concentrated prior overrides it
(§§3.2, 4.1.1). The lexical exclusion below \(-\theta_L\) is therefore itself defeasible when \(\Lambda\) is
soft, and that is the case in which the user leaves a crossing possible. Nothing here is derived, and the
probe of §17.17 is not cited for it.

**Changes to §17.26, made in place.**
- *A third solution* and *No readmission*: "whatever the solution of \(\theta_A\)" is qualified by "at high
  lexical strength".
- *No readmission* gains: "At soft lexical strength the lexical exclusion is itself defeasible (§3.2), and
  the cut may still cross \(-\theta_L\)."
- *What it leaves open* gains: "On this design a crossing of \(-\theta_L\) is denied at high lexical
  strength: the region below it is not readmitted at the alternatives level. At soft lexical strength a
  crossing may still happen."
- Item 7's sub-bullet on the bound gains "as it may at soft lexical strength".

**Still open:** Q99, the upper bound in *What it leaves open*.

### 17.29 Q99 elaborated (2026-10-01; no ruling yet)

> Can you say more about Q99?

**Where the question comes from.** At a finite \(n\) the cell of *all* has a width. In the architecture's
coordinates it runs from \(+\theta_L\), its lower edge, to the top of the scale. On a continuous scale the
two coincide: *all* is the endpoint itself. "The cut sits at *all*" is therefore exact on a continuous
scale and has two readings at a finite \(n\).

**The two lexical cuts are not of one kind for *some*.**
- \(-\theta_L\) is the cut of *some*'s own entry: below it lies what the entry excludes.
- \(+\theta_L\) is the cut of another entry, *all*. *Some*'s own entry excludes nothing there; its open
  domain runs on to the top of the scale.

**The three solutions as positions of \(\theta_A\)** (reading A, R2-113):

| solution | position of \(\theta_A\) | what *some* keeps |
|---|---|---|
| both denied | \(-\theta_L\) | nothing |
| the alternative is *all* | the lower edge of the cell of *all*, \(+\theta_L\) | everything below the cell of *all* |
| the alternative is *not all* | the top of the scale | its whole open domain, the cell of *all* included |

**The two options for the bullet's upper bound.**
- **Option 1: the upper bound is \(+\theta_L\)**, as the bullet now reads.
  - The *not all* solution then lies above the bound. Every reading of *some* that does not exclude *all*
    counts as a crossing, so on the upper side the bullet's question is already answered: \(\theta_A\)
    does cross.
  - The two sides then mean different things. Crossing \(-\theta_L\) would readmit what the lexical level
    excludes, which the design denies at high lexical strength (R2-115). Crossing \(+\theta_L\) only
    leaves *all* not excluded, which reading A allows as a valid interpretation.
- **Option 2: the upper bound is the top of the scale.**
  - The bound is the domain the entry leaves open, at both ends, and the three solutions are its two ends
    and one interior point.
  - Nothing lies above the top, so the upper side is tight by construction. What stays open is the lower
    side at soft lexical strength (R2-115), and whether, in the *all* solution, \(\theta_A\) rests on
    \(+\theta_L\) or hovers near it.
  - This matches the user's own statement that the cut "could have been some arbitrary number on the
    domain that L evaluates to 1" (§17.10), and it keeps both of the user's interpretations inside the
    bound, as the user's notation \([-\theta_L,\theta_L]\) had them.

**The agent's recommendation: option 2, with the bound named by what it is.** The bullet would read:

> - **What it leaves open.** If the conjecture holds, it is unclear whether the edges of the domain the entry leaves open form a tight bound on \(\theta_A\), or whether \(\theta_A\) may cross them while it is being resolved. For *some* the lower edge is the lexical cut \(-\theta_L\). On this design a crossing of it is denied at high lexical strength: the region below it is not readmitted at the alternatives level. At soft lexical strength a crossing may still happen. The upper edge is the top of the scale, and the lexical cut of *all*, \(+\theta_L\), lies inside the domain: it is where the cut sits when *all* is excluded.

**What option 2 would change elsewhere, if chosen.**
- *Motivations*, the second placement of \(\theta_A\): "both lexical cuts are kept, at \(-\theta_L\) and
  \(+\theta_L\), and \(\theta_A\) is a further cut between them" would need the same care. As written, a
  \(\theta_A\) confined below \(+\theta_L\) always excludes *all*, and the *not all* solution is not
  available in that placement. Either the sentence stays and says so, or "between them" becomes "within
  the domain the entry leaves open". The user's ruling R2-103 used the first wording.
- Item 7's sub-bullet: "whether \(\pm\theta_L\) bound it" becomes "whether the edges of the entry's domain
  bound it".

### 17.30 The upper bound is answered as the lower (the user, 2026-10-01; §17.26 amended)

> This question can be answered similarly as the previous one about the lower bound. The proposal is that at high lexical strength, crossing is resisted. At low lexical strength, it is possible.

**Ruling (R2-116).** Q99 is closed. The bound in the conjecture's last bullet stays the two lexical cuts,
\(-\theta_L\) and \(+\theta_L\). For both, the proposal is that a crossing is resisted at high lexical
strength and possible at low lexical strength. §17.29's option 2 and the agent's recommendation of it are
not taken. The second placement of \(\theta_A\) in *Motivations* keeps R2-103's wording.

**Changes to §17.26, made in place.**
- *What it leaves open* now reads: "… The proposal is that at high lexical strength a crossing of either
  cut is resisted, and that at low lexical strength it is possible. At the lower cut this is the design's
  refusal to readmit: the region below \(-\theta_L\), which the lexical level excludes, is not readmitted
  at the alternatives level. Neither half of the proposal is derived (item 7 below)."
- Item 7's sub-bullet on the bound states the proposal for both cuts.
- "Soft lexical strength" becomes "low lexical strength" throughout §5.1, to pair with "high".

**One consequence, stated and not written into the text.** In the architecture's coordinates \(+\theta_L\)
is the lower edge of the cell of *all* (§17.29). A \(\theta_A\) held at or below \(+\theta_L\) excludes that
cell. On R2-116, then, at high lexical strength *some* resolves with *all* excluded, and the reading that
keeps *all* (reading A's second interpretation) is the one that needs low lexical strength. This agrees
with the second placement of *Motivations*, where a cut between the lexical cuts "would give consistent
strengthening". The consolidated text does not say this in so many words. If the user's \(+\theta_L\) is
instead the top of the scale, the consequence does not follow, and the text as it stands is neutral
between the two.

**Status.** Every question on §5.0 and §5.1 is closed. §17.26 is the text to apply, on the user's word.

### 17.31 \(\theta_A\) is inclusive (the user, 2026-10-01; §17.26 amended)

> I don't think that is accurate. theta_A is inclusive, so it admits the all reading when it sits at theta_L.

**Ruling (R2-117).** \(\theta_A\) is inclusive: the resolved region contains the degree at which the cut
sits. At \(+\theta_L\) it admits the *all* reading.

**What is withdrawn.**
- §17.30's "one consequence": that a \(\theta_A\) at or below \(+\theta_L\) excludes *all*, so that at high
  lexical strength *some* resolves with *all* excluded. It is inaccurate. With an inclusive cut, both of
  the user's interpretations lie within the bound: \(\theta_A\) below \(+\theta_L\) excludes *all*, and
  \(\theta_A\) at \(+\theta_L\) admits it. Neither needs low lexical strength.
- §17.29's table and its two options, which placed the *not all* solution at "the top of the scale", above
  \(+\theta_L\). The solution sits at \(+\theta_L\).
- §17.25's replacement of the user's \([-\theta_L,\theta_L]\) by "the whole domain *some* leaves open". The
  user's notation is restored.

**The three solutions for *some*, as positions of \(\theta_A\).**

| solution | position of \(\theta_A\) | resolved region |
|---|---|---|
| the negation takes in both | \(-\theta_L\) | false everywhere on the scale |
| the alternative is *all* | below \(+\theta_L\) | \([-\theta_L,\theta_A]\), *all* excluded |
| the alternative is *not all* | \(+\theta_L\) | \([-\theta_L,\theta_L]\), *all* admitted |

All three lie within \([-\theta_L,+\theta_L]\). A crossing is a \(\theta_A\) outside that interval, and R2-116
stands as ruled: resisted at high lexical strength, possible at low.

**Changes to §17.26, made in place.**
- *Some*: "… each is a position of the alternative cut \(\theta_A\), the upper end of the resolved region.
  The cut is inclusive: the region contains the degree at which the cut sits. If the alternative is *all*,
  \(\theta_A\) lies below \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_A]\), with *all*
  excluded. If it is *not all*, \(\theta_A\) sits at \(+\theta_L\), and *some* is interpreted as
  \([-\theta_L,\theta_L]\), with *all* admitted."
- *Where the cut sits*: "the cut to sit at *all*" becomes "the negation to cut at *all*", so that "cut at"
  is said of what the negation removes and \(\theta_A\) of the inclusive end of what is kept.

**On the user's question about \(m=1\) (§17.25).** The answer is unchanged. The three positions listed
there are corrected to the table above.

**A note for the notebook, not for this round.** In the architecture's present coordinates the cell of
*all* is \(\zeta\ge+\theta_L\), so "inclusive at \(+\theta_L\)" means that a cut at \(+\theta_L\) keeps that
cell. Nothing is implemented at the alternatives level, so no code or printed number is affected.

### 17.32 The point of the flip: a minimum adjective is true on \([\theta_A,\theta_L]\) (the user, 2026-10-01; §17.26 amended)

> I thought the point about the flip is that a minimum adjective is evaluated to true between [theta_A,theta_L]. Tell me is it was not framed as such.

**It was not framed as such.** The interval \([\theta_A,\theta_L]\) appears nowhere in §§17.5–17.31. What the
record had instead:
- The flip is defined on entries, \(\chi\mapsto\neg\circ\chi\circ R\) (§17.5), and "the minimum class involves
  a flip and the maximum class does not" (§17.19), with no statement of where a minimum adjective is true
  once \(\theta_A\) is in play.
- The only interval written with \(\theta_A\) was the user's for *some*, \([-\theta_L,\theta_A]\) (§17.12), and
  §17.31 then called \(\theta_A\) "the upper end of the resolved region" without restricting that to
  *some*. For a minimum adjective that is the wrong end.
- The first placement of *Motivations* said "\(\theta_L\) fixes one endpoint and \(\theta_A\) the other"
  without saying which.
- The nearest statement was the agent's in §17.16: "\(\theta_L\) fixes the cut where the adjective is true
  at the endpoint, and \(\theta_A\) is the cut where it is false at the endpoint, hovering". It was an
  articulation under discussion and was not carried into the text.
- The agent's reply before this one described the minimum class with *some*'s orientation: it said a
  \(\theta_A\) at \(-\theta_L\) leaves a region that is false everywhere. On \([\theta_A,\theta_L]\) a
  \(\theta_A\) at \(-\theta_L\) leaves the whole lexical domain. That description is withdrawn.

**Ruling (R2-118).** The point of the flip is that a minimum adjective is evaluated as true on
\([\theta_A,\theta_L]\): the alternative cut at its zero end, the lexical cut at the other.

**What this settles.**
- It is the first placement of *Motivations*, now stated: \(\theta_L\) fixes one endpoint and \(\theta_A\)
  the other.
- It closes the link the agent could not state. The gap between antonyms lies at the zero end of the
  minimum adjective, and that end is \(\theta_A\). The maximum antonym is true at the shared endpoint by
  its lexical cut. The minimum adjective is true from \(\theta_A\) up. If \(\theta_A\) does not rest on the
  lexical zero cut, the degrees between belong to neither adjective. This is §5.0's second candidate, and
  it is stated as the design's consequence, not as the cause of the data's gap (R2-106, R2-107).
- "Hovers near zero without resting on it" then reads: resting on \(-\theta_L\) would make the minimum
  adjective true of everything above the lexical zero, which is the partition with its antonym. The
  agent's reading; to be corrected if wrong.
- The lower bound: a \(\theta_A\) below \(-\theta_L\) would readmit what the lexical level excludes. R2-115
  and R2-116 stand.

**Changes to §17.26, made in place.**
- *The conjecture*: "… The minimum class involves a flip and the maximum class does not (§5.0), and the
  point of the flip is that a minimum adjective is evaluated as true on \([\theta_A,\theta_L]\): the
  alternative cut lies at its zero end, and the lexical cut at the other. The non-affirmable character of
  zero may be realized in that cut: …"
- *Motivations*, the first placement: "… a minimum adjective is true on \([\theta_A,\theta_L]\), with
  \(\theta_A\) at its zero end."
- *Some*: "the upper end of the resolved region" becomes "which for *some* is the upper end of the resolved
  region".

**A question the ruling raises (Q101).** *Some* is resolved as \([-\theta_L,\theta_A]\), with the lexical
cut below and the alternative cut above. A minimum adjective is true on \([\theta_A,\theta_L]\), with the
alternative cut below and the lexical cut above. Under Conjecture II both have the entry
\(\chi_{\textit{some}}\) at the lexical level. Is the flip exactly this difference at the alternatives
level, so that the text should say the two are mirror cases? And for a maximum adjective, which involves
no flip, is there an alternative cut at all, or only the lexical one?

### 17.33 Q101 confirmed; Conjecture II to be revised (the user, 2026-10-01; not applied)

> Q101: yes, that is what is entailed by our conjecture as stated. With that, I think we would need to revise our conjecture in 4.0 on minimum-class being comparable to zero. The comparison should be instead that minimum-class is comparable to a flipped some. Maximum-class is comparable to some. Relative is probably comparable to most.

**Rulings (R2-119).**
- **Q101.** The flip is exactly the difference at the alternatives level between *some*,
  \([-\theta_L,\theta_A]\), and a minimum adjective, \([\theta_A,\theta_L]\). The two are mirror cases.
- **Conjecture II is to be revised.** A minimum-class adjective is comparable to a flipped *some*. A
  maximum-class adjective is comparable to *some*. A relative adjective is probably comparable to *most*.
- It follows that a maximum adjective has an alternative cut, as *some* does (Q101's second part).

**The conjecture as it now stands in the outline** (§4.2.0; there is no §4.0): "Conjecture II holds that
open-scale adjectives behave like *some* and complete-scale adjectives like an endpoint plus *some*. In
the architecture it is the class-to-entry map: maximum-standard ↦ \(\chi_{\textit{all}}\), minimum-standard
↦ \(\chi_{\textit{some}}\), each in the adjective's own orientation (nb appdx. F §1, Eq. F1)." It does not
say that the minimum class is comparable to zero. It gives the minimum class the entry of *some* and the
maximum class the entry of *all*.

**The agent's reading of the three comparisons, to be confirmed.** On the scale an antonym pair shares,
ordered as the minimum adjective orders it, so that zero is the endpoint the pair shares:
- *Some* is resolved as \([-\theta_L,\theta_A]\): a lexical cut at one end, and an inclusive alternative cut
  at the other.
- A maximum adjective has that form: \([-\theta_L,\theta_A]\), from the shared endpoint up to its
  alternative cut.
- A minimum adjective has the flipped form: \([\theta_A,\theta_L]\), from its alternative cut up to the
  lexical cut at the far end. On the shared scale the flip is negation alone (§17.20), and the negation of
  \([-\theta_L,\theta_A]\) is the region above the cut.
- Each adjective has its own \(\theta_A\). If the maximum adjective's lies below the minimum adjective's,
  the degrees between belong to neither: Conjecture III. If the two coincide, the pair partitions the
  scale, which is the architecture's present case.
- In each adjective's own ordering, the minimum adjective's \(\theta_A\) lies near its zero and the maximum
  adjective's near its one. That is the conjecture's "how \(\theta_A\) approaches zero may differ from how
  it approaches one" (§17.26), with zero and one as R2-112 fixed them.
- *Most* has its cut in the interior of the scale (§5.1's complexity bullet). A relative adjective's
  threshold is likewise at neither endpoint. "Probably" is kept, and the relative class stays unmodelled
  (§4.2.0).

**Two points on which the reading is not safe.**
- **The endpoint (Q102).** The lexical cut of *some* at \(-\theta_L\) excludes the cell below it, the cell
  of *none*. A maximum adjective is true at the shared endpoint itself. So "comparable to *some*" holds of
  the form (one lexical cut, one inclusive alternative cut on the other side) and not of the entry: the
  maximum adjective keeps the endpoint cell that *some* excludes. In the user's interval notation
  \([-\theta_L,\theta_A]\) is closed at \(-\theta_L\), which fits the maximum adjective.
- **What §4.2 ran (Q103).** The evaluation has no alternatives level. It gave the maximum class
  \(\chi_{\textit{all}}\) and the minimum class \(\chi_{\textit{some}}\), each in its own orientation. On the
  revised conjecture these are the two forms with the alternative cut resting on a lexical cut: the
  minimum adjective true on the whole of \([-\theta_L,\theta_L]\), and the maximum adjective true of the
  endpoint cell alone. The evaluation would then stand as the test of that case, and no number changes.
  This is the agent's articulation.

**Where Conjecture II is used, all of it applied text (round S4 is closed; changes need the user's word).**
- §4.2.0: the statement, quoted above.
- §4.2.2: "**The class-to-entry map (Conjecture II).** Each absolute class's measured profile is the profile
  of the entry Conjecture II assigns it."
- §4.2.6: "Under Conjecture II, a minimum adjective's truth region is everything but its own zero point".
- `main.ipynb`, appendix F §1 ("**Conjecture II. Open-scale adjectives behave like *some*; complete-scale
  adjectives behave like endpoint(s) + *some*.**", with Eq. F1) and §4 ("The class-to-entry map of Eq. (F1)
  is the one the data show"). Prose only; no output changes.
- §§5.0–5.2 as specified in this round, where they name Conjecture II or the entries.

**A proposed wording for §4.2.0, depending on Q102 and Q103.**

> Conjecture II holds that the three classes are comparable to quantifiers: a maximum-class adjective to *some*, a minimum-class adjective to a flipped *some*, and a relative adjective probably to *most* (§5.1). The present architecture has no alternatives level, so the conjecture enters it as the class-to-entry map: maximum-standard ↦ \(\chi_{\textit{all}}\), minimum-standard ↦ \(\chi_{\textit{some}}\), each in the adjective's own orientation (nb appdx. F §1, Eq. F1). That map is the case in which each adjective's alternative cut rests on a lexical cut.

**Questions.**
- **Q102.** Is "comparable to *some*" said of the form, with the maximum adjective keeping the shared
  endpoint that *some*'s lexical cut excludes?
- **Q103.** Does the evaluation of §4.2 stand as the case in which the alternative cut rests on a lexical
  cut, so that only the wording of Conjecture II changes and the class-to-entry map stays as what was run?
- **Q104.** Should the revision be applied in §4.2 and the notebook's prose together with §§5.0–5.1, as one
  step?

### 17.34 Which class-to-form maps are available, and which fits (the user, 2026-10-01; an evaluation, no ruling)

> hold on. We want to think more about this. Can you evaluate what maps are available and which would be the most fit?

§17.33's revision of Conjecture II is on hold. Q102 to Q104 are suspended with it.

**How the maps were evaluated.** Audit `agent/audits/2026-10-01-class-maps/` (`class_maps.py`,
`output.txt`). Class (e): data against data, no model, and nothing from it is quoted in the paper unless
a notebook block prints it.
- A *form* is an interval of the five scale positions, in the adjective's own orientation. There are 15,
  and every candidate map assigns each class one of them or a family of them.
- Each form is scored twice: against Experiment 2, by the mean squared distance between its indicator and
  the mean truth judgement; and against Experiment 3, by \(R^2\) of a literal listener built from it (the
  elicited prior times the indicator, normalized).
- One image set has no truth judgements and is left out of the first score.

**The maps available.**
- **A, the present map.** Minimum ↦ *some*, maximum ↦ *all*, each a single lexical cut in the adjective's
  own orientation. The relative class is not modelled.
- **B, the user's revision (§17.33).** On the scale an antonym pair shares: maximum ~ *some*,
  \([-\theta_L,\theta_A]\); minimum ~ a flipped *some*, \([\theta_A,\theta_L]\); relative probably ~ *most*.
- **C, one form in the adjective's own ordering.** Every class is true from a cut up to the top of its
  scale, \([\theta_A,\theta_L]\), and the classes differ in where the cut lies: near zero (minimum), in the
  interior (relative), at one (maximum).
- **D, an upper-bounded minimum class.** Minimum ~ *some* resolved as at the quantifier,
  \([-\theta_L,\theta_A]\) in its own ordering: true above zero and cut off below the top.
- **E, a mixed map.** Maximum ↦ *all* by a lexical cut alone; minimum ~ a flipped *some* with its zero-end
  cut at the alternatives level. This is Rotstein and Winter's division: the total adjective's standard
  fixed, the partial adjective's free.

**What the data show** (positions 1 to 5, own orientation; shapes, then artefacts).

| class | mean truth judgement | share of judgements whose cut lies just below each position |
|---|---|---|
| maximum | 0.00, 0.00, 0.00, 0.03, 1.00 · 0.00, 0.00, 0.01, 0.12, 1.00 | at position 5: 0.97 · 0.88 |
| minimum | 0.01, 0.80, 0.84, 0.86, 0.92 · 0.01, 0.46, 0.62, 0.76, 0.96 | at position 2: 0.79 · 0.45; the rest spread to the top |
| relative | 0.01, 0.01, 0.05, 0.46, 0.98 · 0.05, 0.04, 0.16, 0.44, 0.94 | at position 4: 0.42 · 0.27; at position 5: 0.52 · 0.50 |

1. **Every class is true from a cut up to the top.** In its own orientation each class's mean truth
   judgement rises with position. The best interval is of the form \([k,5]\) for every class and for every
   one of the 21 adjectives.
2. **No class is cut off below its top.** For the minimum class \([2,4]\) scores 0.192 and 0.305 against
   0.022 and 0.120 for \([2,5]\). Map D is not available.
3. **The maximum class's cut is at the top and tight.** \([5,5]\) scores 0.001 and 0.007, and its literal
   listener reaches \(R^2=0.995\) and 0.990. By adjective, the judgement at the neighbouring position is
   0.26 for *full*, 0.08 for *closed* and *straight*, 0.06 for *plain*, and 0.00 for *empty* and *smooth*.
4. **The minimum class's cut is just above zero and loose.** The best hard form is \([2,5]\) under shapes
   (0.022). Under artefacts \([3,5]\) (0.104) and \([2,5]\) (0.120) are close, because the cut is spread.
5. **The relative class's cut is in the interior and high.** \([5,5]\) scores 0.049 and 0.073, \([4,5]\)
   0.063 and 0.097, and a cut at the scale's middle, \([3,5]\), 0.244 and 0.231. The spacing of the images
   is not stated, so "the middle" is the stipulated partition's.
6. **The posteriors lie above every cut the truth judgements support.** For the minimum class no hard form
   gives a literal listener above \(R^2=0.32\) under shapes, and under artefacts the best is \([5,5]\), at
   0.775. This is §4.2.6's departure. For the relative class \([5,5]\) gives 0.797 and 0.715, and the
   empirical literal listener of block F.13, computed here for that class, 0.524 and 0.546.

**What that says of each map.**
- **On the regions, A, B, C and E agree and D is excluded.** All four give the maximum class its endpoint
  and the minimum class everything from a cut near zero up to the top. C says it most generally: one form,
  three places for the cut. A is C with each cut fixed at a lexical cut. B is C read on the scale an
  antonym pair shares.
- **They differ in which cut is fixed and which is a state.** The maximum class's cut is tight, as a
  lexical cut is. The minimum class's cut varies across judgements and with the image type, and the
  architecture's fit pushes \(n\) to the end of its ladder to move it (§4.2.2). That is what a cut settled
  within the trial would look like, and it is what R2-118 states. On this B and E fit and A does not.
- **Whether the maximum class has an alternative cut too** separates B from E. The slack at the
  neighbouring position is small and differs by adjective. E is enough to a first approximation; B allows
  the slack.
- **"Maximum ~ *some*" holds on the shared scale only, and of the form only.** In its own ordering a
  maximum adjective has the same form as a minimum adjective, \([\theta_A,\theta_L]\), with the cut at one.
  Read on the scale it shares with a minimum antonym, from the absence end, that region has the form of
  *some* with the endpoint kept (Q102). *Full* and *empty* are both maximum-class on one scale: one has
  the form of *some* there and the other the flipped form. So the statement that holds of all six maximum
  adjectives is the one in the adjective's own ordering.
- **"Relative ~ *most*" holds of the form.** The cut is interior. In these data it lies between the fourth
  and fifth positions and not at the middle.

**The agent's assessment.** Map C is the most fit as a statement of the regions: it covers all three
classes, it is true of every adjective in its own ordering, and it contains the user's revision as its
description on a shared scale. On which cut is a state, the data favour treating the minimum class's
zero-end cut as the alternative cut (R2-118). A wording that combines the two, for the user's
consideration and not proposed for application:

> Conjecture II. In its own ordering, an adjective of any class is true from a cut up to the top of its scale, the form \([\theta_A,\theta_L]\) of a flipped *some*. The classes differ in where the cut lies: just above zero for the minimum class, in the interior for the relative class, probably as for *most*, and at one for the maximum class, where the form coincides with *all*. On the scale an antonym pair shares, the minimum adjective then has the form of a flipped *some* and its maximum antonym the form of *some*.

**Limits of the evaluation.** Five positions; hard intervals; a mean judgement read as a truth value, with
different participants in Experiments 2 and 3 (§4.2.6's caveats); no alternatives level is implemented, so
no map that uses \(\theta_A\) is tested as a model.

### 17.35 The map approved; where Conjectures I and II should be stated (the user, 2026-10-01; an evaluation, not applied)

> Good, your map is approved. Now we should consider relocating this conjecture to section 5. Can you evaluate what part of the conjecture I and II need to be stated in 4.0 and what part is better moved to section 5?

**Ruling (R2-120).** Conjecture II takes the wording of §17.34: in its own ordering, an adjective of any
class is true from a cut up to the top of its scale, the form \([\theta_A,\theta_L]\) of a flipped *some*;
the cut lies just above zero for the minimum class, in the interior for the relative class, probably as
for *most*, and at one for the maximum class, where the form coincides with *all*; on the scale an
antonym pair shares, the minimum adjective has the form of a flipped *some* and its maximum antonym the
form of *some*. Q102 lapses: stated in the adjective's own ordering, the form keeps the endpoint.
Relocating the conjecture to Section 5 is under consideration, and what follows is the evaluation asked
for. "4.0" is read as §4.2.0, *Hypotheses*.

**What each conjecture does in §4.2 at present.**
- *Conjecture I* ("predicates with unstable atomicity have weaker lexical strength") is used three times,
  each time as the reason for a design choice: why \(n\) and \(\Lambda\) are swept (§4.2.0, §4.2.1), and why
  \((n,\Lambda)\) is fitted per class (§4.2.1). §4.2.2 defers what the fit means for it to §5.2. No run
  tests it: the architecture clamps \(\varphi_L\), so no run varies a predicate's atomicity.
- *Conjecture II* is used three times, each time for the class-to-entry map it is said to become "in the
  architecture": the statement (§4.2.0), "the entry Conjecture II assigns it" (§4.2.2), and "under
  Conjecture II, a minimum adjective's truth region is everything but its own zero point" (§4.2.6). The
  conjecture's own sentence, on open-scale and complete-scale adjectives, is used nowhere after §4.2.0.

**Three considerations.**
1. *§4.2.0 is headed* Hypotheses*, and neither conjecture is one.* The subsection itself says they "are
   not tested". What H1 needs there is what it is conditional on: the map that was run, and the fitted
   lexical strength.
2. *The set-up states stipulations.* What §4.2 ran is a stipulated map, maximum-standard ↦
   \(\chi_{\textit{all}}\) and minimum-standard ↦ \(\chi_{\textit{some}}\). By the standard the other
   set-ups follow, it belongs in §4.2.1 with its ground and with the contrast to Xiang et al.'s method. It
   is not in §4.2.1 now; it enters only through Conjecture II.
3. *The approved Conjecture II cannot motivate §4.2.* It is stated with \(\theta_A\), which the evaluated
   architecture does not have, and it was formed after the comparison, from the antonym asymmetry and the
   discussion of this round. Stated in §4.2.0 as what "motivates the set-up", it would misreport the
   order of events. In Section 5 it can be said plainly to follow the results and not to be tested by
   them.

**The agent's evaluation.**

| part | where | why |
|---|---|---|
| the class-to-entry map that was run | **§4.2.1**, as a stipulation | it is what the evaluation ran; H1 and every figure of §4.2 are conditional on it |
| the ground of that map | **§4.2.1** | the two classes' standards, as the literature states them, meet the architecture's two endpoint entries; no conjecture is needed for it |
| Conjecture I as the reason for the sweep and the per-class fit | **§4.2.1**, one clause, with a pointer | a design choice has to carry its reason where it is made |
| what H1 is conditional on, and that two conjectures stand behind the set-up | **§4.2.0**, one bullet | the reader of the hypotheses needs the conditions and the pointers, not the conjectures' content |
| Conjecture I's statement, its status and the suspension | **§5.2** | §17.8's bullet already holds the status; the statement joins it |
| Conjecture II in its approved form | **§5.1**, heading the conjecture on the alternative cut | it needs \(\theta_A\); it follows the results |
| how the map that was run relates to Conjecture II | **§5.1** | the bridge between what was run and what is conjectured (Q103) |
| Conjecture III | **§5.0**, as specified | unchanged |
| "the entry Conjecture II assigns it" (§4.2.2); "under Conjecture II" (§4.2.6) | **Section 4**, reworded to "the class-to-entry map" | they are statements about the map |
| the old sentence on open-scale adjectives behaving like *some* | dropped | superseded by R2-120; nothing in §4.2 uses it |

**Drafts, to make the evaluation concrete. None is applied.**

*§4.2.0, replacing the bullet on Conjectures I and II.*

> - **What H1 is conditional on.** The class-to-entry map, which is a stipulation of the set-up (§4.2.1), and a lexical strength fitted per class. Two conjectures stand behind the set-up and neither is tested here. Conjecture I is the reason \(n\) and \(\Lambda\) are swept and fitted per class (§4.2.1; discussed in §5.2). Conjecture II concerns what form the classes' truth regions take; it is stated in §5.1, in the form the discussion arrives at. Neither is accepted or rejected.

*§4.2.1, a new bullet after* Scope*.*

> - **The class-to-entry map.** Stipulated: maximum-standard ↦ \(\chi_{\textit{all}}\), minimum-standard ↦ \(\chi_{\textit{some}}\), each in the adjective's own orientation (nb appdx. F §1, Eq. F1). The ground is the two classes' standards. A maximum-standard adjective is true of what has the maximal degree of its property, and a minimum-standard adjective of what has a non-zero degree of it (Kennedy & McNally, 2005, p. 356 **[verify]**; Xiang et al., 2022, §1.1). In the architecture these are the two entries anchored at the ends of the closed scale (*The threshold*, below). Xiang et al. assign no entry to a class: they reverse-engineer a threshold distribution from Experiment 2 (their §4). How this map relates to the form each class's truth region takes is taken up in §5.1.

*§4.2.1,* Why \(n\) and \(\Lambda\) are swept*, the second sub-bullet.*

> - \(\Lambda\) is lexical strength. Conjecture I, that predicates with unstable atomicity have weaker lexical strength (§5.2), is a claim about \(n\) and \(\Lambda\) together, so a comparison that did not vary both could not bear on it. That \(\Lambda\) may be varied at all rests on the override stipulation (§3.2).

*§4.2.2 and §4.2.6.* "**The class-to-entry map (Conjecture II).** … the entry Conjecture II assigns it"
becomes "**The class-to-entry map.** … the entry the map assigns it". "Under Conjecture II, a minimum
adjective's truth region" becomes "Under the class-to-entry map, a minimum adjective's truth region".

*§5.2, the Conjecture I bullet (§17.8) opens with the statement.*

> - **Conjecture I.** Conjecture I holds that predicates with unstable atomicity have weaker lexical strength. No position is taken on it. …

*§5.1,* A conjecture on the alternative cut*, a new lead bullet.*

> - **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, the form \([\theta_A,\theta_L]\) of a flipped *some*. The classes differ in where the cut lies: just above zero for the minimum class, in the interior for the relative class, probably as for *most*, and at one for the maximum class, where the form coincides with *all*. On the scale an antonym pair shares, the minimum adjective then has the form of a flipped *some* and its maximum antonym the form of *some*. The conjecture follows the comparison of §4.2 and is not tested by it. What §4.2 ran is the class-to-entry map (§4.2.1), which has no alternatives level. [The bridge sentence, on Q103.]

The bullet that follows it in §17.26, *The conjecture*, already says that a minimum adjective is true on
\([\theta_A,\theta_L]\). The two are merged at application so that the interval is stated once.

**What the evaluation does not settle.**
- **Q103, still open.** Is the map that was run the case of Conjecture II in which each class's cut rests
  on a lexical cut? If so, that is the bridge sentence.
- **Evidence for Conjecture II in the paper (Q105).** The audit of §17.34 is class (e). If §5.1 is to say
  that each class's judged truth rises to the top in its own orientation, a notebook block has to print
  it, the relative class included. Without that the conjecture is stated with no figures.
- **The order of the numbers.** Read in order, Section 5 would meet Conjecture III (§5.0), then II (§5.1),
  then I (§5.2). §4.2.0's pointer names I and II in order. The numbers can stay.
- **The notebook.** Appendix F §1 states Conjecture II with Eq. F1, and §4 says the map "is the one the data
  show". Its prose would follow the outline: the map as a stipulation. No output changes.

### 17.36 Q103 and Q105 ruled; the split between Sections 4 and 5, as text (the user, 2026-10-01; not applied)

> Q103: yes.
> Q105: conjecture stated without figures.
> For nb appdxF., don't claim "show", say it is what the data also suggests.

**Rulings (R2-121).**
- **Q103.** The map that §4.2 ran is the case of Conjecture II in which each class's cut rests on a lexical
  cut. That is the bridge sentence in §5.1.
- **Q105.** Conjecture II is stated without figures. No notebook block is added for it, and the audit of
  §17.34 stays an audit.
- **The notebook.** Appendix F does not say the map is the one the data "show". It says the map is what the
  data also suggest.
- The split evaluated in §17.35 is taken as the specification: the user answered its open questions and
  raised no objection to it. It is applied only on the user's word.

**Task S5-30: Section 4** (applied text of a closed round; the user's word reopens it).
- *§4.2.0*: the bullet on Conjectures I and II is replaced by *What H1 is conditional on*, as §17.35 drafts
  it.
- *§4.2.1*: the bullet *The class-to-entry map* is added after *Scope*, as §17.35 drafts it, and the second
  sub-bullet of *Why \(n\) and \(\Lambda\) are swept* names Conjecture I with its one clause and a pointer
  to §5.2.
- *§4.2.2*: "**The class-to-entry map (Conjecture II).** Each absolute class's measured profile is the
  profile of the entry Conjecture II assigns it." becomes "**The class-to-entry map.** The map is what the
  data also suggest: each absolute class's measured profile is the profile of the entry the map assigns
  it." The softening follows the user's instruction for the notebook, so that the two say the same.
- *§4.2.6*: "Under Conjecture II, a minimum adjective's truth region" becomes "Under the class-to-entry
  map, a minimum adjective's truth region".
- *§4.2.6*, last sentence of *What it means for the architecture*: "§5.2" becomes "§5.0" (§17.6).

**Task S5-31: §5.2.** §17.8's Conjecture I bullet opens with the statement: "**Conjecture I.** Conjecture I
holds that predicates with unstable atomicity have weaker lexical strength. No position is taken on it. …"

**§5.1, changed in §17.26 in place.** The conjecture subsection now opens with **Conjecture II**, in the
approved wording, followed by: "The conjecture follows the comparison of §4.2 and is not tested by it.
What §4.2 ran is the class-to-entry map (§4.2.1), which has no alternatives level: it is the case of the
conjecture in which each class's cut rests on a lexical cut." The former bullet *The conjecture* becomes
*The cut as a state*, and states the interval once: "For a minimum adjective it lies at the zero end, with
the lexical cut at the other: that is the point of the flip (§5.0), which the minimum class involves and
the maximum class does not."

**Task S5-32: `main.ipynb`, appendix F, prose only.**
- *§1*, now "The two conjectures". Conjecture I's paragraph stays. The Conjecture II paragraph is replaced:

> **The class-to-entry map.** Each scale class is given an entry of Eq. (A1), read in that adjective's own orientation, by stipulation:
>
> (Eq. F1, unchanged)
>
> A maximum-standard adjective is true of what has the maximal degree of its property, and a minimum-standard adjective of what has a non-zero degree of it; these are the two entries anchored at the ends of the closed scale. The relative class's entry is written for completeness and is not modelled (§2).

  The heading of §1 becomes "Conjecture I and the class-to-entry map". The old sentence "Open-scale
  adjectives behave like *some*; complete-scale adjectives behave like endpoint(s) + *some*" is removed.
  The notebook does not state the approved Conjecture II, which uses a cut the notebook's architecture
  does not have.
- *§4*: "**The class-to-entry map of Eq. (F1) is the one the data show.** Each absolute class's measured
  profile is the profile of the entry Conjecture II assigns it:" becomes "**The class-to-entry map of
  Eq. (F1) is what the data also suggest.** Each absolute class's measured profile is the profile of the
  entry the map assigns it:".
- The table of contents in cell 0 follows the new heading of §1. No code changes and no output changes.
  The notebook is edited on a copy and run once before it replaces the original, as the procedure
  requires.

**Still to be ruled, from earlier.** S5-25: §2's row cites "Kennedy and McNally (2005) [verify]", and the
new §4.2.1 bullet cites the same paper at p. 356. The pages were read on 2026-10-01 (§17.21). The mark is
removed in both places when the user says so; until then both carry it.

**Status.** §§5.0, 5.1 and 5.2 and the Section 4 changes are fully specified: §17.26 (as amended), §17.8
with S5-31, and S5-30. The notebook's prose is S5-32. Nothing is applied. §§5.3–5.7 and Section 6 are not
yet specified.

### 17.37 Kennedy and McNally (2005) read in the user's copy (2026-10-01; S5-25 ready, not applied)

> The Kennedy and MacNally 2005 paper is added.

The user added `agent/literature/Kennedy-ScaleStructureDegree-2005.pdf` (the JSTOR copy, 38 pages with a
cover sheet; untracked, as every file in that directory is). It supersedes the copy fetched for §17.21.

**Record, from the cover sheet and the first page.** Christopher Kennedy and Louise McNally, "Scale
Structure, Degree Modification, and the Semantics of Gradable Predicates", *Language*, Vol. 81, No. 2
(June 2005), pp. 345–381. Linguistic Society of America. Stable URL `https://www.jstor.org/stable/4489896`.
No DOI is printed on the copy, and none is entered until it is checked.

**Every passage cited in this round, found on the page given.**
- **p. 351.** Scales "have three crucial parameters, each of which must be specified in the lexical entry
  of any particular gradable adjective: a set of degrees …; a dimension …; and an ordering relation".
  Antonym pairs "make use of the same dimension and degrees … but express inverse ordering relations".
  Example (15), the Sears Tower and the Empire State Building.
- **p. 354.** (23), "A typology of scale structures": totally open, lower closed, upper closed, totally
  closed. "if a cup is maximally full, then it is minimally empty". "we find pairs of antonyms that share
  the same scale".
- **p. 355.** (26a) "The pipe is fully ??bent/straight" (lower closed). (28a) "The room was 100%
  full/empty" and (28b) "The flower was fully open/closed" (closed).
- **p. 356.** (29) minimum standards: *awake*, *visible*, *open*, *bent*; "a nonzero level of awakeness".
  (30) maximum standards: *full*, *flat*, *closed*, *straight*. Footnote 10: "what we are really classifying
  are adjectives on a given interpretation or interpretations".
- **p. 359.** (37a) "Your glass is empty". (39) "negation of one form entails the assertion of the other";
  "a minimal positive degree corresponds to a maximal negative degree on the same scale".
- **p. 361.** "gradable adjectives associated with totally open scales have relative standards; gradable
  adjectives that use totally or partially closed scales have absolute standards".

The page numbers agree with those given in §§17.21–17.36. Nothing cited from the paper needs correcting.

**§2's row, checked claim by claim.** "A scale is a triple of a set of degrees, an ordering relation, and
a dimension, and scales can differ in any of the three: *tall* and *short* share degrees and dimension and
differ in ordering" (p. 351). "By whether the degrees have a minimum and a maximum, scales are totally
open, lower closed, upper closed, or totally closed, represented as (0, 1), [0, 1), (0, 1] and [0, 1]"
((23), p. 354). "Membership is lexical: the entry of a gradable adjective specifies its scale" (p. 351).
All three are in the source as the row reports them.

**Task S5-25, ready to apply.**
- §2's row: "Kennedy and McNally (2005) [verify]; Kennedy (2007)" becomes "Kennedy and McNally (2005,
  pp. 351, 354); Kennedy (2007)".
- §3.2's bullet on the complete scale: "a totally closed scale in Kennedy and McNally's (2005) [verify]
  typology" becomes "a totally closed scale in Kennedy and McNally's (2005, p. 354) typology". The type is
  (23d) on that page. This second mark was found when the outline was searched for the citation.
- The new §4.2.1 bullet (S5-30) cites "(Kennedy & McNally, 2005, p. 356; Xiang et al., 2022, §1.1)", with
  no mark. §5.0's lead bullet and footnote cite pp. 351 and 359, with no mark.
- Reference list, a new entry, after Keller and Mrsic-Flogel and before Kennedy (2007): "Kennedy, C., &
  McNally, L. (2005). Scale structure, degree modification, and the semantics of gradable predicates.
  *Language, 81*(2), 345–381."
- `main.ipynb` does not cite the paper, so its References cell is unchanged.

**Still marked.** Rotstein and Winter (2004) was read in the authors' manuscript only, and keeps
**[verify]** until the journal's pages are checked. Xiang et al. (2022) was read in the journal's PDF
(§17.22) and is already in the list.

### 17.38 Rotstein and Winter (2004) read in the published version (2026-10-01; §17.26's footnote amended)

> Rotstein&Winter is also added.

The user added `agent/literature/Rotstein&Winter_2004.pdf` (untracked): the published article, 30 pages.
It supersedes the authors' manuscript read for §17.21, whose page numbers were the manuscript's.

**Record, from the first page's footer and the running heads.** Carmen Rotstein and Yoad Winter, "Total
Adjectives vs. Partial Adjectives: Scale Structure and Higher-Order Modifiers", *Natural Language
Semantics* 12: 259–288, 2004. © 2004 Kluwer Academic Publishers. Neither an issue number nor a DOI is
printed on the copy, and neither is entered until checked.

**Each passage cited in this round, with its journal page.**

| passage | manuscript (§17.21) | published |
|---|---|---|
| the total adjective "describes lack of danger, dirt, malady, etc." | abstract | p. 259 |
| "the standard value of a total adjective is always fixed as the lower bound of the corresponding partial adjective. By contrast, the standard value of partial adjectives can take any point on the partial scale." | abstract | p. 259 |
| "the 'zero degree of danger' in the given context" | p. 2 | p. 260 |
| "we do not claim that all total/partial adjective pairs are complementary … in some contexts a moist towel may be deemed neither wet nor dry" | p. 8 | p. 265 |
| total/partial pairs "are complementary by default, although this default can be overridden by context" (fn. 5) | p. 8 | p. 265 |
| the partial adjective's scale "is an interval that is open on both sides, bounded by \(P_{\min}\) from below" | p. 15 | p. 271 |
| "the \(d_T\) standard of total adjectives is fixed to the lower bound \(P_{\min}\) of the respective partial scale" (24) | p. 16 | p. 272 |
| "At this stage it is no longer located on the scale of dirtiness." | p. 16 | p. 273 |
| "any partial adjective \(P\) has a default standard value \(P_{\min}\), identical to the standard \(d_T\) of its total antonym. This default standard value can be overridden by the context" | p. 23 | p. 280 |

**Two wordings differ between the manuscript and the published version**, and §17.21 quoted the
manuscript:
- the abstract's last words are "on the partial scale", not "on the relative scale";
- the towel "may be deemed neither wet nor dry", not "may be considered".

The substance is unchanged. Quotations from here on follow the published version.

**One passage not noticed before, on a point of this round.** Footnote 4, p. 265: "The pair *full/empty*
seems to act like a pair of total antonyms, but its exact treatment goes beyond the scope of this paper."
It agrees with Xiang et al.'s and Kennedy and McNally's classing of both as maximum (§17.22), and it is not
cited in the text.

**Changes made.**
- §17.26's footnote `[^totalpartial]`, in place: "(2004) **[verify]**" becomes "(2004, pp. 259, 265, 280)",
  and "may be considered" becomes "may be deemed".
- Reference list, a new entry, between Ronai and Xiang (2024) and Rooth (1985), applied with §5.0:
  "Rotstein, C., & Winter, Y. (2004). Total adjectives vs. partial adjectives: Scale structure and
  higher-order modifiers. *Natural Language Semantics, 12*, 259–288."
- S5-16's list no longer includes it. The eight citations of `[^localcomplexity]` are still marked.

### 17.39 The O corner (the user, 2026-10-01; a discussion, nothing specified)

> Now let's return to the problem of O corner which we had promised to be a consequence of the asymmetry. My understanding is the the O corner is exactly the flip of some that we conjected to be comparable to adjectives. In particular, if it were lexicalized, then it would probably have a dynamics similar to the minimum-class adjective except with harder lexical strength. But if so, what would be a possible cause that stops it from being lexicalized in any known language? What do you think about my characterization of the O corner and the question I raised?

**What the outline now says.** §5.2, as applied: "the reflected O corner, \(\{1\}\), is as representable as
\(\{0\}\) … That symmetry … need not survive a next phase in which \(\theta_L\) and \(\theta_A\) fix the two
endpoints separately." §17.26 moves the first clause to §5.0. No consequence for the O corner has been
derived.

**The agent's assessment of the characterization.**
1. *Which flip.* The O corner, *not all*, is the reflection of *some* (\(R\) alone), and equally the kernel
   of *all* (negation alone). Under §5.0's flip, \(\neg\circ\chi\circ R\), the flip of *some* is *all*. The
   text should say "the reflection of *some*" or "the kernel of *all*".
2. *The form.* In its own ordering the O corner is true above its zero, and its zero is *all*. That is the
   minimum-class form of Conjecture II, so the comparison with the minimum class holds of the form. *Some*
   has the same form with its zero at *none*. On a shared scale the two are a *some* and a flipped *some*.
3. *What the minimum adjectives of the data are.* Their zero is the absence of the substance (no bend, no
   aperture, no pattern). On such a scale one endpoint is distinguished, and the I corner and the O corner
   coincide: "some bend" and "not straight" are one region. Rotstein and Winter state the partial
   adjective as the I corner of its substance: "dirty ≈ has some degree of dirtiness", "clean ≈ has no
   degree of dirtiness" ((8), p. 264). So these adjectives do not tell the O corner from the I corner.
4. *Where the O corner is distinct.* On a scale with two distinguished endpoints: the quantifiers, and
   *full*/*empty*. There the adjectival O corner, "not full", is not lexicalized either. *Full* and *empty*
   are both maximum-class (§17.22), and Rotstein and Winter note that the pair "seems to act like a pair
   of total antonyms" (fn. 4, p. 265). The gap is therefore not peculiar to quantifiers.
5. *"Harder lexical strength."* Within the proposal a cut is tight at high lexical strength (R2-116), so
   the statement is coherent. On the user's own conjecture strength is not the only difference. A
   minimum adjective's alternative cut approaches zero. The O corner's would approach one.

**A candidate cause from the proposal's own terms (the agent's speculation; nothing is derived).**
- The conjecture of §5.1: \(\theta_A\) hovers near zero without resting on it, and how it approaches one may
  differ. R2-117: at \(+\theta_L\) the cut is inclusive and can sit there.
- If at one the cut rests on the lexical cut of *all*, the O corner is exactly the kernel of *all*. The
  pair partitions the scale. The alternatives level supplies the kernel of an entry as \(\neg u'\), whether
  or not a word names it (§5.1). A word for it would add nothing.
- If at zero the cut cannot rest, *some* is not the kernel of *no*. The pair does not partition the scale
  (Conjecture III), and each member carries content the other does not determine. Both need an entry.
- On this account the lexicon lists both members of a pair anchored at zero and one member of a pair
  anchored at one. The first is the pattern of *no*/*some* and of the maximum–minimum adjective pairs; the
  second is the pattern of *all* and of *full*.
- *A fit, with a caveat.* Rotstein and Winter judge "complete and incomplete" to be "clearly a pair of
  complementary adjectives" while "wet and dry is not necessarily complementary" (p. 265). Whether
  *complete* is anchored at one or at the absence of what is missing depends on what is taken as the
  substance, so the fit is not independent evidence.

**What the candidate does not answer.**
- *Which endpoint is zero.* The account needs a criterion for the absence end that does not presuppose the
  lexical pattern it explains.
- *The E corner.* *No*, *empty* and *straight* affirm an absence and are lexicalized (the user's point about
  *empty*, §17.22). Affirmability by itself does not separate the E corner from the O corner.
- *Complex forms.* "Incomplete", "impure" and "not all" exist. The generalization in the literature
  concerns single morphemes.
- *The dynamics.* Whether the cut rests at one and hovers at zero is item 7 of *What remains to be
  derived*.

**Accounts in the literature, from the agent's knowledge; none checked against its source in this round.**
Horn (1972; 1989, *A natural history of negation*): the I corner implicates the O corner, so a word for the
O corner would convey what *some* already conveys, and negation is marked. Katzir and Singh (2013): the O
corner is not definable from the primitives of the lexicon without added complexity. Enguehard and Spector
(2021): a decision-theoretic account of the gap. The candidate above is closest to Horn's: both make the
O corner recoverable. They differ in the source: Horn's from an implicature of *some*, this one from the
kernel of *all*. Horn (1972) is in the reference list; the others would enter with **[verify]**.

### 17.40 Three questions on §17.39: Horn, Katzir and Singh's primitives, and where the O corner's cut lies (the user, 2026-10-01; a discussion, nothing specified)

> Horn's account doesn't seem to explain why it is "some" that is lexicalized instead of the O corner. Also, can you tell me what is "the lexicon's primitive" referred to by Katzir and Singh? Also, can you justify your claim that the O corner's theta A approaches 1 instead of 0?

**Source read for this section.** Katzir and Singh, "Constraints on the lexicalization of logical
operators", the authors' manuscript dated 24 April 2013, from `carleton.ca/singhr`. Published in
*Linguistics and Philosophy* 36, 1–29 (the journal's record, not read). Page numbers below are the
manuscript's. Not in `agent/literature/`. A new citation: **[verify]** against the published version.
Horn's own texts were not read; what follows on Horn is Katzir and Singh's report of him.

**1. Horn.** The user is right, and Katzir and Singh say the same.
- Horn's first condition keeps an inventory small: a corner that another corner implicates need not be
  lexicalized. With \(\{A,I,E\}\), *some* implicates *not all*, so the O corner is superfluous.
- That condition "does not choose a unique three-corner winner" (ms. p. 6). With \(\{A,E,O\}\), the O corner
  implicates *not no*, which is *some*, "so lexicalizing I (= ¬E) is superfluous" on the same reasoning.
- Horn breaks the tie with a second condition, their (9), the *Negation Condition* (ms. p. 7): of two
  inventories that cover the same ground, the one with more instances of negation cannot be lexicalized.
  \(\{A,I,E\}\) has one, in E; \(\{A,E,O\}\) has two.
- So in Horn the choice of *some* over the O corner rests on the premiss that E and O are the negative,
  marked corners and A and I the positive ones. Katzir and Singh grant that this is hard to ground: "In
  what sense, for example, is the truth table for *and* basic and positive, and in what sense is the table
  for *nor* non-basic and negative?" (ms. p. 11).
- Their own version drops the second condition and puts markedness into the alternatives: an item's
  alternatives are at most as marked as it is. Then *some* has *all* as an alternative and not the O corner,
  while the O corner has both *no* and *some*. Denying both contradicts, so the O corner yields no
  implicature, and only the inventory built on *some* survives (ms. pp. 21–23). The asymmetry still enters
  as the premiss that the O corner is a positive corner plus negation.

**2. The primitives.** Two, and negation beside them.
- Their constraint (17), ms. p. 11: "The only simplex operators in C are A (the rule-based extension of ⊓
  in C) and I (the rule-based extension of ⊔ in C)." The negative corners "must be derived structurally, by
  combining a node for ¬ … with a node for A or I: E := ¬I and O := ¬A".
- §3, ms. pp. 16–17: ⊓ is the infimum, the greatest lower bound, and ⊔ the supremum, the least upper bound,
  on a domain ordered by \(0<1\). *And*, *every* and *must* are infima; *or*, *some* and *may* are suprema.
  "inf and sup are duals" (fn. 42): one becomes the other when the ordering of the truth values is
  reversed.
- **A correction to §17.39.** It said that for Katzir and Singh "the O corner is not definable from the
  primitives of the lexicon without added complexity". That is misleading. In their system the E corner
  and the O corner are equally complex, each one negation over a primitive. The restriction to two
  primitives explains why operators off the square, such as exclusive *or* and *all-or-none*, are not
  lexicalized. The O corner is excluded by the Gricean condition, as in Horn.

**3. Where the O corner's \(\theta_A\) lies.** The claim of §17.39, that it approaches one, cannot be
justified and is withdrawn.
- *Some* is resolved as \([-\theta_L,\theta_A]\): the lexical cut at the zero end, and the alternative cut
  as the inclusive upper end, towards one (R2-117).
- The O corner is the reflection of *some*. The reflection carries the lexical cut to \(+\theta_L\), the
  *all* end, and the alternative cut to the lower end, towards zero. The O corner is \([\theta_A,\theta_L]\)
  with \(\theta_A\) near zero: the form R2-118 gives the minimum adjective.
- The agent's error: it gave the O corner an ordering of its own, running from *all* to *none*, and then
  applied "the cut just above its own zero is the alternative cut". That made the O corner's cut at the
  *all* end the alternative cut. Under the reflection of *some* that cut is the lexical one. Nothing
  motivated the reversed ordering.
- So the user's characterization stands as stated: the O corner has the minimum adjective's form, with its
  alternative cut near zero. §17.39's item 5 and its candidate cause are withdrawn. The candidate had the
  cut resting at one for the O corner; it is *some* whose alternative cut is towards one.

**What the corrected placement suggests (the agent's speculation; nothing is derived).**
- *Some* and the O corner cover the same ground with the roles of the two cuts exchanged. In *some* the
  exclusion of *none* is lexical and the exclusion of *all* is settled at the alternatives level. In the O
  corner the exclusion of *all* is lexical and the exclusion of *none* is settled.
- Each has a literal reading that admits the far endpoint: *some* admits *all* when \(\theta_A\) sits at
  \(+\theta_L\); the O corner admits *none* when \(\theta_A\) sits at \(-\theta_L\).
- On the conjecture of §5.1 these are not alike. \(\theta_A\) can sit at \(+\theta_L\), where it is inclusive.
  It hovers near zero without resting on it. *Some* can therefore reach its literal reading, and the O
  corner cannot reach its own. An entry whose literal reading requires the cut to rest on zero would not
  be a stable entry.
- A minimum adjective has the O corner's form and no such requirement: it is false at its zero (0.01 in
  Experiment 2), so its cut never has to rest there. On this reading a flipped *some* can be lexicalized
  only as an item that excludes its zero for good, which is a minimum-standard adjective and not *not all*.
- This would supply what Horn's account takes as a premiss: the choice of *some* over the O corner would
  follow from the asymmetry between zero and one, not from counting negations.
- Open on this candidate: the dynamics (item 7 of §5.1); a criterion for which end is zero; why complex
  forms such as *not all* are unproblematic. The E corner is not a difficulty here: *no* is the zero cell
  by a lexical cut and needs no alternative cut to rest anywhere.

### 17.41 The O corner framed as a conjecture (the user, 2026-10-01; §17.26 amended, not applied)

> Good. In section 5, frame this as conjecture and state what remains to be derived for this conjecture.

**Ruling (R2-122).** The account of §17.40 enters Section 5 as a conjecture, with what remains to be derived
for it stated.

**Task S5-33.** §5.1 gains a subsection, *A conjecture on the O corner*, after *A conjecture on the
alternative cut* and before *What the proposal answers about alternatives*. Its text is in §17.26, in
place. Five bullets: the gap; what the corner is in the proposal; the conjecture; how it stands beside
Horn's account; what remains to be derived for it.

**Choices the agent made in drafting, each open to correction.**
- *A number.* The conjecture is called Conjecture IV, after I (§5.2), II (§5.1) and III (§5.0).
- *Placement.* §5.1 and not §5.0, because the conjecture uses \(\theta_A\). §5.0's sentence on the O corner
  gains a pointer to it.
- *The statement.* "An entry whose literal reading requires the cut to rest on zero is not lexicalized."
  It is conditional on the conjecture on the alternative cut, and says so.
- *No figure.* §17.40 cited 0.01 for the minimum adjective at its zero. The text says "is not judged true
  at its zero (§4.2.1)" and quotes no number.
- *What remains to be derived* has five points. Three were in §17.40 (the dynamics; a criterion for zero;
  the complex form). Two are added: what lexicalization is in an architecture whose inventory is
  stipulated and whose lexical level is clamped, and whether the conjecture carries over to connectives
  and modal verbs. Item 8 of §5.1's list points to them.

**Citations.**
- Horn (1972) is in the reference list, and the generalization is cited "as reported by Katzir & Singh",
  because Horn's text was not read.
- Katzir and Singh (2013) is new and carries **[verify]**: the authors' manuscript of 24 April 2013 was
  read (§17.40), and the published version, *Linguistics and Philosophy* 36, 1–29, was not. It joins
  S5-16's list. The reference-list entry waits for the check.

**Also affected, at application.** The applied §5.2 has the O-corner sentence ("In the present
implementation the reflected O corner …"). §17.8 already moves it to §5.0, where it now carries the
pointer.

### 17.42 What separates *not all* from a minimum adjective is the type (the user, 2026-10-01; §17.26 amended)

> I have an objection. You claimed that minimum-class adjective does not have the same requirement because it is evaluated to be true at its scale's zero. But the same can be said of not all. My understanding is that notall is problematic because it has the type quantification and thus requires a settle literal reading to be lexicalized. Adjectives, in contrast, do not require a settled literal reading.

**What the agent had written, and why it fails.** §17.41's Conjecture IV separated the minimum adjective
from *not all* by an observation: the adjective "is not judged true at its zero, so its cut never has to
rest there". The user's objection holds. The same can be said of *not all*, which in use is not taken to
be true of *none* either. And within the proposal the two cases are one: by R2-118 the minimum
adjective's cut at its zero end is the alternative cut, exactly as the cut of *not all* towards *none* is.
Neither excludes its zero by a lexical cut, so the observation cannot separate them. The sentence is
withdrawn.

**Ruling (R2-123).** *Not all* is problematic because it has the type of quantification, and an entry of
that type requires a settled literal reading to be lexicalized. An adjective does not require a settled
literal reading.

**Changes to §17.26, made in place.**
- *Conjecture IV* now ends: "… the literal reading of *some* can be settled and that of *not all* cannot.
  The conjecture is that an entry of the type of a quantifier requires a settled literal reading to be
  lexicalized, and that an adjective does not. A minimum adjective has the form of *not all*, and its cut
  hovers in the same way. Being an adjective, it is lexicalized all the same."
- *What remains to be derived for it* gains a point, placed second: "Why an entry of the type of a
  quantifier requires a settled literal reading and an adjective does not. The architecture does not
  distinguish the two types: under Conjecture II a quantifier and an adjective take entries of one form on
  a scale. Conjecture I, on which predicates with unstable atomicity have weaker lexical strength (§5.2),
  may bear on the difference; the link is not derived."
- The point on lexicalization now ends "in which a quantifier whose literal reading cannot be settled
  fails to be acquired".

**One sentence in that text is the agent's and not the user's.** The pointer to Conjecture I. Its ground:
the user said in §17.39 that a lexicalized O corner would behave like a minimum adjective "except with
harder lexical strength", and Conjecture I ties weaker lexical strength to unstable atomicity, which §4.2.1
attributes to gradable adjectives. To be struck if the user does not want the link suggested.

### 17.43 The pointer to Conjecture I kept; Chierchia (2010) read for comparison (the user, 2026-10-01; nothing specified)

> Yes, the pointer to Conjecture I should be made.  Given this, Chierchia's paper on mass noun and vagueness might be worth looking into and see if any thing is worth comparing to.

**Ruling (R2-124).** The pointer to Conjecture I in §17.42's text stays. Chierchia's paper is to be looked
into for anything worth comparing.

**The source.** `agent/literature/Chierchia_2010_massnoun.pdf` (untracked), the published article, 51 pages
with a text layer. Record from its first page: G. Chierchia, "Mass nouns, vagueness and semantic
variation", *Synthese* (2010) 174:99–149, DOI 10.1007/s11229-009-9686-6. PDF page \(k\) is journal page
\(98+k\). Read: pp. 99–101, 116–124.

**What the paper says, on the pages read.**
- *The thesis* (abstract, p. 99): "the mass/count distinction is a matter of vagueness. While every
  noun/concept may in a sense be vague, mass nouns/concepts are vague in a way that systematically impairs
  their use in counting."
- *Supervaluation* (pp. 118–119). A vague predicate is a partial function into truth values, with a
  positive extension, a negative extension, and a gap, "P's vagueness band". A context \(c'\) is a
  precisification of \(c\) when every band in it is smaller or equal. A formula is "definitely true" when it
  is "true relative to every total precisification". What is in the positive extension "will remain stable
  no matter how we make \(c\) more precise", and tautologies "come out as definitely true … even if P(a)
  does not have a stable value".
- *Stable and unstable atoms* (pp. 120–121). Being atomic "becomes a vague and context dependent notion".
  Unstable individuals "may fall on either side of the atom/sum divide in different precisifications".
  (39): "The stable atoms of a property are the atoms of that property in every precisification of the
  original context", and "stable atomicity will differentiate count from mass nouns".
- *Two bands* (p. 122). "The vagueness band of a count noun can be viewed as 'horizontal': it takes place
  at the level of the stable atoms; the vagueness band of a mass noun is 'vertical': the generating
  elements may be split into components more than one way."
- *Counting requires stability* (pp. 116, 118, 122, 124). "In the case of mass nouns such 'smallest things'
  are too vaguely specified to be counted." "We don't know what to count, not even in principle (although
  we will of course be able to measure)." "The property used for counting must have stable minimal
  entities (i.e., the same ones in every precisification)." (47d) builds "into numbers a presupposition
  that makes them defined only relative to properties that have stable atoms".
- *His own comparison with adjectives* (pp. 117–118). For an absolute adjective like *dry* "there is a
  natural cut off point … (even though its exact characterization might still be vague)", and for *tall*
  it "is much more elusive. The same, I suggest, applies to the mass/count contrast."

**What is worth comparing (the agent's assessment).**
1. *Conjecture I's term.* The outline speaks of "unstable atomicity" (§4.2.0, §4.2.1) and cites no source
   for it. Chierchia defines stable atomicity exactly, as sameness of atoms across precisifications. His
   is a property of a noun's denotation. Ours is the number \(n\) of atoms a predicate resolves on a scale,
   which fixes \(\theta_L\). The comparison would give the term its precedent and state the extension from
   nouns to scalar predicates as this paper's.
2. *Conjecture IV's open point.* R2-123 has an entry of the type of quantification require a settled
   literal reading and an adjective not. Chierchia's nearest claim: counting requires stable atoms, and
   measuring does not. A quantifier counts atoms, and an adjective measures a degree. That would be a
   ground for the difference between the two types. His claim is a presupposition of numerals on the noun
   they combine with. It is not a condition on which quantifiers are lexicalized, and he does not discuss
   the O corner. It is a precedent, not the same claim.
3. *The two bands, and what the architecture conflates.* His horizontal band is vagueness about where a
   predicate's boundary lies; his vertical band is vagueness about what its atoms are. In the architecture
   the place of the lexical cut is a function of the atomicity, \(\theta_L=\log(2n-1)\), so the two are one
   parameter. §4.2.2 reports the consequence: the minimum class's fit goes to the smallest \(n\) of the
   ladder, which is the only way the architecture can move the cut. An alternative cut \(\theta_A\) would
   separate the place of the cut from \(n\). This is the agent's observation.
4. *A second formal account of affirmability.* The user's distinction between what is not false and what
   can be affirmed (R2-110) has Vickers as one formal account in §5.0. Supervaluation is another: the
   positive extension is what is definitely true, and the band is what is neither. The half-shut door lies
   in the band between *open* and *closed*. The two accounts differ on one point. Under supervaluation "the
   door is open or it is not open" is definitely true although neither disjunct is. On Vickers's account a
   disjunction is affirmed only by affirming a disjunct. Which the user's notion follows is not settled by
   anything said so far.
5. *His adjective analogy against our data.* He groups the absolute adjectives together as having a natural
   cut-off. In Experiment 2 the maximum class's cut is tight and the minimum class's is loose (§4.2.1), so
   within the absolute adjectives the two classes differ in just the respect he uses to tell count from
   mass.

**Candidate changes, none specified.**
- (a) §5.2's Conjecture I bullet and §4.2.1's clause cite Chierchia (2010, pp. 120–121) for stable
  atomicity, and say that the notion is extended here from a noun's atoms to the atoms a scalar predicate
  resolves.
- (b) Conjecture IV's second open point gains the precedent of comparison 2.
- (c) §5.1 or §5.2 states comparison 3: what a separate alternative cut would disentangle.
- (d) §5.0's first candidate names supervaluation beside Vickers, with the difference of comparison 4.
- Reference-list entry, when any of these is applied: "Chierchia, G. (2010). Mass nouns, vagueness and
  semantic variation. *Synthese, 174*, 99–149. https://doi.org/10.1007/s11229-009-9686-6". The issue
  number is not printed on the copy and is left out until checked.

**Question (Q106).** Which of (a) to (d) should be carried, and is "unstable atomicity" in Conjecture I
taken from Chierchia?

### 17.44 Conjecture I cites Chierchia (2010); two footnotes (the user, 2026-10-01; §17.26 amended, not applied)

> Yes, my conjecture I is exactly taken from Chierchia, so this paper should be cited there. Regarding what should be carried to the paper, (b) should be added as footnote, (c) is not needed, and (d) should also be footnote.

**Rulings (R2-125).**
- Conjecture I is taken from Chierchia (2010), and the paper is cited where the conjecture is stated.
- (b), the precedent that counting requires stable atoms and measuring does not, is a footnote to
  Conjecture IV's open point.
- (c), on the architecture tying the place of the cut to atomicity, is not carried.
- (d), supervaluation beside Vickers, is a footnote in §5.0.

**Task S5-34: Conjecture I cites its source.** Three places.
- *§5.2*, the opening of the Conjecture I bullet (replaces S5-31's):

> - **Conjecture I.** Conjecture I holds that predicates with unstable atomicity have weaker lexical strength. Atomicity here follows the definition by Chierchia (2010, pp. 120–122): a property's atoms are stable when they are its atoms in every precisification of the context, and unstable otherwise. In the architecture's quantities, the atoms a predicate resolves number \(n\) (§3.3), and lexical strength is \(\Lambda\). No position is taken on it. …

- *§4.2.1*, the clause in *Why \(n\) and \(\Lambda\) are swept* (replaces S5-30's): "Conjecture I, that
  predicates with unstable atomicity (Chierchia, 2010) have weaker lexical strength (§5.2), is a claim about
  \(n\) and \(\Lambda\) together, …".
- *`main.ipynb`*, appendix F §1 (extends S5-32): the Conjecture I paragraph gains "Atomicity here follows
  the definition by Chierchia (2010)", and the notebook's References cell gains the entry. Prose only.

**What the citation is made to carry.** The agent read pp. 99–101 and 116–124. Stable and unstable
atomicity are defined there. "Weaker lexical strength" was not found on those pages, and lexical strength,
\(\Lambda\), is a quantity of this architecture. The draft therefore attributes the notion of atomicity to
Chierchia and states the rest in the architecture's quantities. If the conjecture's second half also has a
passage in the paper, the user is to say where, and the sentence will cite it.

**Task S5-35: the two footnotes.** Both are in §17.26, in place.
- `[^countmeasure]`, on the second open point of Conjecture IV, after "the link is not derived". It quotes
  pp. 118, 122 and 124, says that taking a quantifier to count and an adjective to measure is this paper's
  reading, and says that Chierchia's claim is about numerals and nouns and not about the O corner.
- `[^supervaluation]`, on §5.0's first candidate, after the sentence that introduces Vickers. It cites
  pp. 118–119 for the positive extension, the negative extension, the gap and "definitely true".
  - §17.43 stated the difference between the two accounts through a disjunction, and said that on
    Vickers's account "a disjunction is affirmed only by affirming a disjunct". That was not on the pages
    of Vickers that were read. The footnote states the difference through negation, which is: Vickers,
    p. 8, read in §17.7; Chierchia, p. 119, "tautologies … come out as definitely true … even if P(a) does
    not have a stable value".
  - Chierchia's own references for supervaluation (van Fraassen, Fine, Kamp; his fn. 2, p. 100) were not
    read and are not cited.

**Reference list.** A new entry between Chierchia (2004) and Chierchia (2017), verified in the user's
copy: "Chierchia, G. (2010). Mass nouns, vagueness and semantic variation. *Synthese, 174*, 99–149.
https://doi.org/10.1007/s11229-009-9686-6". No issue number is printed on the copy.

**Q106 is closed.**

### 17.45 The wording of Conjecture I's citation (the user, 2026-10-01; §17.44's draft amended)

> For conjecture I, say "atmoicity here follows the definition by Chierchia...""

**Ruling (R2-126).** The sentence reads "Atomicity here follows the definition by Chierchia (2010,
pp. 120–122): …". §17.44's draft for §5.2 is amended in place, and the notebook's sentence takes the same
wording. "Its notion of atomicity is taken from Chierchia" is withdrawn.

**One change beside it.** The draft's next sentence said "atomicity is \(n\), the number of atoms a
predicate resolves". Beside a definition on which atomicity is a matter of which atoms are stable, that
read as a second definition. It now says "the atoms a predicate resolves number \(n\)".

### 17.46 Section 5 broken into two sections (the user, 2026-10-01; not applied)

> Good. Now we want to break the current section 5 into two sections. Starting from the realizability subsection, the contents belong to section 6 instead. Then, the conclusion should be the last subsection of section 6.

**Ruling (R2-127).** The present Section 5 is broken into two sections. Section 5 keeps §§5.0–5.2. From
*Realizability, halting, and plausibility* on, the subsections belong to Section 6, and the Conclusion is
the last subsection of Section 6.

*Amended by §17.48 (R2-129): a new §6.1 takes the interpretation of the scale-class comparison, and every
Section 6 number below is one higher. §17.48 holds the map in force.*

**The map.**

| Present | After the split | Title |
|---|---|---|
| §5.0 (specified in §17.26, not applied) | §5.0 | Locating the asymmetry between zero and one by elimination |
| §5.1 | §5.1 | Specification of an alternatives level |
| §5.2 | §5.2 | Interpretation of the scale-class comparison |
| §5.3 | §6.1 | Realizability, halting, and plausibility |
| §5.4 | §6.2 | Cost in the dynamics |
| §5.5 | §6.3 | What the algorithm specifies |
| §5.6 | §6.4 | Limitations |
| §5.7 | §6.5 | Predictions |
| Section 6 | §6.6 | Conclusion |

The unnumbered groups of the present §5.6 (*Numerical substrate*, *Architectural limits*, *Open read-out
question*) keep their headings under §6.4. The Conclusion keeps its five numbered items under a
second-level heading, "## 6.6 Conclusion". No bullet's text is changed by the split.

**Task S5-36: the split, in the applied outline.** Each pattern below was counted in
`integrated_outline.md` at commit 7f3c740 and occurs once.

1. *Headings.* A rule and a new first-level heading for Section 6 are inserted before the present
   "## 5.3 Realizability, halting, and plausibility". The five headings "## 5.3 …" to "## 5.7 …" become
   "## 6.1 …" to "## 6.5 …". The rule before "# 6. Conclusion" is removed, and that heading becomes
   "## 6.6 Conclusion".
2. *Pointers in applied text.* Three sites point into the moved subsections.
   - §0, item 3: "(see §5.5)" becomes "(see §6.3)".
   - §3.6, the bullet on the mode: "(§5.6)" becomes "(§6.4)".
   - §4.1.3, the specification check on the grid: "(§§3.2 and 5.6; …)" becomes "(§§3.2 and 6.4; …)".
   - Every other pointer into Section 5 in the applied outline is to §5.1 or §5.2 and stands.
3. *Word allocation table* (outline metadata). The two rows "Section 5. Discussion | 2,460 words" and
   "Section 6. Conclusion | 350 words" no longer describe the sections that carry those names. They are
   merged into one row, "Sections 5–6 | 2,810 words", and the total stays 11,045. The division between
   the two sections is left to the re-derivation the table's note already promises (Q10).
4. *Reference list.* Its scope paragraph says "Sections 3–6". That stands.

**Consequences for what this round has specified and not applied.**
- §17.26's text of §5.0 and §5.1, and §17.8's text of §5.2, contain no pointer into the moved subsections.
  They are unchanged.
- The tasks keep their identifiers. Their sites move as follows.

| Task | Site as recorded | Site after the split |
|---|---|---|
| S5-3 | "verdict" in §§5.3 and 5.5 | §§6.1 and 6.3 |
| S5-4 | "commitment 7" in §5.3 | §6.1 |
| S5-5, S5-6, S5-7 | §5.6, *Numerical substrate* | §6.4, *Numerical substrate* |
| T5-5 | §5.6 | §6.4 |
| R3-T7 | §5.6's *m = 2* bullet | §6.4's *m = 2* bullet |
| §17.8's carried note | §5.7's last bullet | §6.5's last bullet |
| S5-8, S5-9 | §6 item 4; §6 | §6.6 item 4; §6.6 |
| R3-T4 | §6 item 5 | §6.6 item 5 |
| T6-1, T6-2, the §6 half of S4-e | §6 | §6.6 |

- Earlier subsections of this file are not rewritten. They keep the numbers of their day, and this table
  is the map. Where §17.36 says "§§5.3–5.7 and Section 6 are not yet specified", read "§§6.1–6.6".

**Outside the outline.**
- *`main.ipynb`.* No cell cites an outline subsection of Section 5 or 6 by number. The one "§5.1" in the
  notebook is Bogacz's (2017). Nothing changes.
- *`agent/decisions.md`.* Its header already carries two notes of this kind (OR9, CX7). A third is added
  with the map above. The entries' own lines name `sections_3-6.md` with the numbers of their day and are
  not rewritten.
- *`agent/agent.md`.* No pointer into the moved subsections. Nothing changes.
- *`thesis_outline/sections_3-6.md`.* It is the superseded source of the integrated outline and is not
  touched.

**Question (Q107): the two section titles.** The user's instruction gives no titles. "5. Discussion" and
"6. Conclusion" no longer fit: Section 6 would hold five subsections that are not the conclusion.
- *The agent's proposal.* "5. Discussion: the asymmetry and an alternatives level" and "6. General
  discussion and conclusion". After the split, Section 5 holds what the two evaluations lead to: the
  asymmetry located in §5.0, the level proposed in §5.1 with Conjectures II and IV, and the reading of
  the scale-class comparison in §5.2 with Conjecture I. Section 6 holds what concerns the architecture as
  a whole: realizability, cost, what an algorithm specifies, limitations, predictions, and the conclusion.
- Until the user rules, S5-36 is written with those two titles as placeholders.
- *Ruled in §17.47 (R2-128):* "5. Conjectures regarding an additional level" and "6. Limitations and
  conclusion". The proposal above is withdrawn, and S5-36 takes the ruled titles.

**Status.** S5-36 touches only headings, three pointers and the metadata table. It does not depend on the
text of §§5.0–5.2 and can be applied before it or with it, on the user's word. Nothing is applied.

### 17.47 The two titles; Section 5's subsections to be reorganized (the user, 2026-10-01; a proposal, not applied)

> Currently, the section 5 subsections are all too long. We should look at how to better organize the content in this section into subsections.
> Section 5 should be named "Conjectures regarding an additional level"
> Section 6 should be named "limitations and conclusion"

**Ruling (R2-128).** Section 5 is "Conjectures regarding an additional level". Section 6 is "Limitations
and conclusion". Q107 is closed, and S5-36 takes these titles. The subsections of Section 5 are to be
reorganized; what follows is the agent's evaluation and proposal, on which the user has not ruled.

**How long the drafted subsections are.** Words of outline text, counted in §17.26 and §17.8.

| Drafted subsection | Words | Of which |
|---|---:|---|
| §5.0 Locating the asymmetry | 1,600, and 230 in two footnotes | twelve bullets under no sub-heading; the first candidate alone is 330 |
| §5.1 Specification of an alternatives level | 3,810, and 110 in a footnote | design 740 · motivations 860 · Conjecture II 420 · Conjecture IV 590 · alternatives and Katzir 650 · what remains 370 · present gain 170 |
| §5.2 Interpretation of the scale-class comparison | 760, about 820 with S5-34 | Conjecture I 210 · the rest 550 |

For comparison, the subsections of Section 4 run from 150 to 780 words, apart from the two set-ups.

**What is wrong beside the length.**
- §5.0 does three things under one heading: it defines the scale and the flip, it makes the argument by
  elimination, and it lists two candidates.
- §5.1 does five: a design, its motivations, two conjectures, a comparison with Katzir, and a list of what
  is not derived.
- The section is now named for its conjectures, and they are stated in four different places: III inside
  §5.0's first bullet, II and IV in the middle of §5.1, and I in §5.2.
- 550 words of §5.2 are not about a conjecture or about an additional level. They interpret the comparison
  of §4.2.

**Proposed structure.** Three second-level subsections, each divided as §4.1 and §4.2 are, with a §5.0
that states the four conjectures as §4.1.0 and §4.2.0 state the hypotheses. No bullet is cut. Each
subsection is a set of the drafted bullets, moved whole, except where *New or changed text* says
otherwise.

| New | Title | Drafted bullets it holds | Words |
|---|---|---|---:|
| §5.0 | The conjectures | new: the four conjectures, one sentence each | 200 |
| **§5.1** | **The asymmetry between zero and one** | | |
| §5.1.1 | Zero, one, and a scale's identity | *Zero and one*; *What a scale's identity is* | 300 |
| §5.1.2 | Two reversals and the flip | *Two reversals*; *The flip* | 205 |
| §5.1.3 | Locating the asymmetry by elimination | *The architecture is symmetric under the flip*; *The argument*; *Which asymmetry* | 425 |
| §5.1.4 | First candidate: truth and falsity are not interchangeable | *First candidate*, with `[^supervaluation]` | 330 |
| §5.1.5 | Second candidate, and how the two relate | *Second candidate*; *How the candidates relate*; *What the data add*; *No position is taken* | 290 |
| **§5.2** | **The additional level** | | |
| §5.2.1 | The present gain | *Status of the present gain* | 170 |
| §5.2.2 | Design: one opposition per level | *The design*; the four bullets on the log-odds coordinate; tilt and width | 325 |
| §5.2.3 | The alternative as a cut | *Binarity: two examples* (*Mary came*, *Some*, *A third solution*, *Where the cut sits*) | 410 |
| §5.2.4 | Motivations from the design: locality and complexity | *Locality*; *Complexity*, with `[^localcomplexity]` | 395 |
| §5.2.5 | Motivations from the evaluation: the asymmetry and consistent strengthening | *The asymmetry between antonyms*; *Consistent strengthening* | 470 |
| §5.2.6 | The four questions about alternatives, and the symmetry problem | the four answers; *The symmetry problem* | 385 |
| §5.2.7 | Beside Katzir's structural alternatives | *Beside Katzir's structural alternatives* | 270 |
| **§5.3** | **The four conjectures** | | |
| §5.3.1 | Conjecture I: atomicity and lexical strength | §5.2's *Conjecture I* bullet, with S5-34 | 270 |
| §5.3.2 | Conjecture II: the alternative cut and the scale classes | *Conjecture II*; *The cut as a state*; *What this connects*; *What is suspended*; *What it leaves open* | 425 |
| §5.3.3 | Conjecture III: antonyms share a scale without partitioning it | gathered from §5.0, with `[^totalpartial]` | 200 |
| §5.3.4 | Conjecture IV: the O corner | *The gap*; *What the corner is here*; *Conjecture IV*; *Beside Horn's account*; *What remains to be derived for it*, with `[^countmeasure]` | 590 |
| **§5.4** | **What remains to be derived** | items 1 to 8, and the closing bullet | 375 |

The longest subsection falls from 3,810 words to 590. Sixteen of the eighteen are under 430.

**Why this order.**
- §5.1 is the problem, §5.2 the proposal, §5.3 what is conjectured about it, and §5.4 what is owed.
- The conjectures are gathered because the section is named for them. The cost is that §5.1 and §5.2 use
  Conjecture III by name before §5.3.3 develops it (the architecture's partition, in §5.1.3; *bent* and
  *straight*, in §5.2.7). §5.0 pays that cost: each conjecture is stated once at the head of the section.
- Within §5.3 the conjectures keep their numbers. The order also follows what depends on what: IV uses
  II's form and points to I.
- *The present gain* opens §5.2 instead of closing it. It says what the present architecture has in place
  of alternatives within a trial, which is what the level is proposed to add.
- The motivations divide by their ground. Locality and complexity are properties of the design. The
  asymmetry and consistent strengthening are findings of §4.2 and §4.1.

**The alternative considered.** Keep each conjecture where its context is: III in §5.1.1, II after
§5.2.3, IV after II, I last. That needs no §5.0 and moves no sentence. It leaves the conjectures spread
over three subsections of a section named for them. The agent recommends the gathered structure.

**New or changed text the proposal needs.** Everything else is a move.
1. *§5.0*, new. Draft:

> ## 5.0 The conjectures
>
> - This section states four conjectures. None is tested by the evaluations of Section 4. Each is stated with what it rests on and with what remains to be derived for it.
> - **Conjecture I.** Predicates with unstable atomicity have weaker lexical strength (§5.3.1).
> - **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, and the classes differ in where the cut lies (§5.3.2).
> - **Conjecture III.** An adjective and its antonym occupy the same scale without partitioning it (§5.3.3).
> - **Conjecture IV.** An entry of the type of a quantifier requires a settled literal reading to be lexicalized, and an adjective does not; the O corner, *not all*, has no such reading (§5.3.4).
> - Conjecture I concerns the lexical level of the present architecture. Conjecture III is denied by the present architecture, in which an antonym pair partitions the scale (§5.1.3). Conjectures II and IV are stated in terms of an additional level, the alternatives level, which §5.2 specifies and which is not implemented. §5.1 locates the asymmetry that this level is one way of resolving.

2. *§5.3.3*, gathered. The statement of Conjecture III leaves *Zero and one*, with its footnote. The
   sentence "Conjecture III is therefore independent of which identity is chosen" leaves *What a scale's
   identity is*; the fact it rests on (a partition needs only the set) stays there. The subsection adds
   two pointers and no claim: that the architecture's partition is what the conjecture denies (§5.1.3),
   and that the gap in Experiment 2's truth judgements is what it follows (§4.2.1). Draft:

> ### 5.3.3 Conjecture III: antonyms share a scale without partitioning it
>
> - **Conjecture III.** A minimum adjective and its maximum antonym occupy the same scale without partitioning it: a partition of the scale rests on an entry and its kernel, \(\{\chi,\ker\chi\}\) (§3.4), not on antonymy.[^totalpartial]
> - **What it denies.** In the present architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. That is a consequence of one \(\theta_L\) fixing both endpoints, not a property of antonymy (§5.1.3).
> - **What it follows.** Experiment 2's truth judgements leave some images judged neither (§4.2.1). The conjecture follows that observation and is not tested by it.
> - **What it does not depend on.** Whether two entries partition a scale needs only the scale as a set of degrees (§5.1.1). The conjecture is therefore independent of which identity of the scale is chosen.
> - **What remains.** Either candidate of §5.1 gives a pair that does not partition the scale. Which one does, and with what width, is not derived (§5.4, item 7).

3. *§5.1.1*, *Zero and one*: its last sentence becomes a pointer, "Whether such a pair partitions the
   scale is the subject of Conjecture III (§5.3.3)."
4. *Pointers inside the text.* "item 7 below", "the examples above", "conjectured above", "§5.0", "§5.1"
   and "§5.2" are rewritten to the new numbers when the consolidated text is re-issued under the
   structure the user approves. The same holds for the pointers into Section 5 from applied text: §1's
   "(see §5.1, *Status of the present gain*)", §3.4's "the alternatives level of §5.1", and those S5-30
   writes into §4.2.

**Three questions.**
- **Q108.** Is the gathered structure taken, or the alternative, or another?
- **Q109.** Where do the 550 words of the present §5.2 that are not Conjecture I go: *The maximum class*,
  *The minimum class*, *Semantic convention and scale structure*, *What limits the inference*? They
  interpret §4.2 and belong under neither new title as it stands.
  - *(a) Section 6, as its first subsection*, "Interpretation of the scale-class comparison", with
    §§6.1–6.6 of §17.46 becoming §§6.2–6.7. Three of the four bullets say what the comparison does not
    establish, which is what Section 6's new title names. The agent recommends this.
  - *(b) §4.2.7.* Nearest to the data. It would undo the separation of measurement from discussion that
    put this text in §5.2.
  - *(c) A fifth subsection of Section 5.* It keeps the text where it is and sits least well under the
    title.
  - The sixth bullet, *The asymmetry between antonyms*, is a pointer to §§5.0–5.1 and goes with the rest,
    repointed.
- **Q110.** The section's title says "an additional level", and the text calls the level "the
  alternatives level" throughout. The draft of §5.0 names both once ("an additional level, the
  alternatives level"), and §5.2 is headed "The additional level". Should the text keep "alternatives
  level", or change to the title's term?

**Two remarks, not questions.**
- Conjecture I is not about the additional level. It concerns \(n\) and \(\Lambda\), quantities of the
  lexical level. §5.0's last bullet says so.
- Section 6, "Limitations and conclusion", would hold a subsection headed "Limitations" (§6.4 of §17.46).
  That heading is looked at when Section 6 is specified.

**Status.** The titles are ruled. The structure is a proposal. §17.26 and §17.8 are not rewritten until
the user rules on Q108 to Q110. Nothing is applied.

### 17.48 Section 5 under the new structure: the consolidated text (the user, 2026-10-01; not applied; awaits the user's word)

> Q108: gathered. Q109: (a). Q110: the 5.2 subsection title should be named "the proposal: an additional level representing alternatives"; 5.1 should be named "the problem of asymmetry between zero and one"

**Rulings (R2-129).**
- **Q108.** The gathered structure of §17.47 is taken.
- **Q109.** (a): the part of the old §5.2 that is not Conjecture I goes to Section 6 as its first
  subsection.
- **Q110.** §5.1 is "The problem of asymmetry between zero and one". §5.2 is "The proposal: an additional
  level representing alternatives". The agent reads this as settling the term: the heading says what the
  additional level is, and the text goes on calling it "the alternatives level".

**This section is now the text to apply for Section 5.** It supersedes §17.26's text of §§5.0–5.1 and
§17.8's Conjecture I bullet (with S5-31 and S5-34) as the text to apply. Those sections stand as the
record of how each sentence was ruled.

**The map in force.**

| Section 5 | | Section 6 | |
|---|---|---|---|
| §5.0 | The conjectures | §6.1 | Interpretation of the scale-class comparison (old §5.2, less Conjecture I) |
| §5.1 | The problem of asymmetry between zero and one (§§5.1.1–5.1.5) | §6.2 | Realizability, halting, and plausibility (old §5.3) |
| §5.2 | The proposal: an additional level representing alternatives (§§5.2.1–5.2.7) | §6.3 | Cost in the dynamics (old §5.4) |
| §5.3 | The four conjectures (§§5.3.1–5.3.4) | §6.4 | What the algorithm specifies (old §5.5) |
| §5.4 | What remains to be derived | §6.5 | Limitations (old §5.6) |
| | | §6.6 | Predictions (old §5.7) |
| | | §6.7 | Conclusion (old Section 6) |

**What differs from §17.26 and §17.8, beyond the moves.** Every sentence not listed here is as ruled.
1. *§5.0* is new, as drafted in §17.47. The user took the structure that contains it and did not comment
   on its wording.
2. *§5.3.3* is gathered, as drafted in §17.47. *Zero and one* (§5.1.1) ends with a pointer to it, and
   *What a scale's identity is* loses the one sentence that named Conjecture III. The footnote
   `[^totalpartial]` moves with the conjecture.
3. *Labels added where a subsection would hold one long bullet.* The words are unchanged.
   - §5.1.4: the first candidate's bullet is divided at four sentence boundaries, under *Affirmability*,
     *One formal account*, *The two classes*, *The boundary* and *In the architecture*.
   - §5.3.1: the Conjecture I bullet is divided at four sentence boundaries, under *Conjecture I*, *No
     position is taken on it*, *What the sweep reports*, *One observation may bear on the conjecture* and
     *What is suspended*.
   - §5.2.7: the lead bullet loses its label, which the heading now carries.
4. *§5.2.4*: the bullet that introduces the four motivations gains two sentences, "Two are properties of
   the design and are stated here. Two are findings of the evaluation (§5.2.5)."
5. *Pointers.* Each "above", "below", "§5.0", "§5.1" and "§5.2" inside the text is rewritten to the new
   number: 29 replacements, each checked to occur once before it was made.

**Section 5.**

> # 5. Conjectures regarding an additional level
>
> ## 5.0 The conjectures
>
> - This section states four conjectures. None is tested by the evaluations of Section 4. Each is stated with what it rests on and with what remains to be derived for it.
> - **Conjecture I.** Predicates with unstable atomicity have weaker lexical strength (§5.3.1).
> - **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, and the classes differ in where the cut lies (§5.3.2).
> - **Conjecture III.** An adjective and its antonym occupy the same scale without partitioning it (§5.3.3).
> - **Conjecture IV.** An entry of the type of a quantifier requires a settled literal reading to be lexicalized, and an adjective does not; the O corner, *not all*, has no such reading (§5.3.4).
> - Conjecture I concerns the lexical level of the present architecture. Conjecture III is denied by the present architecture, in which an antonym pair partitions the scale (§5.1.3). Conjectures II and IV are stated in terms of an additional level, the alternatives level, which §5.2 specifies and which is not implemented. §5.1 locates the asymmetry that this level is one way of resolving.
>
> ## 5.1 The problem of asymmetry between zero and one
>
> ### 5.1.1 Zero, one, and a scale's identity
>
> - **Zero and one.** Zero and one are the two endpoints of a scale. An adjective and its antonym occupy the same scale, the same degrees along the same dimension, and order it in opposite directions (Kennedy & McNally, 2005, p. 351). What makes the scale shared is its identity, not the presence of both adjectives in one ensemble during inference. In its own ordering, a minimum-class adjective is true above zero and a maximum-class adjective is true at one. The reflection \(R\) exchanges the two, so an asymmetry between the two classes is an asymmetry between zero and one. For a minimum adjective and its maximum antonym, the one's zero and the other's one are the same degree, the absence of the substance the scale measures. Whether such a pair partitions the scale is the subject of Conjecture III (§5.3.3).
> - **What a scale's identity is.** A scale can be identified in more than one way, and each way is well defined once it names the maps under which two scales count as the same. As a set of degrees, they are the bijections. As an order without a direction, the monotone bijections, increasing or decreasing; for an interval these are also the homeomorphisms. As an order with a direction, the increasing ones. With a metric, the isometries. A notion is well defined under an identity when those maps preserve it.
>   - An entry's truth region, its kernel, and whether two entries partition the scale need only the set.
>   - Whether a truth region is open or closed, and whether two cuts coincide, need the order without a direction.
>   - Which endpoint is zero needs the direction. Under the order without a direction the reversal is an isomorphism and exchanges the endpoints, so nothing can be said of zero that is not said of one.
>   - The reflection \(R\) and the mirror image of a cut need the metric, which the architecture's grid supplies.
>
> ### 5.1.2 Two reversals and the flip
>
> - **Two reversals.** The truth values and the scale each have a reversal. On \(\{0,1\}\) it is negation, \(\neg\), which exchanges 0 and 1. On \([0,1]\) it is the reflection \(R\colon s\mapsto1-s\). \(\{0,1\}\) is the two-element Boolean algebra. Its dual is the algebra in which conjunction and disjunction change places, as do 0 and 1, and negation is a dual isomorphism: it carries the algebra onto its dual (Givant & Halmos, 2009, pp. 20–22, 100). It is the only map that does, since the one other bijection of \(\{0,1\}\) is the identity. The scale is not a Boolean algebra: it is a chain in which only 0 and 1 have complements. Many maps reverse its order, and \(R\) is the one among them that also preserves distances and midpoints. Each reversal is a homeomorphism, a map continuous in both directions, provided that every set of truth values counts as open.
> - **The flip.** A lexical entry assigns a truth value to each degree, so it is a map \(\chi\) from the scale to the truth values. The flip sends \(\chi\) to \(\neg\circ\chi\circ R\): reverse the scale, then negate. In the architecture, a minimum adjective's entry is its maximum antonym's entry, flipped, at every \(n\) (§4.2.1).
>
> ### 5.1.3 Locating the asymmetry by elimination
>
> - **The architecture is symmetric under the flip.** The grid and its measure are unchanged by \(R\), the two columns of the utility basis have definite parity (nb appdx. C), one \(\theta_L\) fixes both endpoints, and a minimum item's elicited prior is its antonym's reversed (§4.2.6). A minimum item is therefore its antonym's item, reflected, under the kernel of its antonym's entry. On the shared scale the flip leaves negation alone, so in the architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. That is a consequence of one \(\theta_L\) fixing both endpoints (§4.2.1), not a property of antonymy, and it is what Conjecture III denies (§5.3.3). One consequence is that the reflected O corner, \(\{1\}\), is as representable as \(\{0\}\); why no language has a word for that corner is the subject of Conjecture IV (§5.3.4). Two things are not mirrored. One is \(\mu_u\), the terminating prior, whose sign does not reach the belief here (§4.2.5). The other is the pair \((n,\Lambda)\) fitted per class, which belongs to the comparison and not to the architecture (§4.2.2).
> - **The argument.** Whatever a model computes from structure the flip preserves, it computes for a flipped item as the flip of what it computes for the original. A model symmetric under the flip therefore cannot treat a maximum adjective and its minimum antonym differently, except in ways the flip itself carries over. An asymmetry observed between the two is thereby located: it rests on some structure the flip does not preserve. That the flip is a homeomorphism says little by itself, because a homeomorphism preserves only which sets are open. The argument's force comes from how much more \(R\) preserves: distance, midpoints, uniform measure, and the order up to a consistent reversal. Few structures are left to look at.
> - **Which asymmetry.** §4.2 found two.
>   - The minimum class's posterior departs from its own truth judgements, and the maximum class's does not (§4.2.6). This asymmetry does not require a broken symmetry. The flip does not preserve the size of a truth region: it sends a region of measure \(m\) to one of measure \(1-m\). A maximum adjective keeps the endpoint's cell, and literal conditioning leaves nothing further to settle. Its flip keeps everything but one cell. The architecture, whose flip is exact, produces the direction of this asymmetry (§§4.2.4–4.2.5).
>   - The truth regions of a maximum adjective and its minimum antonym are not complementary: some images are judged neither (§4.2.1). A model symmetric under the flip cannot produce this. It is the asymmetry the argument locates.
>
> ### 5.1.4 First candidate: truth and falsity are not interchangeable
>
> - **Affirmability.** In Boolean logic whatever is not false is true, and some statements are true only vacuously. To affirm a statement asks for more: that it is not false does not suffice to affirm it as true. Affirmability can be mapped to Boolean logic and is not reduced to it. Negation is a dual isomorphism only if truth and falsity are treated alike, and on this view they are not.
> - **One formal account.** Vickers (1989, pp. 6–8) gives one formal account of such a distinction, for assertions judged on finite observations.[^supervaluation] An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse, and an assertion with a boundary case becomes affirmative or refutative as the boundary is excluded or included.
> - **The two classes.** On this reading a maximum adjective and its minimum antonym are assertions of different kinds. On a continuous scale a maximum adjective is true at the endpoint alone. Like Vickers's example of a height of exactly six feet, it can be refuted and never affirmed, and its truth region is closed, with no interior. A minimum adjective, true of whatever exceeds its zero, is affirmative, with an open truth region.
> - **The boundary.** In topological terms, only \(\{\text{true}\}\) is then an open set of truth values, and negation is not continuous. If each adjective is read affirmatively, what can be affirmed of each is an open region, and the two regions omit the boundary between them. At a finite resolution the endpoint's region has a width, and so does the boundary that belongs to neither adjective.
> - **In the architecture.** The architecture's grid makes every cell both open and closed. That erases the distinction, which is why its flip is exact.
>
> ### 5.1.5 Second candidate, and how the two relate
>
> - **Second candidate: the two cuts are not mirror images.** \(R\) sends a cut at \(t\) to a cut at \(1-t\). With one \(\theta_L\), a maximum adjective's cut and its minimum antonym's are reflections of each other, so on the scale they share they are the same cut seen from its two sides. If the two cuts are fixed separately they need not coincide, and the degrees between them belong to neither adjective. This candidate changes nothing about truth values.
> - **How the candidates relate.** Either suffices for a gap between antonyms. The first places the gap at the boundary and gives it the width of the resolution. The second gives it whatever width separates the cuts. Nothing prevents a model from having both: two separate cuts are two open regions with a region of positive width between them. Whether the two are essentially the same solution is left open (§5.3.2).
> - **What the data add.** The gap comes from the minimum adjective, whose judged truth falls off toward the shared endpoint, while the maximum adjective is judged true at the endpoint image only. The gap spans several positions and is wider under artefacts (§4.2.1). Neither candidate predicts its width. *Full* and *empty*, both maximum-standard, are related by \(R\) alone, without negation, and they lie near the contraries the architecture predicts (§4.2.1). Every minimum adjective in the data has a maximum antonym on the same images, so the data cannot separate the flip from the minimum standard (§4.2.6).
> - **No position is taken** between the candidates, and none on whether they are essentially one solution. §5.2 introduces an alternatives level and identifies it as one resolution of the asymmetry (§5.2.5), and Conjecture II connects the two candidates (§5.3.2).
>
> ## 5.2 The proposal: an additional level representing alternatives
>
> ### 5.2.1 The present gain
>
> - The learned gain \(\theta_u^\ast\) depends on the exposure ensemble, but it is shared across trials and consulted identically for each current utterance. Any implicature produced through this route is conventionalized across exposure rather than computed through current alternatives.
> - Within a trial, the lexical field depends only on the observed utterance, the utility level reaches the belief only through \(\varphi_u\), and the objective contains no unobserved utterance. These facts establish the absence of explicit within-trial competition in the present architecture, not in human processing.
> - Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024; §1.6). The present architecture can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial.
> - Levinson's (2000) default generalized conversational implicatures are the nearest precedent for an inference that is not recomputed from scratch. They still differ from the present gain, because they remain keyed to an alternative set at the utterance and are defeasible within the trial.
>
> ### 5.2.2 Design: one opposition per level
>
> - **The design.** Replace the flat three-member inventory with a cascade of complementary pairs. Each level holds a pair, and only a pair, of entries, each the kernel of the other (§3.4). Each level then contains one opposition, and the utility level requires one dimension, \(m=1\).
> - A binary opposition can be represented by one log-odds coordinate. Complementation becomes an affine, order-reversing map \(x\mapsto c-x\), so no softmax normalization over alternatives is required.
> - Affine maps preserve the concavity proof if every new direction has a finite-variance anchor. An unanchored direction would remain flat.
> - The mass position criterion is already binary: \(q_H(\textit{all}\mid\textit{some})<1/2\) is equivalent to negative log-odds for the all-region against its complement. A level representing that opposition could report the criterion through the sign of one unit rather than through a global normalization.
> - This saving is partial. The cell log-odds still requires sums within the two regions unless the level directly represents the aggregate. The mass shift criterion also remains a comparison between two normalized beliefs and has no corresponding one-unit form.
> - What becomes of tilt and width (§3.5) is a conjecture, not a derived result. Within one level of three utterances, a single utility dimension either loses one of the two coordinates or fuses them in a ratio its column fixes (nb appdx. C §§5–6, 9). In a cascade, each opposition is carried by the log-odds unit of its own alternatives level. The conjecture is that tilt and width become patterns across those units: shifting the log-odds at the cut \(-\theta_L\) and at the cut \(+\theta_L\) towards the same end is a tilt, and shifting both outwards, or both inwards, is a change of width. Because the log-odds units are states inferred within the trial rather than learned gains, width would then be settled within the trial rather than fixed by a column. Whether the units' effects compose this simply depends on what remains to be derived (§5.4).
>
> ### 5.2.3 The alternative as a cut
>
> - **Binarity: two examples.** An alternative set has two members: a meaning \(u'\) of the utterance \(u\), and its negation \(\neg u'\), the alternative. The set is binary by construction. What varies is how \(\neg u'\) is solved.
>   - *Mary came.* This is not a case of scalar resolution. It shows that a compound expression admits several solutions. With negation on the predicate, the alternative is *Mary did not come*, or *Mary left*. With negation on the subject, it is *someone else came*. With negation on both, it is *someone else did not come*. Each solution is still a single alternative.
>   - *Some.* Scalar resolution needs negation along one axis only, the scale. The alternative still has more than one solution, and each is a position of the alternative cut \(\theta_A\), which for *some* is the upper end of the resolved region. The cut is inclusive: the region contains the degree at which the cut sits. If the alternative is *all*, \(\theta_A\) lies below \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_A]\), with *all* excluded. If it is *not all*, \(\theta_A\) sits at \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_L]\), with *all* admitted. Both are valid interpretations of *some*.
>   - *A third solution.* The alternative can also be solved so that the negation takes in both *all* and *not all*, as the third solution for *Mary came* negates both constituents. The cut then sits at \(-\theta_L\), and the resolved region is false everywhere on the scale. This is not a contradiction: at high lexical strength, whatever the solution of \(\theta_A\), the alternatives level does not readmit the region below \(-\theta_L\), which the lexical level excludes. The conjecture is that the utility level resists this outcome. It is to be verified when the dynamics of the alternatives level are derived (§5.4, item 7).
>   - *Where the cut sits.* The structure does not force the negation to cut at *all*. It could cut at any point of the domain on which the entry is true. Cuts that are not lexicalized are hard to obtain in inference, so the cut usually falls at a lexicalized one. There are exceptions: with some effort, *some* can be read as not (*most* and *all*), a cut at *most*. How accessible a cut is belongs with exposure (§5.2.1), and what anchors the cut within a trial is not derived (§5.4, item 7). The cut as a state is the subject of Conjecture II (§5.3.2).
>
> ### 5.2.4 Motivations from the design: locality and complexity
>
> - Four considerations motivate the design. They rest on grounds of unequal strength, and each is stated with its ground and with how far that ground can be relied on. Two are properties of the design and are stated here. Two are findings of the evaluation (§5.2.5).
> - **Locality.** *Ground: a derived result.* With one opposition per level, the utility level requires one dimension, and at \(m=1\) the plasticity rule is local (nb appdx. B). Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one cut per level, and one gain for the architecture. *How far it holds:* the result is about the present learning rule at \(m=1\), for a fixed pair. The alternative of an entry can be solved in more than one way (§5.2.3), and the claim requires that the solutions be positions of one cut, taken one at a time, not entries held together at a level. That one column serves the pair at every position of the cut is not derived, and neither is that a cascade's composed maps preserve the result (§5.4, items 2 to 4, 6 and 7). Two further routes stand beside this one: giving each utility unit its own gain (Millidge et al., 2022), and approximating a shared weight by local means (Pogodin et al., 2021), whose transfer to units with different profiles is untested (§3.4).
> - **Complexity.** *Ground: a conditional design argument.* It is the same problem as locality, seen from its other side. Locality limits what a unit computes to its own afferents, and so bounds the work done at a level;[^localcomplexity] the complexity argument asks how many such levels a resolution needs.
>   - Treat scalar resolution as a negative search over the scale. Semantic content excludes a region, and pragmatic strengthening would exclude again within the remaining domain.
>   - The search space contains \(n+1\) distinguishable states. The inventory at a level determines the branching factor.
>   - A cascade of balanced binary cuts would resolve the scale in \(O(\log n)\) levels, provided that each level performs bounded work and cuts remain balanced at every depth.
>   - *How far it holds:* this is not a derived bound or an empirical result. The current inventory \(\langle\textit{no},\textit{some},\textit{all}\rangle\) does not demonstrate the logarithmic saving, because its two cuts remove endpoint cells and leave the interior unresolved. An inventory containing *most*, whose threshold lies at the log-odds midpoint, is the first relevant test of a balanced interior cut.
>
> ### 5.2.5 Motivations from the evaluation: the asymmetry and consistent strengthening
>
> - **The asymmetry between antonyms.** *Ground: an observation and an argument.* Experiment 2's truth judgements leave a gap between antonyms (§4.2.1), and §5.1.3 shows that no model symmetric under the flip can produce it. An alternatives level brings a threshold of its own, \(\theta_A\), and two ways of placing it are open.
>   - In the first, \(\theta_L\) fixes one endpoint and \(\theta_A\) the other: a minimum adjective is true on \([\theta_A,\theta_L]\), with \(\theta_A\) at its zero end. The two cuts are then fixed separately, which is the second candidate (§5.1.5), and the asymmetry is resolved. The reflection no longer leaves the architecture unchanged, so the equal representability of \(\{0\}\) and \(\{1\}\) need not survive. Whether this option also gives consistent strengthening is not established.
>   - In the second, both lexical cuts are kept, at \(-\theta_L\) and \(+\theta_L\), and \(\theta_A\) is a further cut between them. The cut then lies inside the domain the entry leaves open, whatever the base world prior, so this option would give consistent strengthening. The flip remains a symmetry, and the asymmetry is not resolved.
>   - The choice between them is left open. *How far the ground holds:* the argument is exact. The observation depends on reading a mean judgement as a truth value and rests on 11 and 12 image sets (§4.2.1). Neither placement is derived.
> - **Consistent strengthening.** *Ground: an inference from measured floors.*
>   - The mode position criterion is what the present architecture supplies: at \(Z=6\), H1 holds over its whole domain (§4.1.0). The settled field already determines a mode, subject to the further operation of locating it (§3.6). The shift criteria compare the settled belief with a constructed literal baseline and therefore require more machinery.
>   - The shift criteria are not met consistently. The utility level moves the settled mode downward only where the literal listener's mode lies near the cell of *all*, and upward elsewhere (§4.1.0). Across the concentration plane, sharpening the base world prior lowers the floor of the shift criteria and raises the floor of the position criteria, for the mode and for the mass read-out alike (§4.1.5). A drain keyed to an alternative rather than to the base world prior's mass could lower the first without raising the second.
>   - *How far it holds:* this is an inference from the measured floors, at \(Z=6\), and not a result from an implemented alternatives level. The working conjecture is relative to the present architecture: consistent shift is what the present architecture cannot supply and an alternatives level might supply. One architecture cannot establish that within-trial competition is necessary in general. The literal listener cannot be directly observed as a behavioural condition: it is computed from an elicited world state prior and stipulated semantics in every account that uses it, so empirical claims about strengthening are relative to those assumptions (§4.1.1).
>
> ### 5.2.6 The four questions about alternatives, and the symmetry problem
>
> - §1.6 puts four questions to any account that uses an alternatives set. The proposal's answers:
>   1. *Cardinality.* Exactly two members: a meaning of the utterance and its negation. Two is both the minimum and the maximum.
>   2. *Every entry on the scale?* No. A level holds one pair, and the scale's other entries belong to other levels of the cascade.
>   3. *Selection.* By where negation cuts the domain on which the entry is true. The structure does not fix the cut. A lexicalized cut is readily obtained, and others only with effort.
>   4. *Motivation.* The set is computed because one opposition per level is what a local learning rule supports, and, under the conditional argument of §5.2.4, because a cascade of binary cuts is the cheaper search.
> - **The symmetry problem** (Katzir, 2007, pp. 672–674) does not arise here. For Katzir, *all* and *some but not all* are two alternatives of *some*. Denying both contradicts the utterance, only an ignorance inference follows, and one of the two has to be excluded from the set.
>   - *Cardinality.* The set here has two members, the meaning the utterance is resolved to and its negation, so the two are not two alternatives.
>   - *No readmission.* The solution that denies both exists here too: the cut sits at \(-\theta_L\). It is not a contradiction. The alternatives level cuts only within the domain the lexical level leaves open, and at high lexical strength, whatever the solution of \(\theta_A\), the region below \(-\theta_L\) is not readmitted. In Katzir's case the contradiction arises because denying *some but not all* reaches outside *some*, into what the utterance excludes. Here the denial stays inside the domain, and the outcome is a resolved region that is false everywhere on the scale. The conjecture is that the utility level resists that outcome. At low lexical strength the lexical exclusion is itself defeasible (§3.2), and the cut may still cross \(-\theta_L\).
>   - *Kernel.* Katzir's two alternatives are *all* and its kernel within the domain of *some*. Here that pair is the alternative set itself.
>   - *Affirmability.* The contradiction is Boolean: denying *not all* is taken to affirm *all*. If denying a statement does not affirm its negation (§5.1.4), denying *not all* leaves *all* not excluded and does not affirm it. This is stated and not derived.
>
> ### 5.2.7 Beside Katzir's structural alternatives
>
> - Katzir (2007, pp. 678–679) builds the alternatives of an utterance by deleting constituents and by replacing them with items of the same category from the lexicon.
>   - *Shared.* The two interpretations of *some* in §5.2.3 answer to his two symmetric alternatives. Both accounts admit a non-default alternative at a cost: he admits material from outside the lexicon when it is present in the utterance or nearby (pp. 685–686), and here a cut that is not lexicalized is obtained with effort.
>   - *One alternative, not a set.* His set has no fixed size. With the lexicon as source it holds every determiner that can replace *some*, and for a compound expression every substitution at every constituent together. Here each solution is one alternative.
>   - *A kernel, not a lexical item.* His alternatives are built from the lexicon. Here the alternative of an entry is its kernel, whether or not a word names it. The alternative of *bent* is *not bent*, which under Conjecture III (§5.3.3) is not *straight*. In his system *straight*, an item of the same category, is in the set.
>   - *Most.* In his system *most* enters the set by the substitution that admits *all*, so *some* implicates *not most* by default. Here a cut at *most* is a position of the one cut and is obtained with effort. The two accounts differ in what they predict, and the difference is not evaluated here.
>   - *Graded, not categorical.* His bound is a definition: a structure is in the set or it is not. Here a cut that is not lexicalized is hard to obtain, not impossible.
>
> ## 5.3 The four conjectures
>
> ### 5.3.1 Conjecture I: atomicity and lexical strength
>
> - **Conjecture I.** Conjecture I holds that predicates with unstable atomicity have weaker lexical strength. Atomicity here follows the definition by Chierchia (2010, pp. 120–122): a property's atoms are stable when they are its atoms in every precisification of the context, and unstable otherwise. In the architecture's quantities, the atoms a predicate resolves number \(n\) (§3.3), and lexical strength is \(\Lambda\).
> - **No position is taken on it.** The comparison sweeps \(n\), but only across runs: the architecture clamps \(\varphi_L\), so no run varies a predicate's atomicity, and how stably a predicate fixes \(n\), which is what Conjecture I concerns, is not a quantity of any run (§4.2.1).
> - **What the sweep reports** is where each class's fit lies in \((n,\Lambda)\). The maximum class is bounded from above in neither. The minimum class's full-network fit lies at the smallest \(n\) of the ladder, with a finite \(\Lambda\) of 23.11 (§4.2.2). This difference is reported and is read neither for nor against the conjecture. The minimum class is poorly fitted, at \(R^2=0.456\), and the finite \(\Lambda\) appears only in the full network: the literal listener, the read-out on which H1 is judged, leaves \(\Lambda\) flat over the searched range.
> - **One observation may bear on the conjecture.** Judged truth for a minimum adjective falls off toward the endpoint it shares with its antonym, which suggests that its cut does not sit at its own zero point (§5.1.5).
> - **What is suspended.** A conclusion is suspended until \(\varphi_L\) is unclamped, so that \(n\) can vary within the model, and until this difference can be viewed together with the relative class, which the present inventory does not model (§4.2.1).
>
> ### 5.3.2 Conjecture II: the alternative cut and the scale classes
>
> - **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, the form \([\theta_A,\theta_L]\) of a flipped *some*. The classes differ in where the cut lies: just above zero for the minimum class, in the interior for the relative class, probably as for *most*, and at one for the maximum class, where the form coincides with *all*. On the scale an antonym pair shares, the minimum adjective then has the form of a flipped *some* and its maximum antonym the form of *some*. The conjecture follows the comparison of §4.2 and is not tested by it. What §4.2 ran is the class-to-entry map (§4.2.1), which has no alternatives level: it is the case of the conjecture in which each class's cut rests on a lexical cut.
> - **The cut as a state.** The alternative cut \(\theta_A\) is a state settled within the trial. For a minimum adjective it lies at the zero end, with the lexical cut at the other: that is the point of the flip (§5.1.2), which the minimum class involves and the maximum class does not. The non-affirmable character of zero may be realized in that cut: a \(\theta_A\) that hovers near zero without resting on it. How \(\theta_A\) approaches zero may then differ from how it approaches one, because zero cannot be affirmed.
> - **What this connects.** §5.1 lists two candidates (§§5.1.4–5.1.5): that truth and falsity are not interchangeable, and that the two cuts are not mirror images. A cut that hovers has the first candidate's non-affirmability realized in the second candidate's cut.
> - **What is suspended.** Whether the two candidates are essentially the same solution is not decided here: the paper claims neither that they are one nor that they are distinct. That could be established only after the dynamics of the alternatives level are derived in full and compared with what Vickers (1989) proposes about affirmability.
> - **What it leaves open.** If the cut is such a state, it is unclear whether the lexical cuts \(-\theta_L\) and \(+\theta_L\) form a tight bound on \(\theta_A\), or whether \(\theta_A\) may cross them while it is being resolved. The proposal is that at high lexical strength a crossing of either cut is resisted, and that at low lexical strength it is possible. At the lower cut this is the design's refusal to readmit: the region below \(-\theta_L\), which the lexical level excludes, is not readmitted at the alternatives level. Neither half of the proposal is derived (§5.4, item 7).
>
> ### 5.3.3 Conjecture III: antonyms share a scale without partitioning it
>
> - **Conjecture III.** A minimum adjective and its maximum antonym occupy the same scale without partitioning it: a partition of the scale rests on an entry and its kernel, \(\{\chi,\ker\chi\}\) (§3.4), not on antonymy.[^totalpartial]
> - **What it denies.** In the present architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. That is a consequence of one \(\theta_L\) fixing both endpoints, not a property of antonymy (§5.1.3).
> - **What it follows.** Experiment 2's truth judgements leave some images judged neither (§4.2.1). The conjecture follows that observation and is not tested by it.
> - **What it does not depend on.** Whether two entries partition a scale needs only the scale as a set of degrees (§5.1.1). The conjecture is therefore independent of which identity of the scale is chosen.
> - **What remains.** Either candidate of §5.1 gives a pair that does not partition the scale. Which one does, and with what width, is not derived (§5.4, item 7).
>
> ### 5.3.4 Conjecture IV: the O corner
>
> - **The gap.** Of the four corners of the square of opposition, *all*, *some*, *no* and *not all*, the last, the O corner, is not lexicalized as one word, in the quantifiers or in the other categories that have such a square (Horn, 1972, as reported by Katzir & Singh, 2013 **[verify]**).
> - **What the corner is here.** *Not all* is the reflection of *some*, and the kernel of *all* (§5.1.3). *Some* is resolved as \([-\theta_L,\theta_A]\), with the lexical cut at the zero end and the alternative cut, inclusive, towards one. Its reflection is \([\theta_A,\theta_L]\): the lexical cut at the *all* end, and the alternative cut towards zero. That is the form of a minimum adjective (Conjecture II, §5.3.2). In the present architecture the two are equally representable (§5.1.3), so the gap is not produced by it.
> - **Conjecture IV.** *Some* and *not all* differ in what their literal readings require. *Some* admits *all* when \(\theta_A\) sits at \(+\theta_L\), and the cut can sit there. *Not all* admits *none* only when \(\theta_A\) sits at \(-\theta_L\). If the alternative cut hovers near zero without resting on it, as conjectured in §5.3.2, the literal reading of *some* can be settled and that of *not all* cannot. The conjecture is that an entry of the type of a quantifier requires a settled literal reading to be lexicalized, and that an adjective does not. A minimum adjective has the form of *not all*, and its cut hovers in the same way. Being an adjective, it is lexicalized all the same.
> - **Beside Horn's account.** For Horn the O corner need not be lexicalized because *some* implicates it. By the same reasoning *some* need not be lexicalized if the O corner is, and the tie is broken by counting negations: of two inventories that cover the same ground, the one with fewer negations is lexicalized (Katzir & Singh, 2013 **[verify]**). That takes as given which corners are the negative ones. On Conjecture IV the choice of *some* over the O corner would follow from the asymmetry between zero and one.
> - **What remains to be derived for it.**
>   - That \(\theta_A\) can rest at \(+\theta_L\) and cannot rest at \(-\theta_L\). This is the dynamics of the alternative cut, which are not derived (§5.4, item 7).
>   - Why an entry of the type of a quantifier requires a settled literal reading and an adjective does not. The architecture does not distinguish the two types: under Conjecture II a quantifier and an adjective take entries of one form on a scale. Conjecture I, on which predicates with unstable atomicity have weaker lexical strength (§5.3.1), may bear on the difference; the link is not derived.[^countmeasure]
>   - What it is for an entry to be lexicalized. In the present architecture the inventory is stipulated and the lexical level is clamped (§3.3), so nothing in it says which entries a lexicon holds. The conjecture needs an account of how an entry is acquired, in which a quantifier whose literal reading cannot be settled fails to be acquired.
>   - A criterion for which end of a scale is zero that does not rest on which items are lexicalized. §5.1.1 takes zero to be the absence of the substance the scale measures; what fixes the substance is not specified.
>   - Why the complex form *not all* is available while a single word is not.
>   - Whether the conjecture carries over to the connectives and the modal verbs, which have the same gap and are not scales of degrees in the architecture.
>
> ## 5.4 What remains to be derived
>
> - Let \(\varphi_a\) be the real-valued log-odds state of the alternatives level, and let \(\chi_D\) identify the domain selected by its sign. The following elements remain unspecified:
>   1. the reference point of the affine involution on the restricted domain;
>   2. the new form and Jacobian of \(g_L\);
>   3. whether the alternatives level carries exclusion as the lexical level does, that is, whether the exclusion-coding argument re-anchors at the new level;
>   4. the new error unit, variance, and proof that the composed maps remain affine and strictly concave;
>   5. the terminating prior. With one utility dimension, \(\mu_u\) is a single real value. If the exposure ensemble is one complementary pair, the lexical term cancels from the aggregate drive (§4.2.5), so a learned gain exists only if both \(\mu_u\) and the base world prior's projection on the one column are nonzero; a nonzero \(\mu_u\) is not enough;
>   6. what the one utility dimension does in a cascade: on which domain its single column is defined, and which contrast it carries once the oppositions are carried by the alternatives levels' log-odds units. One column separates one complementary pair on one domain (nb appdx. C §2); how one column serves several domains is not established;
>   7. the dynamics of the alternative cut \(\theta_A\), on which Conjecture II depends (§5.3.2):
>      - the term of the free energy that \(\theta_A\) enters, and what anchors it;
>      - where \(\theta_A\) is placed relative to \(\theta_L\), in either of the two placements of §5.2.5;
>      - whether its approach to zero differs from its approach to one;
>      - whether \(\pm\theta_L\) bound it: the proposal is that a crossing of either is resisted at high lexical strength and possible at low lexical strength;
>      - whether the utility level resists the solution in which \(\theta_A\) sits at \(-\theta_L\) and the resolved region is empty;
>      - whether the involution of item 1 plays a part in breaking the symmetry of the flip (§5.1.2);
>      - whether the derived dynamics are what Vickers (1989) proposes about affirmability, that is, whether §5.1's two candidates are essentially one solution; and
>   8. for Conjecture IV, the points listed with it (§5.3.4).
> - The alternatives level is therefore a specification with a proposed design, not an implemented result. No evaluation result depends on it.
>
> [^totalpartial]: Rotstein and Winter (2004, pp. 259, 265, 280) propose that a pair of a total and a partial adjective, such as *dry* and *wet*, is complementary only by default. The total adjective's standard is fixed at the lower bound of the partial adjective's scale, the partial adjective's standard can lie anywhere on that scale, and in some contexts an object is neither: a moist towel may be deemed neither wet nor dry. Kennedy and McNally (2005, p. 359) hold the opposite for such pairs: *the door is not open* entails *the door is closed*.
>
> [^supervaluation]: Supervaluation gives another. A vague predicate has a positive extension, a negative extension and a gap between them, and a statement is definitely true when it is true on every way of making the context fully precise (Chierchia, 2010, pp. 118–119). What is not false is then not thereby definitely true, and a case in the gap is neither. The two accounts treat negation differently. Under supervaluation negation is classical on each way of making the context precise, so a tautology is definitely true even where the predicate has no stable value. On Vickers's account negation turns an affirmative assertion into a refutative one (1989, p. 8), so the negation of what can be affirmed is not itself something that can be affirmed. No choice is made between the two here.
>
> [^localcomplexity]: (the text of §17.15.)
>
> [^countmeasure]: A precedent for a difference of this kind is Chierchia (2010). Counting requires a property with stable minimal entities, "the same ones in every precisification" (p. 122), and numerals presuppose such a property (p. 124). Measuring does not: with a property whose atoms are vaguely specified, "we don't know what to count, not even in principle (although we will of course be able to measure)" (p. 118). The comparison takes a quantifier to count atoms and an adjective to measure a degree, which is this paper's reading. Chierchia's claim concerns which nouns combine with numerals, not which quantifiers are lexicalized, and he does not discuss the O corner.

**§6.1.** The four bullets of §17.8 that interpret the comparison, unchanged, and its sixth bullet with
its pointers renumbered.

> ## 6.1 Interpretation of the scale-class comparison
>
> - **The maximum class.** Both read-outs reach \(R^2=0.993\), and every \(\Lambda\ge16\) reads 0.992 at every \(n\) (§4.2.2). The data are consistent with the hard entry of the \(\Lambda\to\infty\) limit. They put a lower bound on \(\Lambda\) and do not fix \(n\). The result does not independently show that the threshold is anchored at an endpoint: partition R1 gives the degree-zero image the endpoint's cell by stipulation (§4.2.1).
> - **The minimum class.** The misfit is concentrated under shapes. Under artefacts the full network reaches \(R^2=0.879\) and lies \(+0.03\) from the data in mean scale position. Under shapes it reaches 0.094 and lies \(+0.65\) above them (§4.2.4; nb appdx. F §6). Measured from the tempered control, the utility level's displacement is \(+0.58\) under shapes and \(+0.83\) under artefacts, where the data lie \(-0.08\) and \(+0.80\) (§4.2.5). Under artefacts the data therefore lie at the full network. Under shapes they lie near the tempered control, as if the utility level contributed nothing. The architecture has no means of making the utility level's contribution depend on the image type. The suspect is the elicited prior, the one input of the model that differs between the two conditions. Under shapes it is concentrated at degree zero, with 0.923 of its mass at position 1 against 0.461 under artefacts (nb appdx. F §4), and the data's own departure from their truth judgements is likewise smaller there, \(+0.30\) against \(+0.78\) (§4.2.6). The comparison holds no evidence that establishes the prior as the cause. It rests on one contrast between two conditions, and the image types may differ in ways the prior does not record.
> - **Semantic convention and scale structure.** Xiang et al. argue that Bayesian reasoning must be combined with semantic conventions about thresholds. In the architecture, the endpoint orientation they attribute to convention is not an addition: it is the scale structure, whose entries are anchored at the two ends of the closed scale as the Voronoi cells of the counts \(0\) and \(n\) (§§3.2–3.3, 4.2.1). \(\theta_L\) itself is not a convention; it is fixed by the atomicity \(n\). The models set their thresholds by different means, so no statistic of theirs is set beside these (§4.2.1). The broader value of the comparison is architectural: it locates what the scale structure reproduces without a threshold being inferred, the maximum class's profile, and what it does not, the minimum class and the relation between antonyms.
> - **What limits the inference.** \((n,\Lambda)\) are fitted per class and are the only fitted quantities in the paper. Every result is conditional on stipulations (a) to (c) and on partition R1 (§4.2.1). The fit is located to a band of 0.005 in \(R^2\), and only an interior coordinate is bounded on both sides by the data: of the four located coordinates of the full network, only the minimum class's \(\Lambda\) is interior, and its \(n\) lies at the ladder's end (§4.2.2). The minimum class's fit also depends on the grid half-width below \(Z=6\): 0.418 at \(Z=5\), and 0.456 to 0.460 from \(Z=6\) to 10 (§4.2.2).
> - **The asymmetry between antonyms.** With one \(\theta_L\) the architecture's flip is exact, and Experiment 2 contradicts the complementary truth regions it predicts (§4.2.1). §5.1 locates that asymmetry and lists two candidates for it, and §5.2 proposes one resolution.

**Task S5-36, restated.** It replaces §17.46's item list where the two differ.
1. *Headings.* "# 5. Discussion" becomes "# 5. Conjectures regarding an additional level". A rule and
   "# 6. Limitations and conclusion" are inserted before the present "## 5.3 Realizability, halting, and
   plausibility". "## 6.1 Interpretation of the scale-class comparison" opens Section 6. The headings
   "## 5.3 …" to "## 5.7 …" become "## 6.2 …" to "## 6.6 …". The rule before "# 6. Conclusion" is removed,
   and that heading becomes "## 6.7 Conclusion".
2. *Pointers in applied text into the old Section 5 and Section 6.*

| Site | Reads | Becomes |
|---|---|---|
| §0, item 3 | "(see §5.5)" | "(see §6.4)" |
| §1.2 | "(see §5.1, *Status of the present gain*; …)" | "(see §5.2.1; …)" |
| §3.2 | "an alternatives level that fixes them separately (§5.2)" | "(§5.2.5)" |
| §3.4 | "Under the alternatives level of §5.1" | "of §5.2.2" |
| §3.4 | "would remove the departure (§5.1)" | "(§5.2.4)" |
| §3.6 | "lateral access it does not have (§5.6)" | "(§6.5)" |
| §4.1.3 | "(§§3.2 and 5.6; …)" | "(§§3.2 and 6.5; …)" |
| §4.2.2 | "What this means for Conjecture I is not decided here (§5.2)" | "(§5.3.1)" |
| §4.2.6 | "is taken up as a conjecture in §5.2" | "is taken up in §5.1" |

3. *Pointers in what S5-30 writes into Section 4.* §4.2.0, *What H1 is conditional on*: "discussed in
   §5.2" becomes "discussed in §5.3.1", and "it is stated in §5.1" becomes "it is stated in §5.3.2".
   §4.2.1, *The class-to-entry map*: "is taken up in §5.1" becomes "is taken up in §5.3.2". §4.2.1, the
   Conjecture I clause: "(§5.2)" becomes "(§5.3.1)".
4. *R3-T7's two forward pointers.* §3.5's last bullet and the *m = 2* bullet of Limitations, now §6.5:
   "conjectured in §5.1" becomes "conjectured in §5.2.2".
5. *Word allocation table*, as in §17.46: one row, "Sections 5–6 | 2,810 words".

**Task sites after R2-129.** The identifiers stand.

| Task | Site |
|---|---|
| S5-3 | "verdict" in §§6.2 and 6.4 |
| S5-4 | "commitment 7" in §6.2 |
| S5-5, S5-6, S5-7, T5-5 | §6.5, *Numerical substrate* |
| R3-T7 | §6.5's *m = 2* bullet |
| T5-4, and §17.8's carried note | §6.6's last bullet |
| S5-8, S5-9, R3-T4, T6-1, T6-2, the §6 half of S4-e | §6.7 |

**What is applied with Section 5,** restating §17.26's list under the new numbers: S5-30 (Section 4),
with the pointers of item 3; S5-25 (the two marks on Kennedy and McNally); the reference-list entries
for Vickers (1989), Kennedy and McNally (2005), Rotstein and Winter (2004) and Chierchia (2010); the
notebook's prose (S5-32, S5-34). The eight citations of `[^localcomplexity]` and Katzir and Singh (2013)
still carry **[verify]**.

**Lengths.** Section 5 is about 6,500 words of outline in eighteen subsections, the longest about 700
with its footnote (§5.3.4). §6.1 is about 550.

**Status.** Section 5 and §6.1 are fully specified here. §§6.2–6.7 are not yet specified. Nothing is
applied.

### 17.49 §§6.2–6.7 aligned with Sections 1–5 (the user, 2026-10-01; not applied; awaits the user's word)

> I don't have anything in particular to change for 6.2-6.7, so let's just make sure they are aligned with the current sections1-5. That would be all.

**Ruling (R2-130).** §§6.2–6.7 are brought into line with Sections 1–5. Nothing else in them is changed.

**What "aligned" was checked against.** Each bullet of the present §§5.3–5.7 and of the Conclusion was read
against the applied text of Sections 0–4, against Section 5 as §17.48 specifies it, against the carried
tasks, and, where a bullet states a fact, against the notebook cell that prints or states it. A bullet
with no entry in the table below is unchanged, apart from pointers added.

**Every change, with its ground.**

| # | Where | What changes | Ground |
|---|---|---|---|
| 1 | §6.2, bullets 3 and 4 | The tolerance rule was called "locally readable by the slow unit", and the slow rule was said not to share the fast loop's locality problem. Both are now said of \(m=1\). At \(m=2\) the update is a sum no unit receives, so its magnitude is not locally readable either | §3.4; R3-T5's sweep (a claim that held only if the update were local at every \(m\)) |
| 2 | §6.2, bullet 6 | "The implicature verdict arrives early, whereas commitment 7 makes later inference increasingly expensive" names the criteria and the bound | S5-3, S5-4. "Commitment 7" was the notebook's preamble item 7, the critical-damping bound, which §3.4 states |
| 3 | §6.2, bullet 7 | "verdict" becomes "criteria whose outcome"; §4.1.6's two figures are quoted | S5-3 |
| 4 | §6.3 | Pointers only: \(\kappa(H)=\theta_u^2+2\) to nb appdx. G, Eq. (G1); the halting signal to §6.2 | — |
| 5 | §6.4, bullets 1 and 2 | "The normalized distribution \(q\) and the delta over \((\varphi_S,\varphi_u)\)" takes §3.6's names for the two read-outs. "The early verdict" becomes "where the criteria first hold" | §3.6; S5-3 |
| 6 | §6.5, *Numerical substrate*, bullet 1 | "moves its peak" becomes "re-projects the utility field and moves the settled mode" | R2-69 (peak → mode); §4.1.3 |
| 7 | §6.5, *Numerical substrate*, bullet 2 | "The position criteria and the conjunction therefore depend on \(Z\)" is restated with §4.1.0's and §4.1.5's findings. "Less sensitive because it evaluates profile shape" is replaced by §4.2.2's half-width figures; the reason is dropped, since no cell establishes it | S5-5, S5-6, the §6 half of S4-e |
| 8 | §6.5, *Numerical substrate*, bullet 3 | "A useful lower range near \(K=61\)–81" becomes what §4.1.0 and §4.1.3 report: one cell unresolved at \(K=101\); results track the fine grid to \(K=81\) and first differ at \(K=61\) | S5-7. Nb appdx. A states the \(K=81\) and \(K=61\) agreement counts |
| 9 | §6.5, *Numerical substrate*, bullets 4 to 6 | "the all-region's width" becomes "the width of the cell of *all*"; "granularity \(n\)" becomes "\(n\)", with §4.2.1's ladder limit as an instance; the cost formula gains its pointer, nb appdx. G, Eq. (G3) | §4.1.2's terms |
| 10 | §6.5, *Architectural limits*, bullet 1 | "Only local convergence to a stationary point is guaranteed for the reduced slow objective" is replaced by §3.0's statement: \(\mathcal F\) is not jointly concave, and reaching \(\theta_u^\ast\) is conditional on the learning protocol | §§3.0, 3.3; nbtc 3 §8.5. The outline nowhere establishes the replaced sentence |
| 11 | §6.5, *Architectural limits*, bullet 3 | "The relay restores local plasticity at the cost of an additional timescale" is replaced | R3-T2, verbatim |
| 12 | §6.5, *Architectural limits*, bullet 4 | The *m = 2* bullet gains R3-T7's forward pointer | R3-T7 |
| 13 | §6.5, *Architectural limits*, bullet 5 | "multidimensional semantics **and** sharp lexical boundaries" becomes "**with**". The notebook declares one corner, not two: the entry's boundary is sharp in the present architecture | nbtc 3 §9.3; §4.2.1 ("a finite \(\Lambda\) softens the penalty, not the boundary's location") |
| 14 | §6.5, *Architectural limits*, bullet 6 | The list of what is not learned gains \(\ell_0\) and the variances. Two sentences are added: the clamp keeps \(n\) from varying within the model, and the relative class is not modelled | §§3.1–3.3; T5-5; §4.2.1 |
| 15 | §6.5, *Open read-out question* | "unimodal" becomes "has a single local maximum", §3.6's wording | §3.6 |
| 16 | §6.6, bullet 1 | "Nonuniform exposure … should shift \(\theta_u^\ast\) and therefore change scalar interpretations" is weakened. See *The one change of substance* below | §§3.4, 4.1.3, 4.1.6, 4.2.5 |
| 17 | §6.6, bullet 2 | The override law gains its two conditions from §4.1.5 | §4.1.5 |
| 18 | §6.6, bullet 3 | The *most* prediction gains its pointer and its condition | §5.2.4 |
| 19 | §6.6, bullet 4 | "A prediction of H1" becomes Conjecture I, restated so that it does not expect both absolute classes to be hard | T5-4; §17.8's carried note; §5.3.1 |
| 20 | §6.6, new bullet 5 | Conjectures II to IV are not predictions of the present architecture | §§5.0, 5.4 |
| 21 | §6.7, item 1 | "creates the relay problem at \(m>1\)" is replaced. "One dimension per alternatives level" becomes "one opposition per level, with one utility dimension" | R3-T3; R3-9 (\(m=1\) for the whole architecture) |
| 22 | §6.7, item 2 | "In the present architecture" and two pointers are added | §0, answer 2; §3.4 |
| 23 | §6.7, item 3 | Leads with the mode position criterion; states the condition on \(Z\); "peak" and "all-cell" renamed; the sentence on strengthening follows §4.1.0 | T6-1, T6-2, the §6 half of S4-e |
| 24 | §6.7, item 4 | "At \(n=4\)" becomes "at every \(n\) of the ladder"; the two classes' fits are restated with §4.2.2's located fit; H1 of §4.2 is stated; one sentence on the antonym relation is added | S5-8; S5-9 (see *Two additions*) |
| 25 | §6.7, item 5 | R3-T4, in §17.11's wording, with its pointers and one sentence on the four conjectures | R3-T4; R2-128 |

**The one change of substance (row 16).** The present bullet predicts that non-uniform exposure changes
scalar interpretations. Section 4 says otherwise for every configuration it evaluates: the settled field
is at its large-gain limit (§§4.1.3, 4.2.5), and under \(\mathrm{Beta}(64,1)\) the criteria hold from
\(|\theta_u|\) near 2 to \(\theta_u^\ast\) (§4.1.6). A change in \(\theta_u^\ast\) inside that range changes no criterion. The
aligned bullet keeps the prediction about \(\theta_u^\ast\) and limits the prediction about
interpretation to the case in which exposure brings the gain down to where the criteria first hold.

**Two additions, each one sentence, which the user may strike.**
- §6.7, item 4: "The complementary truth regions the architecture predicts for a maximum adjective and
  its minimum antonym are contradicted by Experiment 2 (§4.2.1)." This answers S5-9. Item 5 names "the
  asymmetry between antonyms" as a motivation, and without this sentence the conclusion would not have
  said what that asymmetry is.
- §6.7, item 5: "Four conjectures are stated beside it, and none is tested (§5.0)." Section 5 is now named
  for them.

**The text.**

> ## 6.2 Realizability, halting, and plausibility
>
> - The halting issue concerns the slow plasticity rule across exposures, not the termination of one fast inference.
> - The slow objective flattens towards \(\theta_u^\ast\), so its flow approaches the asymptote without reaching it in finite time. Nothing in the objective supplies an earlier stopping event (§3.0; nbtc 3 §8.5).
> - The implementation halts when the update magnitude falls below a tolerance (nbtc 3 §8.5). At \(m=1\) this rule is locally readable where the gain is applied. At the \(m=2\) the architecture runs, the update is a sum that no unit receives (§3.4), so its magnitude is not locally readable either. In both cases the chosen tolerance is ad hoc. This paper therefore proposes tolerance-based halting as a direction rather than a commitment.
> - The fast loop's tolerance is keyed to the global spectral quantity \(\lambda_{\max}(H)\), which creates an unresolved locality problem. At \(m=1\) the slow rule \(|\Delta\theta_u|<\mathrm{tol}\) does not share that problem; at \(m=2\) it inherits the departure of §3.4.
> - Bogacz's setting has no analogous halting problem because parameters receive nonidentical observations and need not converge (cf. Bogacz, 2017, §2.4). Batching a uniform ensemble makes the present flow monotonic and creates the issue (§3.4; nbtc 3 §8.5).
> - The mode position criterion and both conjunctions first hold early and hold from there to \(\theta_u^\ast\) (§4.1.6), whereas the critical-damping bound tightens as \(\theta_u^2\) and makes each later inference more expensive (§3.4). This paper reports \(\theta_u^\ast\) because the asymptote is fixed by the configuration and carries no tolerance (§3.0), not because the dynamics reach it.
> - The empirical plausibility cost lies in the required timescale separation and the resulting integration steps: at \(\theta_u^\ast=1407.77\), a separation of \(7.9\times10^6\) and approximately \(3.98\times10^8\) steps for one inference (§4.1.6). An alternatives level (§5.2) would need either a reachable slow optimum or criteria whose outcome does not depend on an increasingly costly gain.
>
> ## 6.3 Cost in the dynamics
>
> - Neo-Gricean pragmatics, Relevance Theory, and RSA all assign a role to cost. The relevant question here is what cost could mean inside the architecture's dynamics.
> - The true cost is a functional of the completed trajectory. Given the start, dynamics, and stopping rule, an external analyst can compute it in advance, but the network contains no mechanism that computes or reads that cost while inference is running.
> - Making the present state depend on the completed trajectory would require an anticipated future state. The system contains no such anticipatory mechanism.
> - A cost term inserted into the dynamics is therefore a proxy rather than the true cost of the modified system, except at a fixed point satisfying \(C=\mathrm{cost}(\text{dynamics given }C)\).
> - Two proxy forms are available but unimplemented. A configuration-level proxy such as \(\kappa(H)=\theta_u^2+2\) (nb appdx. G, Eq. G1) is fixed before inference. A cross-trial proxy could feed the realized cost of completed inferences into the slow timescale, provided that a halting signal is available (§6.2).
> - Bounded optimality and resource-rational analysis optimize a computation against externally represented costs. They do not show that a running computation computes its own completed cost.
>
> ## 6.4 What the algorithm specifies
>
> - A computational goal does not settle which variables are represented or how they are read. The normalized read-out \(q\) over the world coordinate and the delta at the settled state \((\varphi_S^\ast,\varphi_u^\ast)\) concern different variables and impose different operations (§3.6).
> - A computational goal fixes the optimum but not the time required to approach it. The gap between where the criteria first hold and the costly asymptote is therefore algorithmic (§4.1.6).
> - A computational goal specifies no running computation and hence no stopping condition. Halting becomes a question only once an algorithm is supplied (§6.2).
> - Resource-rational analysis does not contradict this point. It incorporates the costs of a computation only by specifying a computation to be priced.
>
> ## 6.5 Limitations
>
> ### Numerical substrate
>
> - The grid truncates \(\zeta\in\mathbb R\) to \([-Z,Z]\). Because the basis \(B\) is orthonormalized under the grid's measure, changing \(Z\) re-projects the utility field and moves the settled mode. The dependence is not merely a clipped tail (§4.1.3; nb appdx. A).
> - Every criterion of §4.1 therefore depends on \(Z\). H1 holds over its whole domain at \(Z=6\). From \(Z=7\), H0 holds over most of the domain, and neither conjunction holds anywhere on the plane (§§4.1.0, 4.1.5). In the scale-class comparison, the maximum class reads 0.992 to 0.993 at every \(Z\) from 5 to 10, and the minimum class 0.418 at \(Z=5\), 0.456 at \(Z=6\) and 7, and 0.459 and 0.460 at \(Z=8\) and 10 (§4.2.2).
> - Refining \(K\) stabilizes the fields (§3.2), but cut-based criteria can change when a grid node crosses \(\theta_L\): at the default \(K=101\) one cell of the plane is not resolved, and from \(K=201\) it is (§4.1.0). Results track the fine grid down to \(K=81\) and first differ at \(K=61\). This does not establish a minimum node count, because node placement and field resolution have not been separated (§4.1.3; nb appdx. A).
> - Future work should separate node placement from resolution, express minimum resolution relative to \(n\) and the width of the cell of *all*, and use smooth statistics where possible.
> - A principled grid could make \((K,Z)\) a function of \(n\). This would replace two stipulated constants with a representational rule, but the present phase does not implement it. On the present grid, from \(n=2^8\) the threshold \(\theta_L\) is no longer below \(Z=6\) (§4.2.1).
> - The simulation cost of one integrated inference is
>   \[
>   O\!\left(Km\left[m+(\theta_u^2+2)\log(a/\mathrm{tol})\right]\right)
>   \]
>   (nb appdx. G, Eq. G3). This is the complexity of one implementation of the architecture, not a general complexity bound for the architecture itself.
>
> ### Architectural limits
>
> - At fixed \(\theta_u\) the state objective has a unique maximizer, and the fast subsystem converges to it (§3.4). \(\mathcal F\) is not jointly concave in \((\theta_u,\varphi_u)\). That learning reaches \(\theta_u^\ast\) is conditional on the start \(\theta_u(0)=0\), the exposure ensemble, the coupling condition and equilibration of the fast subsystem between updates; from other starts the flow need not reach it (§§3.0, 3.3; nb appdx. B).
> - The linear-Gaussian design makes the recurrent dynamics testable but also makes them an implementation claim rather than a computational necessity (§3.0).
> - At \(m=2\) the update of the one plastic parameter is not local, a departure from a forced commitment (§3.4); the relay tried as a repair does not remove it (nb appdx. B).
> - The choice \(m=2\) is motivated by independent tilt and width coordinates; its sufficiency is not established (§3.5); what becomes of the two coordinates in a cascade is conjectured in §5.2.2.
> - The architecture is not compatible with multidimensional semantics with sharp lexical boundaries in its current form (nbtc 3 §9.3).
> - The architecture does not learn \(\Lambda\), \(\theta_L\), \(B\), \(\mu_u\), \(\ell_0\), the variances, or the inventory (§§3.1–3.3). The lexical field is clamped, so \(n\) cannot vary within the model. The sweep of §4.2 stands in for that variation and is to be compared with a model in which \(n\) varies (§4.2.1).
> - The inventory has no context threshold, so the relative class is not modelled (§4.2.1).
>
> ### Open read-out question
>
> - It remains unclear whether a read-out is part of the system and must therefore satisfy locality.
> - Computing \(q\) requires a global sum. Finding the mode may require only neighbour comparisons when the field has a single local maximum, as it has in every configuration under *some* that the audit covered (§3.6; nb appdx. A), but it requires a grid-wide comparison when several local maxima exist.
> - A locally implemented mode read-out could assume a single local maximum and compare neighbouring state units. This reproduces the reported *some* results but is stipulated, requires new lateral access, and fails to guarantee the global mode for fields with several local maxima.
>
> ## 6.6 Predictions
>
> - Non-uniform exposure to scalar entries would move \(\theta_u^\ast\); how far is not tested (§3.4). In the configurations evaluated, the settled field lies at its large-gain limit (§§4.1.3, 4.2.5), and in the one configuration where it was measured the criteria hold from \(|\theta_u|\) near 2 to \(\theta_u^\ast\) (§4.1.6). A change of interpretation is therefore predicted only if exposure brings \(|\theta_u^\ast|\) down to where the criteria first hold. Whether any exposure does is not tested.
> - Predicate granularity should shift the lexical override threshold according to \(\Lambda_{\mathrm{crit}}\approx\alpha\log(2n)\). The law is derived with the utility level severed, for \(\mathrm{Beta}(\alpha,1)\) base world priors; with \(\theta_u^\ast\) re-learned, the measured slope is 36–45 percent higher (§4.1.5).
> - Scales with interior cuts should partition log-odds space approximately uniformly. *Most* at \(\zeta=0\) is the first test of the proposed balanced search. The prediction rests on the conditional complexity argument, which is not a derived bound (§5.2.4).
> - Under Conjecture I, predicates with unstable atomicity should require a finite \(\Lambda\), where predicates with stable atomicity place no upper bound on it (§5.3.1). The comparison of §4.2 does not test this, since no run varies a predicate's atomicity. What it reports is read neither for nor against the conjecture: the maximum class places no upper bound on \(\Lambda\), and the minimum class's full-network fit has a finite \(\Lambda\) (§4.2.2). This paper takes no position on the conjecture.
> - Conjectures II to IV concern an alternatives level that is not implemented. They are not predictions of the present architecture, and what each would predict depends on what remains to be derived (§5.4).
>
> ## 6.7 Conclusion
>
> 1. **Locality structures the architecture.** It motivates local error-driven inference. It exposes a departure at \(m>1\), where the update of the one plastic parameter is not local, which this paper states rather than repairs (§3.4). And it supports the proposal of one opposition per level, with one utility dimension, which would remove that departure (§5.2.4).
> 2. **Scalar resolution is jointly settled after the lexical entry is clamped.** In the present architecture, the situation and utility states reach one jointly determined optimum rather than forming a literal interpretation that is subsequently revised (§3.4). The model does not yet resolve how the lexical entry itself should be divided between semantics and pragmatics, because the entry is supplied rather than inferred (§3.3).
> 3. **Scalar implicature does not require explicit within-trial competition in this implementation.** At the stipulated half-width \(Z=6\), wherever the lexical entries hold against the base world prior, the settled belief under *some* has its mode outside the cell of *all* (§4.1.0). Under the delta-like base world prior, the literal listener's mode lies inside the cell and the settlement moves it out, and the normalized mass on the cell falls below one half (§4.1.4). The result is conditional on the truncation: from \(Z=7\) it fails over most of the domain (§4.1.0). The effect arises by amplifying the observed entry's projection under a gain learned from earlier exposure, and the objective contains no unobserved utterance (§§4.1.4, 5.2.1). Strengthening is not consistent. Where the network changes the position outcome that literal conditioning gives, the corresponding shift criterion holds (§4.1.5). But the utility level moves the settled mode downward only where the literal listener's mode lies above the node just below the cell of *all*, and upward where it lies below (§4.1.0), and the two read-outs part on shift under two of the five base world priors (§4.1.4).
> 4. **Complete-scale orientation is linked to the utility basis.** At every \(n\) of the ladder, the maximum and minimum entries have identical tilt and differ only in the sign of the even, width coordinate (§4.2.5). The literal listener moves toward the upper extreme relative to the elicited prior in both absolute classes and under both image types, as do the data and the full network (§4.2.0). The maximum class is consistent with a hard entry: both read-outs reach \(R^2=0.993\), and the data put only a lower bound on \(\Lambda\). The minimum class's full-network fit reaches 0.456, at the smallest \(n\) of the ladder and a finite \(\Lambda\) (§4.2.2). The complementary truth regions the architecture predicts for a maximum adjective and its minimum antonym are contradicted by Experiment 2 (§4.2.1). These results are conditional on the stipulations of §4.2.1.
> 5. **The proposed alternatives level is a next-step specification.** Four considerations motivate it, on grounds of unequal strength: locality, derived at \(m=1\); a conditional complexity saving; one resolution of the asymmetry between antonyms; and the conjecture that an explicit alternative could supply consistent shift (§§5.2.4–5.2.5). Four conjectures are stated beside it, and none is tested (§5.0). Its algebra and empirical consequences remain to be developed (§5.4).

**Outside §§6.2–6.7: three sites found while aligning.** Each is one phrase, and each is the user's to
approve.
- **S5-10** (carried). §0, item 3: "see §§3.5 and 4.2.4" becomes "see §§3.5 and 4.2.5", where the parity
  relation now sits.
- **S5-37, new.** §3.4's last sentence reads "One opposition per level, \(m=1\) at each, would remove the
  departure". R3-9 ruled that \(m=1\) is for the whole architecture, and §5.2.2 says "the utility level
  requires one dimension". "\(m=1\) at each" becomes "with one utility dimension, \(m=1\),". The notebook
  has the same phrase in Appendix B, *The departure, stated* ("one opposition per level, \(m=1\) at
  each"), and takes the same change, as prose, with S5-32.
- **S4-e, the thesis's half** (open since round S4). The thesis in §0 says implicature "can arise from that
  settlement" and does not name the truncation on which §4.1.0 makes the result conditional. Proposed, as
  the paragraph's last sentence: "The implicature result is conditional on the stipulated grid half-width
  (§4.1.0)." §6.7's item 3 states the condition whether or not the thesis does.

**One observation, nothing proposed.** The notebook's text cell 3, §8.5, says the stopping rule "reads the
size of the step the unit has just taken". At \(m=2\) Appendix B says no unit receives that update. The
outline's §6.2 now says so. Whether §8.5 should is a question for the notebook, and it is not touched
here.

**Tasks closed by this text, once applied:** S5-3 to S5-9, T5-2, T5-3, T5-4, T5-5, T6-1, T6-2, R3-T2, R3-T3,
R3-T4, R3-T5 (on §§6.2–6.7), R3-T7's second pointer, and the §6 half of S4-e. S5-10, S5-37 and the
thesis's half of S4-e close on the user's word. **Still open and outside this round's text:** S4-d, R2-90,
S5-15, S5-16, S5-17, and the **[verify]** marks on Katzir and Singh (2013), Qing and Franke (2014),
Pogodin et al. (2021) and the eight citations of `[^localcomplexity]`.

**Status of round S5.** Sections 5 and 6 are fully specified: Section 5 and §6.1 in §17.48, §§6.2–6.7
here, the headings and pointers in §17.48's restated S5-36, Section 4's changes in S5-30, the notebook's
prose in S5-32 and S5-34. Nothing is applied.

### 17.50 Applied: Section 4's changes and four reference-list entries (the user, 2026-10-01)

> apply the section 4 changes and reference-list entries first.

**Ruling (R2-131).** Applied to `integrated_outline.md` at commit e281ddc. Thirteen patterns, each counted
once in the file before any was written.

**Section 4, as applied.**

| Site | Change | Task |
|---|---|---|
| §4.1.3 | "(§§3.2 and 5.6; …)" → "(§§3.2 and 6.5; …)" | S5-36, the Section 4 row |
| §4.2.0 | the bullet *Conjectures I and II* → *What H1 is conditional on*, pointing to §5.3.1 and §5.3.2 | S5-30 |
| §4.2.1 | new bullet *The class-to-entry map*, after *Scope*; cites Kennedy & McNally (2005, p. 356) with no mark; points to §5.3.2 | S5-30, S5-25's third item |
| §4.2.1 | *Why \(n\) and \(\Lambda\) are swept*: "Conjecture I, that predicates with unstable atomicity (Chierchia, 2010) have weaker lexical strength (§5.3.1), is a claim about …" | S5-30, S5-34 |
| §4.2.1 | "(§§3.4, 5.1)" → "(§§3.4, 5.2.1)" | S5-36; see *Two pointers §17.48 missed* |
| §4.2.2 | "is not decided here (§5.2)" → "(§5.3.1)" | S5-36 |
| §4.2.3 | "**The class-to-entry map (Conjecture II).** … the entry Conjecture II assigns it" → "**The class-to-entry map.** The map is what the data also suggest: … the entry the map assigns it" | S5-30 |
| §4.2.6 | "Under Conjecture II, a minimum adjective's truth region" → "Under the class-to-entry map, …" | S5-30 |
| §4.2.6 | "is taken up as a conjecture in §5.2" → "is taken up in §5.1" | S5-30, renumbered by §17.48 |

**Reference list, as applied.** Four entries, each at its alphabetical place: Chierchia (2010), Kennedy and
McNally (2005), Rotstein and Winter (2004), Vickers (1989). The texts are those of §§17.44, 17.37, 17.38
and 17.7. Page ranges are written with a hyphen, as every other entry of the list writes them, where the
specifications had an en dash.

**One correction to S5-30.** It placed the bullet "The class-to-entry map (Conjecture II)" in §4.2.2. The
bullet is in §4.2.3, *Matches*, and was changed there.

**Two pointers §17.48's table missed.** Its search did not match a subsection number that follows a comma
or "and".
- §4.2.1, "The utility level carries exposure statistics across trials (§§3.4, 5.1)": the old §5.1's
  *Status of the present gain* is §5.2.1. Applied above.
- §1.7, "§§4.2 and 5.2 examine the issue without claiming a complete answer": the old §5.2's reading of
  the comparison is §6.1. It becomes "§§4.2 and 6.1". **Added to S5-36 as its tenth pointer; not applied.**

**What is transitional until Sections 5 and 6 are applied.**
- Section 4 now points to §5.1, §5.2.1, §5.3.1, §5.3.2 and §6.5, which the outline does not yet have under
  those numbers.
- Vickers (1989) and Rotstein and Winter (2004) are in the list and are cited only in Section 5's
  specified text.
- §4.2.3 says the map "is what the data also suggest". The notebook's appendix F §4 still says "the data
  show" until S5-32 is applied.

**Not applied, by the scope of the instruction.**
- S5-25's two marks outside Section 4: §2's row and §3.2's bullet still read "Kennedy and McNally (2005)
  [verify]", while the reference list now holds the verified entry.
- Sections 5 and 6 (§§17.48–17.49), S5-36's headings and its other pointers, S5-10, S5-37, the thesis's
  half of S4-e, and the notebook's prose (S5-32, S5-34).
- `agent/decisions.md` receives the round's decisions and dated findings when the round closes, as round
  S4's did.

### 17.51 Applied: S5-25, the two marks on Kennedy and McNally (the user, 2026-10-01)

> Update the setion 2 and 3.2 things.

**Ruling (R2-132).** S5-25 is applied to `integrated_outline.md` at commit 18a7bd0. Both patterns were counted
once before the edit.
- §2's row: "Kennedy and McNally (2005) [verify]; Kennedy (2007)" → "Kennedy and McNally (2005, pp. 351,
  354); Kennedy (2007)".
- §3.2's bullet on the complete scale: "Kennedy and McNally's (2005) [verify] typology" → "Kennedy and
  McNally's (2005, p. 354) typology".

The pages are those read in the user's copy (§17.37). No **[verify]** now stands beside this citation
anywhere in the outline, and S5-25 is closed. §17.50's list of what is not applied loses its first item.

### 17.52 Sections 5 and 6 applied, after a language pass (the user, 2026-10-01)

> now go ahead with the Section 5 and 6 text with its headings and remaining pointers.
> Remember to use academic English and complete grammatical sentences as exemplified by that in the literature folder.
> Keep language as concise and matter-of-fact as possible and avoid any redundancy.

**Ruling (R2-133).** The text of §17.48 (Section 5 and §6.1) and of §17.49 (§§6.2–6.7) is applied to
`integrated_outline.md`, with the headings, the remaining pointers and the word table of S5-36. Before it
is applied, the text is passed once for language, on the user's three criteria: academic English,
complete grammatical sentences, and no redundancy.

**How the scope was read.** "Remaining pointers" is S5-36's list: the seven pointers in Sections 0–3 that
§17.50 left unapplied, and R3-T7's two forward pointers. The three one-phrase sites of §17.49 (S5-10,
S5-37, the thesis's half of S4-e) and the notebook's prose (S5-32, S5-34) were named apart from this item
when the user was last asked, and are not applied.

**The language pass.** 49 edits, each listed below with the sentence as §17.48 or §17.49 has it and as it
is applied. No edit changes what a sentence claims. They are of four kinds.
- *Fragment* (19): a bullet or list item that was not a sentence is made one. The run-in labels, in bold
  or italics, are headings and stay (composition guide, Entry 6). The italic labels *Ground* and *How far
  it holds* are now followed by sentences.
- *Redundancy* (15): a statement made in full elsewhere in the section is cut or reduced to a pointer
  (Entries 3 and 9). The three that recur most were each kept in one place: no readmission below
  \(-\theta_L\) in §5.2.3; the bound \(\pm\theta_L\) on the alternative cut in §5.3.2; whether the two
  candidates are one solution in §5.3.2, with one pointer from §5.1.5.
- *Wording* (12): an imperative made a statement, a pronoun or demonstrative with more than one candidate
  antecedent replaced by its referent (Entry 4a), a sentence opened with "And" or "But" reworded, and
  "Section 4" written "§4" (Entry 9).
- *Notation* (3): \(R\) is defined where it is first used, in §5.1.1, and not again in §5.1.2. The measure
  of a truth region was written \(m\), which is the utility dimension everywhere else; it is \(r\).

Section 5 goes from 6,743 to 6,628 words of outline, and §§6.2–6.7 from 2,068 to 2,050. §6.1 is unchanged.

**Section 5.**

1. *§5.0; wording.*
   - Was: None is tested by the evaluations of Section 4.
   - Now: None is tested by the evaluations of §4.
2. *§5.1.1; notation.*
   - Was: The reflection \(R\) exchanges the two, so an asymmetry
   - Now: The reflection \(R\colon s\mapsto1-s\) exchanges the two, so an asymmetry
3. *§5.1.1; fragment.*
   - Was: As a set of degrees, they are the bijections. As an order without a direction, the monotone bijections, increasing or decreasing; for an interval these are also the homeomorphisms. As an order with a direction, the increasing ones. With a metric, the isometries.
   - Now: For a set of degrees the maps are the bijections; for an order without a direction, the monotone bijections, increasing or decreasing, which for an interval are also the homeomorphisms; for an order with a direction, the increasing bijections; and for a scale with a metric, the isometries.
4. *§5.1.2; notation.*
   - Was: On \([0,1]\) it is the reflection \(R\colon s\mapsto1-s\).
   - Now: On \([0,1]\) it is the reflection \(R\).
5. *§5.1.2; wording.*
   - Was: It is the only map that does, since
   - Now: Negation is the only map that does, since
6. *§5.1.3; redundancy.*
   - Was: That is a consequence of one \(\theta_L\) fixing both endpoints (§4.2.1), not a property of antonymy, and it is what Conjecture III denies (§5.3.3).
   - Now: The partition follows from the single \(\theta_L\) (§4.2.1), not from antonymy, and Conjecture III denies it (§5.3.3).
7. *§5.1.3; notation.*
   - Was: it sends a region of measure \(m\) to one of measure \(1-m\).
   - Now: it sends a region of measure \(r\) to one of measure \(1-r\).
8. *§5.1.5; redundancy.*
   - Was: **No position is taken** between the candidates, and none on whether they are essentially one solution. §5.2
   - Now: **No position is taken** between the candidates. §5.2
9. *§5.2.2; wording.*
   - Was: Replace the flat three-member inventory with a cascade of complementary pairs.
   - Now: The flat three-member inventory is replaced by a cascade of complementary pairs.
10. *§5.2.3; redundancy.*
   - Was: An alternative set has two members: a meaning \(u'\) of the utterance \(u\), and its negation \(\neg u'\), the alternative. The set is binary by construction. What varies
   - Now: By construction an alternative set has two members: a meaning \(u'\) of the utterance \(u\), and its negation \(\neg u'\), the alternative. What varies
11. *§5.2.3; wording.*
   - Was: *Mary came.* This is not a case of scalar resolution. It shows that a compound expression admits several solutions.
   - Now: *Mary came.* The example is not a case of scalar resolution; it shows that a compound expression admits several solutions.
12. *§5.2.3; wording.*
   - Was: The conjecture is that the utility level resists this outcome. It is to be verified when the dynamics of the alternatives level are derived (§5.4, item 7).
   - Now: The conjecture is that the utility level resists this outcome, to be verified when the dynamics of the alternatives level are derived (§5.4, item 7).
13. *§5.2.4; wording.*
   - Was: Four considerations motivate the design. They rest on grounds of unequal strength, and each is stated with its ground and with how far that ground can be relied on. Two are properties of the design and are stated here. Two are findings of the evaluation (§5.2.5).
   - Now: Four considerations motivate the design, on grounds of unequal strength. Each is stated with its ground and with how far that ground can be relied on. Two are properties of the design and are stated here; two are findings of the evaluation (§5.2.5).
14. *§5.2.4; redundancy.*
   - Was: **Locality.** *Ground: a derived result.* With one opposition per level, the utility level requires one dimension, and at \(m=1\) the plasticity rule is local (nb appdx. B).
   - Now: **Locality.** *Ground.* The result is derived: one opposition per level requires one utility dimension (§5.2.2), and at \(m=1\) the plasticity rule is local (nb appdx. B).
15. *§5.2.4; fragment.*
   - Was: *How far it holds:* the result is about the present learning rule at \(m=1\), for a fixed pair.
   - Now: *How far it holds.* The result concerns the present learning rule at \(m=1\), for a fixed pair.
16. *§5.2.4; fragment.*
   - Was: **Complexity.** *Ground: a conditional design argument.* It is the same problem as locality, seen from its other side.
   - Now: **Complexity.** *Ground.* The ground is a conditional design argument. Complexity is the same problem as locality, seen from its other side.
17. *§5.2.4; wording.*
   - Was: - Treat scalar resolution as a negative search over the scale.
   - Now: - Scalar resolution is treated as a negative search over the scale.
18. *§5.2.4; fragment.*
   - Was: *How far it holds:* this is not a derived bound or an empirical result.
   - Now: *How far it holds.* The argument is neither a derived bound nor an empirical result.
19. *§5.2.5; fragment.*
   - Was: **The asymmetry between antonyms.** *Ground: an observation and an argument.* Experiment 2's
   - Now: **The asymmetry between antonyms.** *Ground.* The ground is an observation and an argument. Experiment 2's
20. *§5.2.5; fragment.*
   - Was: *How far the ground holds:* the argument is exact.
   - Now: *How far the ground holds.* The argument is exact.
21. *§5.2.5; fragment.*
   - Was: **Consistent strengthening.** *Ground: an inference from measured floors.*
   - Now: **Consistent strengthening.** *Ground.* The ground is an inference from measured floors.
22. *§5.2.5; redundancy.*
   - Was: *How far it holds:* this is an inference from the measured floors, at \(Z=6\), and not a result from an implemented alternatives level.
   - Now: *How far it holds.* The inference is drawn at \(Z=6\), not from an implemented alternatives level.
23. *§5.2.6; fragment.*
   - Was: The proposal's answers:
   - Now: The proposal answers them as follows.
24. *§5.2.6; fragment.*
   - Was: *Cardinality.* Exactly two members: a meaning of the utterance and its negation. Two is both the minimum and the maximum.
   - Now: *Cardinality.* The set has exactly two members, a meaning of the utterance and its negation. Two is both the minimum and the maximum.
25. *§5.2.6; fragment.*
   - Was: *Every entry on the scale?* No. A level holds one pair, and
   - Now: *Every entry on the scale?* The set does not contain every entry: a level holds one pair, and
26. *§5.2.6; fragment.*
   - Was: *Selection.* By where negation cuts the domain on which the entry is true. The structure does not fix the cut. A lexicalized cut is readily obtained, and others only with effort.
   - Now: *Selection.* The alternative is selected by where negation cuts the domain on which the entry is true. The structure does not fix the cut: a lexicalized cut is readily obtained, and others only with effort (§5.2.3).
27. *§5.2.6; redundancy.*
   - Was: - *No readmission.* The solution that denies both exists here too: the cut sits at \(-\theta_L\). It is not a contradiction. The alternatives level cuts only within the domain the lexical level leaves open, and at high lexical strength, whatever the solution of \(\theta_A\), the region below \(-\theta_L\) is not readmitted. In Katzir's case the contradiction arises because denying *some but not all* reaches outside *some*, into what the utterance excludes. Here the denial stays inside the domain, and the outcome is a resolved region that is false everywhere on the scale. The conjecture is that the utility level resists that outcome. At low lexical strength the lexical exclusion is itself defeasible (§3.2), and the cut may still cross \(-\theta_L\).
   - Now: - *No readmission.* The solution that denies both exists here too, as the third solution of §5.2.3, and it is not a contradiction. In Katzir's case the contradiction arises because denying *some but not all* reaches outside *some*, into what the utterance excludes. Here, at high lexical strength, the denial stays inside the domain the lexical level leaves open. At low lexical strength the lexical exclusion is itself defeasible (§3.2), and the cut may still cross \(-\theta_L\).
28. *§5.3.1; redundancy.*
   - Was: **Conjecture I.** Conjecture I holds that predicates with unstable atomicity have weaker lexical strength.
   - Now: **Conjecture I.** Predicates with unstable atomicity have weaker lexical strength.
29. *§5.3.1; wording.*
   - Was: and until this difference can be viewed together with the relative class
   - Now: and until the difference between the classes can be viewed together with the relative class
30. *§5.3.2; redundancy.*
   - Was: §5.1 lists two candidates (§§5.1.4–5.1.5): that truth and falsity are not interchangeable, and that the two cuts are not mirror images. A cut that hovers has the first candidate's non-affirmability realized in the second candidate's cut.
   - Now: A cut that hovers has the non-affirmability of the first candidate (§5.1.4) realized in the cut of the second (§5.1.5).
31. *§5.3.2; redundancy.*
   - Was: Whether the two candidates are essentially the same solution is not decided here: the paper claims neither that they are one nor that they are distinct. That could be established only after
   - Now: This paper claims neither that the two candidates are essentially one solution nor that they are distinct. Which holds could be established only after
32. *§5.3.2; redundancy.*
   - Was: At the lower cut this is the design's refusal to readmit: the region below \(-\theta_L\), which the lexical level excludes, is not readmitted at the alternatives level. Neither half
   - Now: At the lower cut this is the design's refusal to readmit (§5.2.3). Neither half
33. *§5.3.3; redundancy.*
   - Was: **What it denies.** In the present architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. That is a consequence of one \(\theta_L\) fixing both endpoints, not a property of antonymy (§5.1.3).
   - Now: **What it denies.** In the present architecture an antonym pair partitions the scale, because one \(\theta_L\) fixes both endpoints (§5.1.3).
34. *§5.3.4; fragment.*
   - Was: - That \(\theta_A\) can rest at \(+\theta_L\) and cannot rest at \(-\theta_L\). This is the dynamics of the alternative cut, which are not derived (§5.4, item 7).
   - Now: - That \(\theta_A\) can rest at \(+\theta_L\) and cannot rest at \(-\theta_L\) belongs to the dynamics of the alternative cut, which are not derived (§5.4, item 7).
35. *§5.3.4; fragment.*
   - Was: - Why an entry of the type of a quantifier requires a settled literal reading and an adjective does not. The architecture
   - Now: - It is not derived why an entry of the type of a quantifier requires a settled literal reading and an adjective does not. The architecture
36. *§5.3.4; redundancy.*
   - Was: Conjecture I, on which predicates with unstable atomicity have weaker lexical strength (§5.3.1), may bear on the difference; the link is not derived.[^countmeasure]
   - Now: Conjecture I (§5.3.1) may bear on the difference; the link is not derived either.[^countmeasure]
37. *§5.3.4; fragment.*
   - Was: - What it is for an entry to be lexicalized. In the present architecture
   - Now: - What it is for an entry to be lexicalized is not specified. In the present architecture
38. *§5.3.4; fragment.*
   - Was: - A criterion for which end of a scale is zero that does not rest on which items are lexicalized. §5.1.1 takes zero
   - Now: - The conjecture needs a criterion for which end of a scale is zero that does not rest on which items are lexicalized. §5.1.1 takes zero
39. *§5.3.4; fragment.*
   - Was: - Why the complex form *not all* is available while a single word is not.
   - Now: - It is not explained why the complex form *not all* is available while a single word is not.
40. *§5.3.4; fragment.*
   - Was: - Whether the conjecture carries over to the connectives
   - Now: - It is open whether the conjecture carries over to the connectives
41. *§5.4, item 5; fragment.*
   - Was: 5. the terminating prior. With one utility dimension, \(\mu_u\) is a single real value. If the exposure ensemble is one complementary pair, the lexical term cancels from the aggregate drive (§4.2.5), so a learned gain exists only if both \(\mu_u\) and the base world prior's projection on the one column are nonzero; a nonzero \(\mu_u\) is not enough;
   - Now: 5. the terminating prior: with one utility dimension, \(\mu_u\) is a single real value, and if the exposure ensemble is one complementary pair, the lexical term cancels from the aggregate drive (§4.2.5), so that a learned gain exists only if both \(\mu_u\) and the base world prior's projection on the one column are nonzero;
42. *§5.4, item 6; redundancy.*
   - Was: log-odds units. One column separates one complementary pair on one domain (nb appdx. C §2); how one column serves several domains is not established;
   - Now: log-odds units, given that one column separates one complementary pair on one domain (nb appdx. C §2);
43. *§5.4, item 7; redundancy.*
   - Was: - whether \(\pm\theta_L\) bound it: the proposal is that a crossing of either is resisted at high lexical strength and possible at low lexical strength;
   - Now: - whether \(\pm\theta_L\) bound it (§5.3.2);
44. *§5.4, item 7; wording.*
   - Was: and the resolved region is empty;
   - Now: and the resolved region is empty (§5.2.3);
45. *[^supervaluation]; fragment.*
   - Was: [^supervaluation]: Supervaluation gives another.
   - Now: [^supervaluation]: Supervaluation gives another account.

**§§6.2–6.7.**

46. *§6.2; wording.*
   - Was: At the \(m=2\) the architecture runs, the update is a sum that no unit receives (§3.4), so its magnitude is not locally readable either.
   - Now: At \(m=2\), which the architecture runs, the update is a sum that no unit receives (§3.4), so its magnitude is not locally readable.
47. *§6.2; redundancy.*
   - Was: which creates an unresolved locality problem. At \(m=1\) the slow rule \(|\Delta\theta_u|<\mathrm{tol}\) does not share that problem; at \(m=2\) it inherits the departure of §3.4.
   - Now: which creates a separate and unresolved locality problem.
48. *§6.7, item 1; wording.*
   - Was: rather than repairs (§3.4). And it supports the proposal
   - Now: rather than repairs (§3.4). It also supports the proposal
49. *§6.7, item 3; wording.*
   - Was: (§4.1.5). But the utility level moves
   - Now: (§4.1.5). However, the utility level moves

**What the pass left alone, and why.**
- §5.0 states each conjecture in one sentence and §5.3 states it again with its grounds. The repetition
  is the structure the user took (R2-129).
- R3-T7's conjecture on tilt and width (§5.2.2) and R3-T2's and R3-T4's sentences (§§6.5, 6.7) are
  verbatim rulings.
- Constructions of the form "is … rather than …" in §§6.2–6.4 stand as they stood in the applied outline;
  R2-130 limited the changes there to alignment.
- The list of §5.4 stays a list of noun phrases after a lead sentence, which is grammatical as a list.

**One departure from a specified wording.** R3-T7's first forward pointer was specified as "What becomes
of the two coordinates at one dimension per level is conjectured in §5.1" (§17.9). "One dimension per
level" is the reading R3-9 rejected. §3.5's last bullet gains instead: "What becomes of the two
coordinates under one utility dimension is conjectured in §5.2.2."

**Applied to `integrated_outline.md`, at commit 70c030d.**

| Site | Change |
|---|---|
| Section 5 | "# 5. Discussion" and its seven subsections are replaced by "# 5. Conjectures regarding an additional level", §§5.0–5.4, with the four footnotes at the section's end |
| Section 6 | "# 6. Limitations and conclusion", §§6.1–6.7; the old "# 6. Conclusion" is "## 6.7 Conclusion" |
| Word table | the rows for Sections 5 and 6 become one row, "Sections 5–6", 2,810 words; the total stands |
| §0, item 3 | "(see §5.5)" → "(see §6.4)" |
| §1.2 | "(see §5.1, *Status of the present gain*; …)" → "(see §5.2.1; …)" |
| §1.7 | "§§4.2 and 5.2" → "§§4.2 and 6.1" |
| §3.3 | "an alternatives level that fixes them separately (§5.2)" → "(§5.2.5)". §17.48's table named this site §3.2; the sentence is in §3.3 |
| §3.4 | "Under the alternatives level of §5.1" → "of §5.2.2" |
| §3.4 | "would remove the departure (§5.1)" → "(§5.2.4)" |
| §3.5 | the last bullet gains R3-T7's pointer, as worded above |
| §3.6 | "lateral access it does not have (§5.6)" → "(§6.5)" |

Every pattern was counted once before the file was written. In the result each of the fourteen headings
occurs once, every footnote cited is defined and every footnote defined is cited (21), and every section
number cited in Sections 5 and 6 is a heading of the outline.

**Tasks closed.** S5-36, and the tasks that §§17.26, 17.48 and 17.49 list as covered by their text.

**Not applied.** S5-10 (§0, "§§3.5 and 4.2.4" → "§§3.5 and 4.2.5"); S5-37 (§3.4 and nb appdx. B, "\(m=1\) at
each"); the thesis's half of S4-e; the notebook's prose (S5-32, S5-34, and Chierchia (2010) in its
References cell). Until S5-32 is applied the notebook's appendix F §4 says "the data show" where §4.2.3
says "what the data also suggest".

**Still marked [verify] in the applied text.** Katzir and Singh (2013), twice in §5.3.4, and the eight
citations of `[^localcomplexity]`. None of the nine works is in the reference list, as `agent.md`
requires until each is checked against its source.

### 17.53 The four items left: three sites in the outline, and the notebook's prose (the user, 2026-10-01)

> Now apply the four items left. Remember that the notebook text needs to carry different information than the paper. The conjectures in the notebook should be pointers to the paper. The notebook focuses on implementation specifications and mathematical details that the paper leaves out.

**Rulings (R2-134).**
- The four items of §17.52's *Not applied* are applied: S5-10, S5-37, the thesis's half of S4-e, and the
  notebook's prose.
- **The notebook and the paper carry different information.** The notebook holds implementation
  specifications and the mathematical details the paper leaves out. A conjecture is stated in the paper;
  in the notebook it is a pointer to the paper.

**What the second ruling changes in S5-32 and S5-34.** Both were specified before it and kept a
statement of Conjecture I in appendix F §1.
- *S5-32* kept "Conjecture I's paragraph" and renamed §1 "Conjecture I and the class-to-entry map". The
  paragraph is now removed and §1 is "The class-to-entry map". What the paragraph said in the model's
  quantities (atomicity is \(n\), lexical strength is \(\Lambda\)) is an implementation fact and moves into
  the paragraph on why both are fitted. The appendix's title no longer says "two conjectures".
- *S5-32* gave the map's ground in the notebook ("A maximum-standard adjective is true of what has the
  maximal degree of its property …"). The ground is the paper's (§4.2.1, with its citation). The notebook
  states the stipulation and Eq. (F1) and points to §4.2.1.
- *S5-34* added "Atomicity here follows the definition by Chierchia (2010)" to the Conjecture I paragraph.
  With the paragraph gone, the citation goes where the notebook itself uses the notion: §2 says that
  for gradable adjectives \(n\) "is unstable". The References cell gains the entry, as specified.

**How the notebook points to the paper.** Inside a notebook cell "§2" means a section of that cell, so
every pointer to the paper names it: "the accompanying paper (§5.3.1)". Two cells already used that
phrase. Three other sites called the paper "the dissertation" or "the background outline", each in a
sentence that hands the alternatives level to the paper; they take the same phrase and a section
number. One of the three is a comment in Code Cell 2 (cell 7). No executable line changes.

**The outline, three sites.**
- *§0, item 3 (S5-10).* "(see §§3.5 and 4.2.4; nb appdx. C" becomes "(see §§3.5 and 4.2.5; nb appdx. C"
- *§0, Thesis (S4-e).* "The departure is stated, not repaired." becomes "The departure is stated, not repaired. The implicature result is conditional on the stipulated grid half-width (§4.1.0)."
- *§3.4 (S5-37).* "One opposition per level, \(m=1\) at each, would remove the departure (§5.2.4)." becomes "One opposition per level, with one utility dimension, \(m=1\), would remove the departure (§5.2.4)."

**The notebook, seventeen edits.** Each pattern was counted once in its cell before anything was written.

1. *ToC, Appendix F's row* (cell 0).
   - Was:

     > [**Appendix F.** Two conjectures about scale class, against Xiang et al. (2022)](#appf)

   - Now:

     > [**Appendix F.** The scale-class comparison with Xiang et al. (2022)](#appf)

2. *ToC, Appendix F §1's row* (cell 0).
   - Was:

     > [1. The two conjectures](#appf-1)

   - Now:

     > [1. The class-to-entry map](#appf-1)

3. *Text cell 4, the cost paragraph* (cell 6).
   - Was:

     > it is left where it
     > is posed, in the background outline, and not pursued in this notebook.

   - Now:

     > it is left where it
     > is posed, in the accompanying paper (§6.2), and not pursued in this notebook.

4. *Code Cell 2, one comment* (cell 7).
   - Was:

     > # is the complexity issue raised in the background outline about a hypothesized
     > # alternative representation level. That level is not implemented here, so this cell
     > # measures and does not argue; see the outline for the discussion.

   - Now:

     > # is the plausibility cost the accompanying paper raises about a proposed alternatives
     > # level (its Sec. 6.2). That level is not implemented here, so this cell measures and
     > # does not argue; see the paper for the discussion.

5. *Appendix A, on Eq. (A4)* (cell 14).
   - Was:

     > under the alternatives level which the accompanying paper proposes on the grounds of
     > the complexity it saves, each level

   - Now:

     > under the alternatives level which the accompanying paper proposes
     > (§5.2.2), each level

6. *Appendix B, the ensemble* (cell 16).
   - Was:

     > Under the alternatives level the dissertation proposes, each level holds

   - Now:

     > Under the alternatives level the accompanying paper proposes (§5.2.2), each level holds

7. *Appendix B, The departure, stated (S5-37)* (cell 16).
   - Was:

     > What would remove it is one opposition per level, $m=1$ at
     > each, which the accompanying paper proposes as its alternatives level; Appendix C

   - Now:

     > What would remove it is one opposition per level, with one
     > utility dimension, $m=1$, which the accompanying paper proposes as its alternatives level (§5.2.2);
     > Appendix C

8. *Appendix F, title* (cell 22).
   - Was:

     > Appendix F: two conjectures about scale class, against Xiang et al. (2022)

   - Now:

     > Appendix F: the scale-class comparison with Xiang et al. (2022)

9. *Appendix F, opening* (cell 22).
   - Was:

     > they do not. It states two conjectures, reports the comparison, and stops there. **Nothing below
     > says what any mismatch is due to**, and the appendix takes no position on either conjecture: it
     > neither adopts nor rejects them.

   - Now:

     > they do not. It states the class-to-entry map it runs, reports the comparison, and stops there.
     > **Nothing below says what any mismatch is due to.** The two conjectures behind the set-up are stated
     > in the accompanying paper (§§5.3.1–5.3.2) and not here, and this appendix neither adopts nor rejects
     > them.

10. *Appendix F, Why, and not merely that* (cell 22).
   - Was:

     > entry's endpoints. What Conjecture I is *about*, how stably a predicate fixes its resolution, is
     > therefore not a quantity of any single run.

   - Now:

     > entry's endpoints. How stably a predicate fixes its resolution, which is what Conjecture I concerns
     > (the accompanying paper, §5.3.1), is therefore not a quantity of any single run.

11. *Appendix F §1, heading and the two conjecture paragraphs (S5-32)* (cell 22).
   - Was:

     > </a>1. The two conjectures
     >
     > **Conjecture I. Scalar expressions with unstable atomicity are associated with weaker lexical
     > strength.** In the model's own quantities: atomicity is $n$, the count Eq. (A5) turns into a
     > threshold, and lexical strength is $\Lambda$, the scalar of $g_y(\varphi_L)$ that Text cell 3 §2 already
     > carries under that name. So Conjecture I makes $\Lambda$ a function of how stably the predicate fixes
     > $n$, a dependency between two quantities this phase fixes independently.
     >
     > **Conjecture II. Open-scale adjectives behave like *some*; complete-scale adjectives behave like
     > endpoint(s) + *some*.** In the model's own quantities, Conjecture II is a map from an adjective's
     > scale class onto an entry of Eq. (A1), read in that adjective's own orientation:
     >
     >

   - Now:

     > </a>1. The class-to-entry map
     >
     > **The map is stipulated.** Each scale class is given an entry of Eq. (A1), read in that adjective's
     > own orientation:
     >
     >

12. *Appendix F §1, after Eq. (F1) (S5-32)* (cell 22).
   - Was:

     > \tag{F1}$$
     >
     > **The endpoint orientation is the architecture's scale structure.**

   - Now:

     > \tag{F1}$$
     >
     > The ground of the stipulation is given in the accompanying paper (§4.2.1). The relative class's
     > entry is written for completeness and is not modelled (§2).
     >
     > **The endpoint orientation is the architecture's scale structure.**

13. *Appendix F §1, n and Λ are fitted here* (cell 22).
   - Was:

     > Nothing else in this notebook is fitted.
     > Conjecture I is a claim *about* $n$ and $\Lambda$, so a comparison that did not vary both could not bear
     > on it at all. Code Cell F therefore sweeps both,

   - Now:

     > Nothing else in this notebook is fitted.
     > Conjecture I (the accompanying paper, §5.3.1) is a claim about atomicity and lexical strength
     > together. In the model's quantities atomicity is $n$, the count Eq. (A5) turns into a threshold, and
     > lexical strength is $\Lambda$, the scalar of $g_y(\varphi_L)$ that Text cell 3 §2 carries under that
     > name, so a comparison that did not vary both could not bear on it. Code Cell F therefore sweeps both,

14. *Appendix F §2, n is swept, not set (S5-34)* (cell 22).
   - Was:

     > The five-point measurement does not fix
     > it, and for gradable adjectives it is unstable. Whether

   - Now:

     > The five-point measurement does not fix
     > it, and for gradable adjectives it is unstable, in the sense of Chierchia (2010) that the accompanying
     > paper follows (§5.3.1). Whether

15. *Appendix F §4 (S5-32)* (cell 22).
   - Was:

     > **The class-to-entry map of Eq. (F1) is the one the data show.** Each absolute class's measured
     > profile is the profile of the entry Conjecture II assigns it:

   - Now:

     > **The class-to-entry map of Eq. (F1) is what the data also suggest.** Each absolute class's measured
     > profile is the profile of the entry the map assigns it:

16. *Appendix F §6, last sentence* (cell 22).
   - Was:

     > what the dissertation makes of them is said there, and not in this appendix.

   - Now:

     > what the accompanying paper makes of them is said there
     > (§6.1), and not in this appendix.

17. *References (S5-34)* (cell 26).
   - Was:

     > pp. 39–103). Oxford University Press.
     >
     > Chierchia, G., Fox, D., & Spector, B. (2012).

   - Now:

     > pp. 39–103). Oxford University Press.
     >
     > Chierchia, G. (2010). Mass nouns, vagueness and semantic variation. *Synthese, 174*, 99–149.
     > https://doi.org/10.1007/s11229-009-9686-6
     >
     > Chierchia, G., Fox, D., & Spector, B. (2012).

**What the notebook keeps.** Eq. (F1), the paragraph on the endpoint orientation, §2's account of what
is instantiated, and every table and figure. No equation tag, anchor or cell is added or removed.

**Procedure.** Checkpoint: the tree was clean at 360b35a. The edits are made on a scratch copy of
`main.ipynb`, the copy is run once with `runnb.py` from the repository root, its outputs are compared
with the stored ones, and it then replaces the original.

**Applied.**
- *The outline*, commit 007b52e: the three sites above.
- *The notebook*, commit 69c05d8. The scratch copy ran once from the repository root: `RUNNER OK`, 0 error
  outputs, 8 figures, 907 s. Of 1,975 lines of printed output, 1,967 are identical to the stored run and
  the other 8 begin with `cost:` (wall clock). The 8 figures are byte-equal. 91 links of the table of
  contents resolve, the 66 equation tags are the same set, and no citation of an equation dangles. In
  Code Cell 2 three lines differ, all comments.
- *`agent/composition guide.md`* gains Entry 10, the second ruling in the user's words, with its line in
  the pass checklist. *`agent/agent.md`* §1's row for Appendix F is brought up to date.

**Closed.** S5-10, S5-32, S5-34, S5-37 and the thesis's half of S4-e. Every task of round S5 that had a
specified text is applied. Open and outside the round's text: S4-d, R2-90, S5-15, S5-16, S5-17, and the
**[verify]** marks on Katzir and Singh (2013), Qing and Franke (2014) and the eight citations of
`[^localcomplexity]`. `agent/decisions.md` receives the round's decisions and findings when the user
closes the round.

**One observation, nothing proposed.** §0, item 3 reads "nb appdx. C, hereafter nb appdx. C, §8". The
declaration should name the file ("main.ipynb appendix C, hereafter nb appdx. C"). It is left as it is.

### 17.54 The indicative word allocation, reviewed and re-derived (the user, 2026-10-01)

> Meanwhile, can you review the indicative word allocation and update it?

**Ruling (R2-135).** The table at the head of `integrated_outline.md` is reviewed and updated. This is the
re-derivation Q10 deferred to the end of revision 2.

**What the review found.**
1. *The targets predate revision 2.* 4,235 words for the opening and background is
   `background_sections.md`'s target, and 1,530, 2,470, 2,460 and 350 are `sections_3-6.md`'s. None was
   changed in revision 2, while every section was.
2. *The outline is now 2.8 times the total it allocates.* Its own text, headings and footnotes included
   and the reference list excluded, is 30,751 words against a total of 11,045.
3. *The parts did not grow alike.* Sections 0–2 hold 8,861 words against a target of 4,235 (2.1 times);
   Section 3, 4,759 against 1,530 (3.1); Section 4, 7,907 against 2,470 (3.2); Sections 5–6, 9,224 against
   2,810 (3.3). The old division therefore gives the background 38 per cent of the paper, where it is 29
   per cent of the outline.
4. *The rows no longer match the sections.* Section 0 had no row of its own, and Sections 5 and 6 were
   merged into one row at R2-127 because their division was not yet known.
5. *No limit is on record.* R8 of `revisions.md` has the background state only its own length and assume
   no combined count, and the totals were built from what the sections had to carry. The paper's total
   length is the user's to set.

**The table, re-derived.** One row per section. *Outline now* is measured. *Share* is each section's part
of the outline. *Target* applies the share to the previous total, the only total on record.

| Part | Outline now | Share | Target at the previous total | Previous target |
|---|---:|---:|---:|---:|
| Section 0. Introduction | 817 | 2.7% | 290 | with Sections 1–2 |
| Section 1. Scalar resolution and the limits of the existing division | 5,234 | 17.0% | 1,880 | with Section 2 |
| Section 2. Predictive coding under the free-energy principle | 2,810 | 9.1% | 1,010 | 4,235 for Sections 0–2 |
| Section 3. Proposed architecture | 4,759 | 15.5% | 1,710 | 1,530 |
| Section 4. Evaluation | 7,907 | 25.7% | 2,840 | 2,470 |
| Section 5. Conjectures regarding an additional level | 6,622 | 21.5% | 2,380 | with Section 6 |
| Section 6. Limitations and conclusion | 2,602 | 8.5% | 935 | 2,810 for Sections 5–6 |
| **Total** | **30,751** | **100%** | **11,045** | **11,045** |

The outline's table carries the first four columns. The last is kept here. Applied at commit 363ac60.

**How the words were counted.** Whitespace-separated tokens of each section of `integrated_outline.md`
as it stands after commit 007b52e, from the section's heading to the next, with subheadings, footnotes,
inline mathematics and pointers. Footnotes are 1,603 of the 30,751. An outline bullet is not a
paragraph of the paper, and a pointer or a formula counts as words here, so the figures show what each
section carries and are not a forecast of the paper's length.

**What the re-derivation does and does not decide.**
- It decides the division: each section's target is its share of the outline. Against the previous
  division, Sections 0–2 go from 4,235 to 3,180, Section 3 from 1,530 to 1,710, Section 4 from 2,470 to
  2,840, and Sections 5–6 from 2,810 to 3,315.
- It does not decide the total. At 11,045 words the paper would be 36 per cent of the outline's length.
  Either the total is raised or the outline's content is cut or moved to the appendices, and that is the
  user's decision (Q111).
- A share follows length, and length is not weight. Section 4's bullets are dense with figures that the
  paper would set in tables, and Section 5 states at length what Section 0 calls conjectures. A division
  by judgement would differ from this one.

**Question (Q111).** What total should the allocation be derived for: the previous 11,045, a limit the
programme sets, or the length the outline's content needs?

### 17.55 The allocation at 20,000 words; the appendix declaration in §0 (the user, 2026-10-01)

> fix the appendix C declaration.  Let's be realistic: its unlikely that we can fit all these content into a 10000ish words paper. So let's aim at 20000 words for now. Can you redo the table?

**Rulings (R2-136).**
- **Q111, for now.** The allocation is derived for a total of 20,000 words. The user's "for now" is kept:
  the total is a working aim and can be revised.
- **The declaration.** §0, item 3 read "nb appdx. C, hereafter nb appdx. C, §8". It is the outline's first
  pointer to a notebook appendix, so it declares the acronym with the file's name, as Entry 9 of the
  composition guide requires: "main.ipynb appendix C, hereafter nb appdx. C, §8".

**The table.** Each section's share of the outline, applied to 20,000 and rounded to ten. The division is
§17.54's; only the total changes.

| Part | Outline now | Share | Target | At 11,045 (§17.54) |
|---|---:|---:|---:|---:|
| Section 0. Introduction | 817 | 2.7% | 530 | 290 |
| Section 1. Scalar resolution and the limits of the existing division | 5,234 | 17.0% | 3,400 | 1,880 |
| Section 2. Predictive coding under the free-energy principle | 2,810 | 9.1% | 1,830 | 1,010 |
| Section 3. Proposed architecture | 4,759 | 15.5% | 3,100 | 1,710 |
| Section 4. Evaluation | 7,907 | 25.7% | 5,140 | 2,840 |
| Section 5. Conjectures regarding an additional level | 6,622 | 21.5% | 4,310 | 2,380 |
| Section 6. Limitations and conclusion | 2,602 | 8.5% | 1,690 | 935 |
| **Total** | **30,751** | **100%** | **20,000** | **11,045** |

The outline's table carries the first four columns. The counts were taken again after the declaration
was corrected and are unchanged.

**What the total implies.** 20,000 words is 65 per cent of the outline's present length. The outline's
words are not the paper's (§17.54, *How the words were counted*), so the figure is a guide to how far
each section has to be condensed in drafting and not a measured shortfall. §17.54's caution stands: a
share follows length, and a division by judgement would differ.

**Applied** to `integrated_outline.md` at commit 968452f. The user's instruction came with the word
to apply, so this record follows the edit.

### 17.56 The citations marked [verify], checked (the user, 2026-10-01)

> now verify the citations that need to be verified. If you need anything to be downloaded, tell me.

**Ruling (R2-137).** Every citation that carries **[verify]** in `integrated_outline.md` is checked. A work
whose record and whose attributed claim are both confirmed loses its mark and enters the reference list
(§1.6). The others keep the mark, and what each still needs is listed.

**The count.** 61 marks on 56 works. None of the 56 is held in `agent/literature/`, and none was in the
reference list. 33 marks on 31 works are removed. 28 marks on 25 works stand.

**The standard applied.**
- *Record.* Authors, year, title, venue, volume, issue and pages are taken from the registration record of
  the work's DOI (Crossref), and where that record lacks a field, from the publisher's own page as a search
  returns it. No field is written from memory.
- *Claim.* The sentence that cites the work is compared with the work's own text: its abstract as an index
  holds it (Crossref, OpenAlex, Europe PMC, Semantic Scholar), or its full text where that was open to
  read. A publisher's blurb, a review and an encyclopedia entry are not the work's text and were not used.
- A work whose record is confirmed and whose text could not be read keeps its mark.
- Several publishers' pages refuse automated reading (ScienceDirect, PhilPapers, APA PsycNet, MIT Press,
  Springer for closed chapters). Their bot checks were not worked around.

**Verified: mark removed, entry added (31 works). Applied at commit de3cffa.**

| Work | Record | What the outline cites it for | Read |
|---|---|---|---|
| Bargmann & Marder (2013) | *Nature Methods, 10*(6), 483–490 | a wiring diagram underdetermines the computation | abstract: "what information is needed beyond connectivity diagrams" |
| Bergen et al. (2016) | *Semantics and Pragmatics, 9*(20) | embedded implicature needs lexical uncertainty | abstract |
| Bévalot & Meyniel (2024) | *Communications Psychology, 2*, 111 | explicit priors are weighted less and enter different computations | abstract: the weight of priors "markedly smaller for explicit priors"; "different computations" |
| Bowers & Davis (2012) | *Psychological Bulletin, 138*(3), 389–414 | the flexibility of Bayesian models | abstract |
| Breheny et al. (2018) | *Natural Language Semantics, 26*(2), 85–110 | the symmetry problem forces a restriction | abstract |
| Champollion et al. (2019) | *Semantics and Linguistic Theory, 29*, 238–257 | RSA over exhaustified meanings | abstract |
| Degen & Tanenhaus (2015) | *Cognitive Science, 39*(4), 667–710 | numerals compete with *some* | abstract |
| Fleming & Daw (2017) | *Psychological Review, 124*(1), 91–114 | confidence as a second-order read-out | abstract |
| Fox & Katzir (2011) | *Natural Language Semantics, 19*(1), 87–107 | symmetry; contextual restriction of alternatives | abstract |
| Franke & Bergen (2020) | *Language, 96*(2), e77–e96 | grammatical readings as the hypothesis space of a probabilistic choice | abstract |
| Frémaux & Gerstner (2016) | *Frontiers in Neural Circuits, 9*, 85 | three-factor rules | abstract |
| Friston et al. (2010) | *Biological Cybernetics, 102*(3), 227–260 | the extension to action | abstract |
| Hertwig et al. (2004) | *Psychological Science, 15*(8), 534–539 | description against experience | abstract |
| Huang & Snedeker (2009) | *Cognitive Psychology, 58*(3), 376–415 | visual-world eye-tracking | abstract |
| Jones & Love (2011) | *Behavioral and Brain Sciences, 34*(4), 169–188 | the flexibility of Bayesian models | abstract |
| Katzir & Singh (2013) | *Linguistics and Philosophy, 36*(1), 1–29 | Horn's gap at the O corner; the tie broken by counting negations | the authors' manuscript of 24 April 2013, §§1–1.2 (pp. 1–6 of the manuscript, not the journal's pagination) |
| Knill & Pouget (2004) | *Trends in Neurosciences, 27*(12), 712–719 | the Bayesian brain hypothesis | abstract |
| Kwisthout & van Rooij (2020) | *Computational Brain & Behavior, 3*(2), 174–188 | tractability depends on the model's structure and the number of hypotheses | the open text, *Tractability results*, read through a fetching tool that returns quotations |
| Lauritzen & Spiegelhalter (1988) | *Journal of the Royal Statistical Society B, 50*(2), 157–194 | local structure makes exact inference efficient | summary |
| Litwin & Miłkowski (2020) | *Cognitive Science, 44*(7), e12867 | unconstrained precision | the open text, §3.2: precision as "a free variable that can be adjusted to fit every explanation" |
| Nieuwland et al. (2010) | *Journal of Memory and Language, 63*(3), 324–346 | event-related potentials | abstract |
| Pitt & Myung (2002) | *Trends in Cognitive Sciences, 6*(10), 421–425 | a good fit is not by itself evidence | abstract |
| Quine (1951) | *The Philosophical Review, 60*(1), 20–43 | underdetermination | §6, in an online transcription of the article |
| Roberts & Pashler (2000) | *Psychological Review, 107*(2), 358–367 | a good fit is not by itself evidence | abstract |
| Sassoon (2010) | *Synthese, 174*(1), 151–180 | measurement scales | abstract |
| Shapson-Coe et al. (2024) | *Science, 384*(6696), eadk4858 | a cubic millimetre of human temporal cortex | abstract |
| Thakur et al. (2021) | *Scientific Reports, 11*, 16932 | implicit and explicit priors are implemented differently | abstract |
| I. van Rooij (2008) | *Cognitive Science, 32*(6), 939–984 | cognitive models must be tractable | abstract |
| R. van Rooij (2011) | *Journal of Semantics, 28*(3), 335–358 | measurement scales | abstract |
| van Tiel et al. (2016) | *Journal of Semantics, 33*(1), 137–175 | implicature rates differ across scales; boundedness and semantic distance | abstract |
| Wu et al. (2009) | *PNAS, 106*(15), 6088–6093 | probabilities weighted differently when described and when experienced | abstract |

**Three findings. Each needs the user's ruling, and each mark stands until then.**
1. **Franke et al. (2016) does not say what §§1.3 and 2.5 cite it for.** The outline has "an elicited prior
   varies with the method that elicits it (Franke et al., 2016)". The paper compares three measures (slider
   ratings, a give-a-number task, a choice between two intervals) and concludes the reverse: "The data and
   model presented here suggest that mean slider ratings are consistent with other measures of subjective
   belief, namely from give-a-number and paired comparison tasks" (p. 6 of the authors' copy). It models
   each task's responses as generated from one latent belief through a link function of that task, and
   reports two places where the model misfits. The record is confirmed: *Proceedings of the 38th Annual
   Conference of the Cognitive Science Society*, pp. 2669–2674. Options: (a) drop the citation in both
   places, leaving §1.3's own measurement to carry the claim; (b) cite it for what it does say, for
   example "Franke et al. (2016) relate three elicitation tasks to one latent belief through a link
   function for each task".
2. **Spohn (1988) does not use the name "ranking functions".** The 1988 chapter is "Ordinal conditional
   functions: A dynamic theory of epistemic states". Proposed for §1.4: "Spohn's (1988) ordinal conditional
   functions". The chapter itself was not read.
3. **Bruineberg et al. (2022) is cited for a different criticism.** §2.3 cites it, with Colombo and Wright
   (2021) and Gershman (2019), for "whether the principle is falsifiable or a modelling framework". Its
   abstract criticizes one construct: it separates Markov blankets as "an epistemic tool for Bayesian
   inference" from their "novel metaphysical use in the free energy framework". That bears on the second
   half of the outline's phrase and not on falsifiability. Options: keep it for "a modelling framework"
   only, or name its criticism.

**Record confirmed, text not read (22 works). Each keeps its mark.**

| Work | Record | What has to be read |
|---|---|---|
| Amari (2016) | *Information geometry and its applications*, Springer | that the Gaussian family under the Fisher metric has constant negative curvature |
| Amari & Nagaoka (2000) | *Methods of information geometry*, AMS and Oxford University Press | the same |
| Anderson (1978) | *Psychological Review, 85*(4), 249–277 | the mimicry of representation and process |
| Berwick & Weinberg (1984) | *The grammatical basis of linguistic performance*, MIT Press | Subjacency's functional source in the parser |
| Bott & Noveck (2004) | *Journal of Memory and Language, 51*(3), 437–457 | response times; a measured processing cost |
| Chomsky (2008) | "On phases", in Freidin, Otero & Zubizarreta (Eds.), MIT Press; the registration record gives pp. 132–166, the usual citation 133–166 | the Phase Impenetrability Condition from minimal computation; binary Merge |
| Doya et al. (2007) | *Bayesian brain*, MIT Press; the registration record gives 2006 | the hypothesis as stated in §2.1 |
| Duhem (1954) | *The aim and structure of physical theory* (P. P. Wiener, Trans.), Princeton University Press | underdetermination; the crucial experiment |
| Fodor (1983) | *The modularity of mind*, MIT Press | encapsulation and speed |
| Gershman (2019) | *Neurons, Behavior, Data analysis, and Theory, 2*(3) | the abstract does not state the criticism §2.3 cites |
| Hirschberg (1985) | doctoral dissertation, University of Pennsylvania (MS-CIS-85-56) | any partially ordered set can license a scalar implicature |
| Krantz et al. (1971) | *Foundations of measurement* (Vol. 1), Academic Press | measurement types |
| Kratzer (1981) | in Eikmeyer & Rieser (Eds.), *Words, worlds, and contexts*, de Gruyter; pages not in the record | the ordering source |
| Lakatos (1970) | in Lakatos & Musgrave (Eds.), *Criticism and the growth of knowledge*, Cambridge University Press, pp. 91–196 | the protective belt and the hard core |
| Lassiter (2017) | *Graded modality*, Oxford University Press | that the context is taken to be a measure. The outline's "Lassiter, 2017" is not Lassiter and Goodman (2017), which is in the list |
| Pearl (1988) | *Probabilistic reasoning in intelligent systems*, Morgan Kaufmann | message passing between neighbours |
| Popper (1959) | *The logic of scientific discovery*, Hutchinson | falsifiability |
| Rizzi (1990) | *Relativized minimality*, MIT Press | locality as a bound on a dependency's reach |
| Simon (1962) | *Proceedings of the American Philosophical Society, 106*(6), 467–482 | near decomposability |
| Stalnaker (1978) | in Cole (Ed.), *Syntax and semantics 9: Pragmatics*, pp. 315–332 | the context set |
| Tomlinson et al. (2013) | *Journal of Memory and Language, 69*(1), 18–35 | mouse-tracking |
| Yalcin (2012) | in Aloni et al. (Eds.), *Logic, language and meaning* (LNCS 7218), Springer, pp. 12–21 | the context as a measure |

Spohn (1988) is confirmed as a record too: in Harper and Skyrms (Eds.), *Causation in decision, belief
change, and statistics*, Vol. 2, Kluwer, pp. 105–134.

**Changes beside the marks.**
- *Two authors named van Rooij.* APA 7 gives the initials in the text when two first authors share a
  surname: "R. van Rooij (2011)" in §1.7 and "I. van Rooij, 2008" in the footnote of §5.2.4.
- *Two entries of the list were out of order*, both put there in this round: Kennedy and McNally (2005)
  stood before Kennedy (2007), and Rotstein and Winter (2004) before Rooth (1985). Both are moved.

**Files.** The fetching tool kept a copy of two open PDFs it was pointed at, the authors' copies of Katzir
and Singh (2013) and of Franke et al. (2016). They are in the session's own cache, outside the repository,
and nothing was added to `agent/literature/`. No other file was fetched.

### 17.57 The sources of §1.4, read in the user's copies (the user, 2026-10-01)

> I cannot obtain Stalnaker. But beside that, all literature for section 1.4 are added to the folder. Verify them.

**Ruling (R2-138).** The five files added to `agent/literature/` are read against the sentences of §1.4 that
cite them. Two citations are verified and applied (commit 2c3f423). Two files are not the works the
outline names, and one chapter does not carry the claim it is cited for; those three wait for the user
(Q112, Q113). Stalnaker (1978) keeps its mark.

**What each file is.**

| File | The work it holds | Pages |
|---|---|---|
| `Kratzer_1981.pdf` | Kratzer, "The notional category of modality", in Eikmeyer & Rieser (Eds.), *Words, worlds, and contexts* | 38–74, the whole chapter |
| `Spohn_1988.pdf` | Harper & Skyrms (Eds.), *Causation in decision, belief change, and statistics*, Vol. 2, the whole volume | Spohn's chapter is pp. 105–134 |
| `Yalcin_2012_VIBayesianExpressivism.pdf` | Yalcin, "Bayesian expressivism", *Proceedings of the Aristotelian Society, 112*(2). **Not** "Context probabilism" (LNCS 7218, pp. 12–21), the work §17.56 took the outline's "Yalcin, 2012" to be | 123–160 |
| `Lassiter_2017.pdf` | Lassiter, *Graded modality*, chapter 4, "Epistemic adjectives: *likely* and *probable*" | 80–122 |
| `Rizzi_1990.pdf` | Rizzi, "Relativized minimality effects", in Baltin & Collins (Eds.), *The handbook of contemporary syntactic theory* (2001). **Not** the 1990 monograph | 89–110 |

Each record is confirmed against the DOI's registration, as in §17.56.

**Verified and applied.**
- **Kratzer (1981).** A second conversational background "induces an ordering on the set of accessible
  worlds, thereby functioning as ordering source", and a set of propositions can induce an ordering "on the
  set of all possible worlds" (p. 47). The modal relations defined on a modal base and an ordering source
  follow (pp. 47–48). No probability is assigned. The outline's "an ordering of worlds that assigns no
  probabilities … as with Kratzer's (1981) ordering source" stands and gains its pages.
- **Spohn (1988).** Definition 4 (p. 115) makes an ordinal conditional function "a function from W into the
  class of ordinals", and Spohn adds: "an OCF is not only an ordering, but a grading of disbelief in
  possible worlds". The chapter sets it against probability (pp. 105–106, 116). The word "ranking" does not
  occur in the chapter; the volume has it only in other chapters. The outline's "ranking functions"
  becomes "ordinal conditional functions", the chapter's own term (finding 2 of §17.56).
- The sentence now reads: "as with Kratzer's (1981, pp. 47–48) ordering source or Spohn's (1988, p. 115)
  ordinal conditional functions". Both entries are in the reference list.

**Read, and waiting for the user.**
1. **Yalcin (2012), as supplied, carries the claim, and more exactly than the outline states it.** His §IV
   is headed "Context probabilism": "conversational states admit of probabilistic structural character … I
   call this further commitment context probabilism. It is the view that the common ground admits of
   probabilistic landscaping" (p. 135). The elementary picture has the common ground "modelled merely as a
   set of propositions" (p. 131). His model represents a conversational state by sets of probability
   spaces, each with a domain of worlds, an algebra and a measure, and he calls it "a fairly conservative
   extension of the Stalnakerian picture" (pp. 135–137). The outline says such treatments "take the context
   to be a measure rather than a set". In Yalcin's model the set stays, as the domain, and structure is
   added to it.
2. **Lassiter (2017), chapter 4, does not concern the context.** It argues that the scales of *likely* and
   *probable* are fully closed ratio scales and therefore equivalent to a finitely additive probability
   measure over propositions (pp. 86–87, 121). "Common ground" and "information state" do not occur in the
   chapter. It supports a claim about the scale of two adjectives, not the claim it is cited for.
3. **Rizzi, as supplied, carries the claim in its first paragraph.** "[T]he core of syntactic processes is
   inherently local, in that such processes are bound to apply within limited structural domains. The
   search for the relevant locality principles is one of the central topics of generative grammar" (p. 89).
   That is the 2001 chapter, which presents the principle "as in Rizzi (1990)". The 1990 monograph was not
   read.

**Questions.**
- **Q112.** For the sentence of §1.4 on context and measure, the agent proposes: "probabilistic treatments
  of context add probabilistic structure to the common ground: Yalcin (2012, pp. 131, 135–136) represents a
  conversational state by sets of probability spaces, where the elementary picture has a set of
  propositions." Lassiter (2017) is dropped from the sentence. The reference entry would be Yalcin, S.
  (2012). Bayesian expressivism. *Proceedings of the Aristotelian Society, 112*(2), 123–160. Approve, or
  reword?
- **Q113.** Footnote `[^local]` cites "Rizzi, 1990". Cite the chapter that was read, "(e.g. Rizzi, 2001,
  p. 89)", or supply the 1990 monograph?

**Status.** 26 marks stand, on 23 works. Stalnaker (1978) is among them: the user cannot obtain it. Its
record is confirmed (§17.56) and its text is unread. Yalcin (2012) reports the view in passing: "we could
follow Stalnaker (1978) and say that the characteristic effect of successful assertion is to update the
common ground by adding to it a proposition" (p. 131). That is a report of the paper and not the paper.

### 17.58 Q112 and Q113 approved; Stalnaker's mark suspended (the user, 2026-10-01)

> all approved. Suspend Stalnaker's [verify]. I will try to find it later.

**Rulings (R2-139).**
- **Q112, approved.** §1.4's sentence becomes: "probabilistic treatments of context add probabilistic
  structure to the common ground: Yalcin (2012, pp. 131, 135–136) represents a conversational state by sets
  of probability spaces, where the elementary picture has a set of propositions." Lassiter (2017) is no
  longer cited there or anywhere in the outline; Lassiter and Goodman (2017) is a different work and
  stays.
- **Q113, approved.** Footnote `[^local]` cites "(e.g. Rizzi, 2001, p. 89)".
- **Stalnaker (1978).** Its mark stays where it is, suspended: the user will look for the paper later. No
  secondary citation is substituted.

**Applied** at commit fe62a2f, each pattern counted once and read back. Two entries enter the
reference list: Rizzi (2001), in Baltin and Collins (Eds.), *The handbook of contemporary syntactic
theory*, pp. 89–110; and Yalcin (2012), "Bayesian expressivism", *Proceedings of the Aristotelian Society,
112*(2), 123–160.

**Status of the marks.** 23 stand, on 20 works. One is suspended (Stalnaker, 1978). Two wait for a ruling
(findings 1 and 3 of §17.56: Franke et al., 2016, twice; Bruineberg et al., 2022). The other 17 works wait
for their texts: Amari (2016); Amari and Nagaoka (2000); Anderson (1978); Berwick and Weinberg (1984);
Bott and Noveck (2004), twice; Chomsky (2008); Doya et al. (2007); Duhem (1954), twice; Fodor (1983);
Gershman (2019); Hirschberg (1985); Krantz et al. (1971); Lakatos (1970); Pearl (1988); Popper (1959);
Simon (1962); Tomlinson et al. (2013).

### 17.59 Franke et al. (2016) dropped (the user, 2026-10-01)

> drop Franke. Can you say more about what is involved for the decision on Bruineberg? Also, list the exact names of the literature so that I can find the copy you have in mind.

**Ruling (R2-140).** Franke et al. (2016) is dropped from both places (finding 1 of §17.56). Applied at
commit 247d784.
- *§1.3.* "(cf. Franke et al., 2016 [verify]; §2.5)" becomes "(see §2.5)". The sentence rests on the
  computation the bullet reports.
- *§2.5.* "and an elicited prior varies with the method that elicits it (Franke et al., 2016 [verify])"
  becomes "and the prior elicited for one set of items varies with the task that elicits it (§1.3)". With
  the citation gone the clause had no ground in §2.5; its ground is §1.3's computation, which covers one
  set of 90 items, and the clause now says so. **This wording is the agent's and is the user's to change.**
  The alternative is to delete the clause.

**Bruineberg et al. (2022)** is explained to the user and not yet ruled (finding 3 of §17.56). The exact
records of the works still to be read were given to the user in the same reply; they are those of §17.56.

**Status of the marks.** 21 stand, on 19 works: Stalnaker (1978), suspended; Bruineberg et al. (2022),
awaiting a ruling; 17 works awaiting their texts.

### 17.60 Bruineberg dropped; Bott and Noveck, and Hirschberg, read (the user, 2026-10-01)

> drop Bruineberg then. I added Bott and Hirschbeg but I can't find Krantz DH.

**Rulings (R2-141).** Applied at commit 14efbb9.
- **Bruineberg et al. (2022)** is dropped from §2.3 (finding 3 of §17.56). The first criticism is now
  cited to Colombo and Wright (2021) and Gershman (2019), the latter still marked.
- **Bott and Noveck (2004)**, read in `Bott&Noveck_2004.pdf` (pp. 437–457). The study uses a sentence
  verification task with reaction times. Its abstract: participants "are less accurate and take
  significantly longer to answer correctly when instructions call for a *Some but not all* interpretation",
  and "the inference adds extra processing time" (p. 444). Both of the outline's uses stand: "response
  times" in §2.5 and "the processing cost measured for scalar implicature" in §1.6. Both marks removed.
- **Hirschberg (1985)**, read in `hirschberg85.pdf`, the ProQuest reproduction of the dissertation (236
  pages of file; a scan without a text layer, read as page images). Title page: Julia Bell Hirschberg, *A
  theory of scalar implicature*, a dissertation in Computer and Information Science, University of
  Pennsylvania, 1985. §5.3, "Ranking utterances via posets", runs from p. 121 to p. 132. On p. 125: "the
  relations that support scalar implicature … turn out to be just the class of PARTIALLY ORDERED SETS, or
  POSETS", and in footnote 124, "any poset — in an appropriate context (See Section 6.3.2.3.) — can
  support scalar implicature". §1.7's row reads "Any partially ordered set can license a scalar
  inference"; it gains the page. Her qualification, "in an appropriate context", is not in the row; "can"
  covers it, and the row is left as worded.
- **Krantz et al. (1971).** The user cannot find it. Its mark stands; nothing is substituted. The row it
  sits in, *a measurement scale (ordinal, interval, ratio)*, also cites Sassoon (2010) and R. van Rooij
  (2011), both verified. Options put to the user: suspend the mark as with Stalnaker (1978); drop the
  citation and let the other two carry the row; or cite it at second hand, since Sassoon's abstract names
  it as the source of "measurement theory's four-way typology of measures" (Q114).

**Status of the marks.** 17 stand, on 16 works: Stalnaker (1978), suspended; Krantz et al. (1971), Q114;
and 14 works awaiting their texts: Amari (2016); Amari and Nagaoka (2000); Anderson (1978); Berwick and
Weinberg (1984); Chomsky (2008); Doya et al. (2007); Duhem (1954), twice; Fodor (1983); Gershman (2019);
Lakatos (1970); Pearl (1988); Popper (1959); Simon (1962); Tomlinson et al. (2013).

### 17.61 Krantz dropped; four sources of §2.5 read; Duhem cannot be found (the user, 2026-10-01)

> drop Krantz(1971) then. For the section 2.5 citations, I can't find Duhem.

**Rulings (R2-142).** Applied at commit 3835a5a.
- **Q114.** Krantz et al. (1971) is dropped from §1.7's row, which keeps Sassoon (2010) and R. van Rooij
  (2011).
- Four files added for §2.5 are read, and their citations verified.

| File | The work | Passage | The outline now cites |
|---|---|---|---|
| `Tomlinson&Bailey&Bott_2013.pdf` | Tomlinson, Bailey & Bott (2013), *Journal of Memory and Language, 69*(1), 18–35 | abstract: "We used a novel mouse-tracking technique in a sentence verification paradigm" | Tomlinson et al., 2013 |
| `AndersonJR_1978.pdf` | Anderson (1978), *Psychological Review, 85*(4), 249–277 | p. 263: "one must test a representation-process pair", and given any such pair others can be constructed that mimic it; the abstract: "wide classes of different representations … can be made to yield identical behavioral predictions" | Anderson, 1978, p. 263 |
| `The Logic of Scientific Discovery_….pdf` | Popper, *The logic of scientific discovery*, Routledge Classics, 2002; first English edition Hutchinson, 1959 | §6, p. 18: "not the *verifiability* but the *falsifiability* of a system is to be taken as a criterion of demarcation" | Popper, 1959/2002, p. 18 |
| `Lakatos_1970.pdf` | Lakatos (1970), read in a reprint of Sections 1 to 3 in an anthology, pp. 170–196 of that book; its note gives the original's pages as 91–92, 94–125, 127–138, 189–195 | p. 191 of the reprint, under "Negative heuristic: the 'hard core' of the programme": auxiliary hypotheses "form a protective belt around this core" | Lakatos (1970), no page |

- *Popper.* The file is the 2002 edition, so the citation takes APA's form for a republished work, as the
  outline already does for Bacon (1620/1902), and the page is that edition's.
- *Lakatos.* The scan has no text layer and every other page is stored upside down; it was read as page
  images. The anthology is not named on the pages read, so the reference entry is the 1970 chapter, whose
  record is confirmed (pp. 91–196), and no page is cited. The passage lies in the part the reprint's note
  assigns to pp. 127–138 of the original.

**Duhem (1954).** The user cannot find it. Two marks stand in §2.5.
1. "the underdetermination of theory by evidence (Duhem, 1954; Quine, 1951)". Quine (1951) is verified and
   carries the claim alone.
2. "the idea of a crucial experiment (Bacon, 1620/1902, Book II, aphorism 36), which Duhem (1954) rejects".
   Popper's copy reports this: "Duhem denies (Engl. transl. p. 188) the possibility of crucial
   experiments, because he thinks of them as verifications" (1959/2002, p. 58, a note to §19).

**Question (Q115).** For Duhem: (a) suspend both marks, as with Stalnaker (1978); (b) drop the first
citation and give the second at second hand, "which Duhem rejects (1954, p. 188, as cited in Popper,
1959/2002, p. 58)"; or (c) drop both and cite Popper for the report. The agent recommends (b).

**Status of the marks.** 12 stand, on 11 works: Stalnaker (1978), suspended; Duhem (1954), twice, Q115;
Gershman (2019), Amari and Nagaoka (2000), Amari (2016) and Doya et al. (2007) in §§2.1–2.3; and the five
of the locality footnote, Berwick and Weinberg (1984), Chomsky (2008), Fodor (1983), Simon (1962) and
Pearl (1988).

### 17.62 The sources of the footnote of §5.2.4, read in the user's copies (the user, 2026-10-02)

> All literature needed for the 5.2.4 footnote are now added.

**Ruling (R2-143).** The five files are read against `[^localcomplexity]`. Applied at commit 6f3834b.
The footnote now carries no mark.

| File | The work it holds | Passage | The footnote now cites |
|---|---|---|---|
| `Chomsky_2008_foundIssuesInLing.pdf` | the whole volume, Freidin, Otero & Zubizarreta (Eds.), *Foundational issues in linguistic theory* (MIT Press, 2008); "On phases" is chapter 6, pp. 133–166 | p. 143: "For minimal computation, as soon as the information is transferred it will be forgotten, not accessed in subsequent stages of derivation: the computation will not have to look back at earlier phases … we try to formulate a phase-impenetrability condition PIC". p. 138: "arguably restriction of computational resources limits *n* for Merge to two, as Luigi Rizzi suggests" | Chomsky (2008, pp. 138, 143) |
| `Fodor_1983.pdf` | *The modularity of mind*, Part III, "Input systems as modules", pp. 47–101 | p. 70: "speed is purchased for input systems by permitting them to ignore lots of the facts"; p. 80: "what encapsulation buys is speed" | Fodor, 1983, p. 70 |
| `SimonHA_1962_ArchitectureOfComplexity.pdf` | the article, *Proceedings of the American Philosophical Society, 106*(6), 467–482 (JSTOR copy) | p. 474: "in a nearly decomposable system, the short-run behavior of each of the component subsystems is approximately independent of the short-run behavior of the other components" | Simon, 1962, p. 474 |
| `PearlJ_1988_Chap4.pdf` | *Probabilistic reasoning in intelligent systems*, chapter 4, "Belief updating by network propagation", from p. 143 | p. 145: each node has "a separate processor, which … manages the communication links to and from neighboring … variables"; p. 146: the paradigm "automatically exploits the independencies embodied in the network … to gain a substantial reduction in complexity" | Pearl, 1988, pp. 145–146 |
| `Berwick&Weinberg_1984.pdf` | **not the book**: N. V. Smith's review of it, *Journal of Linguistics, 22*(1), 222–229 (1986) | p. 224: "they follow Marcus in claiming that subjacency follows from the structure of PARSIFAL"; p. 225: "Subjacency follows from the structure of the parser in virtue of the limitation of left context of two nodes" | Berwick & Weinberg, 1984, as reported by Smith, 1986, pp. 224–225 |

**Three points on what was applied.**
1. *Berwick and Weinberg (1984)* is cited at second hand, in the form the outline already uses in §5.3.4
   ("Horn, 1972, as reported by Katzir & Singh, 2013"). The reference list takes Smith (1986), the work
   that was read, and not the book. The review also records an objection: the parser's bound of two nodes
   of left context is "at least in part, an ad hoc stipulation", so that the direction of the explanation
   is open to doubt (p. 225). The footnote says the book gives Subjacency a functional source in the
   parser, which the review confirms it does; it does not say the derivation succeeds. **If the user
   supplies the book, the citation becomes direct.**
2. *Chomsky on binary Merge.* The footnote said he "attributes binary Merge to a restriction of
   computational resources". His sentence is hedged and credits Rizzi. It now reads "takes binary Merge to
   follow, arguably, from a restriction of computational resources".
3. *Chomsky's pages.* The chapter runs from p. 133 to p. 166 in the volume, as it is usually cited. The
   DOI's registration record gives 132, which is the chapter's title leaf.

**Records.** Fodor (1983), Pearl (1988), Chomsky (2008) and Smith (1986) are confirmed against their DOI
registrations (§17.56). Simon (1962) has no DOI; its record is taken from the JSTOR cover page of the
user's copy.

**Status of the marks.** 7 stand, on 6 works: Stalnaker (1978), suspended; Duhem (1954), twice, Q115;
Gershman (2019), Amari and Nagaoka (2000), Amari (2016) and Doya et al. (2007), awaiting their texts.

### 17.63 The sources of §§2.1–2.3, read in the user's copies (the user, 2026-10-02)

> I couldn't find Doya et al. but I added a book called Neural Coding by Richmonda which hopefully might have cited Doya et al. Besides that, all literature for 2.1-2.3 are added.

**Ruling (R2-144).** Applied at commit 3836c6e.

| File | The work it holds | Passage | The outline now cites |
|---|---|---|---|
| `2000_Amari&Nagaoka_MethodsOfInformationGeometry.pdf` | Amari & Nagaoka, *Methods of information geometry*, translated by D. Harada, Translations of Mathematical Monographs 191, American Mathematical Society and Oxford University Press, 2000; originally published in Japanese by Iwanami Shoten, 1993. A scan of the whole book as two-page spreads, read as images | Preface, p. vii: the set of normal distributions "may be viewed as a 2-dimensional space (manifold) which has (μ, σ) as a coordinate system … when S is a family of normal distributions, it is a space of constant negative curvature" | Amari & Nagaoka, 1993/2000, p. vii |
| `Amari_2016_InfoGeometry.pdf` | Amari, *Information geometry and its applications*, Springer, 2016 | Preface, p. vi: the manifold of Gaussian distributions "is a manifold of constant curvature, which is no different from the famous Poincaré half-plane"; p. 67: a location-scale model "has a constant negative curvature" | Amari, 2016, p. vi |
| `Gershman_2019.pdf` | Gershman (2019), the arXiv copy of the article (version 5, 2 October 2019), 10 pages | pp. 1–2: the principle's generality "raises a concern: what exactly does FEP predict, and what does it not predict?", because "the assumptions underlying applications of FEP are malleable"; and the argument "that FEP is not a theory at all, in the sense that a theory constitutes a set of falsifiable claims about empirical phenomena" | Gershman, 2019 |
| `Richmonda_2022_NeuralCoding.pdf` | **not a book by that name**: Jaeger & Jung (Eds.), *Encyclopedia of computational neuroscience*, 2nd ed., Springer, 2022, the whole work, 3,703 pages of file | four entries list Doya et al. (2007) in their references; two cite it in their text | see below |

- *Gershman.* The file's text layer is damaged (capitals are replaced by other characters); the wording
  above is restored from it and the sense is not in doubt. The copy is the arXiv version, whose pages need
  not match the journal's, so no page is cited. The journal record is confirmed (§17.56).
- *Amari and Nagaoka.* The book is a translation, so it is cited in APA's form for one, 1993/2000, as the
  outline cites Popper (1959/2002).
- *Both Amari books* say "constant (negative) curvature"; "a hyperbolic plane", the outline's gloss, is
  Amari's "Poincaré half-plane" (2016, p. vi).

**Doya et al. (2007).** The user cannot find the book. The encyclopedia confirms its record (Doya, Ishii,
Pouget & Rao, Eds., 2007, MIT Press) and reports it twice in running text.
- Wimmer, "Adaptation in sensory cortices, models of" (pp. 161–165), p. 163: adaptation "has also been
  linked to Bayesian inference, tackling questions such as how to optimally combine sensory observations
  with prior knowledge about the stimulus distribution (Doya et al. 2007)".
- An entry ending on p. 1041: "Bayesian inference is a major topic in contemporary computational
  neuroscience (Doya et al. 2007)".

The first matches the outline's sentence, "the brain represents uncertainty and combines a prior with a
likelihood". The citation is therefore given at second hand, in the form the outline already uses:
"Doya et al., 2007, as reported by Wimmer, 2022, p. 163". The reference list takes Wimmer (2022), the
entry that was read. **The alternative is to drop Doya et al.**: Knill and Pouget (2004) and Friston (2010)
carry the sentence without it, and the list would not need an encyclopedia entry on adaptation. This is
the user's to choose (Q116).

**Status of the marks.** 3 stand, on 2 works: Stalnaker (1978), suspended; Duhem (1954), twice, Q115. Every
other citation of the outline is either verified against its own text or given at second hand with the
reporting work named.

### 17.64 Stalnaker found; a paper on Duhem checked (the user, 2026-10-02)

> I found a paper that might cite Duhem for both. Check this out.
> Also, Stalnaker is now found and added.

(The first line came with an uploaded file, `BF00413423.pdf`.)

**Ruling (R2-145).**

**Stalnaker, verified and applied** (commit 1e0dcd7). The file `Stalnaker_1987_Assertions.pdf` holds
"Assertion" as reprinted in Stalnaker, *Context and content: Essays on intentionality in speech and
thought* (Oxford University Press, 1999), chapter 4, pp. 78–95. On p. 84: presuppositions "are what is
taken by the speaker to be the COMMON GROUND of the participants in the conversation", and "the more
fundamental way of representing the speaker's presuppositions is not as a set of propositions, but rather
as a set of possible worlds … This set, which I will call the CONTEXT SET, is the set of possible worlds
recognized by the speaker to be the 'live options' relevant to the conversation. A proposition is
presupposed if and only if it is true in all of these possible worlds." §1.4's sentence stands. It now
cites "Stalnaker (1978/1999, p. 84)", the form for a republished work, and the reference list takes the
1999 chapter with the original year. The suspension of R2-139 is lifted.

**The paper on Duhem, read and not applied.** The upload is Maiocchi, R. (1990), "Pierre Duhem's *The aim
and structure of physical theory*: A book against conventionalism", *Synthese, 83*(3), 385–400 (record
confirmed against the DOI's registration).
1. *The crucial experiment.* The paper reports Duhem's rejection in one sentence: "His analysis of the
   impossibility of crucial experiments is famous" (p. 392). It supports §2.5's second citation, "which
   Duhem (1954) rejects". It gives no page of Duhem for it.
2. *Underdetermination.* The paper does not report Duhem as holding that theory is underdetermined by
   evidence. Its thesis runs the other way: "Duhem regarded most theory choices as decidable on empirical
   grounds" (abstract, p. 385), and "the case of empirically equivalent rival theories is in his opinion
   extremely rare, and … for the vast majority of cases it is empirical factors that supply a clear
   criterion of nonsubjective choice" (p. 395). It does report that for Duhem "in the choice of hypotheses,
   a scientist is never guided by logic alone" (p. 394). It cannot stand behind §2.5's first citation,
   "the underdetermination of theory by evidence (Duhem, 1954; Quine, 1951)", and is a reason for caution
   about it.

**Q115, restated with what is now in hand.** Two reports of Duhem on the crucial experiment have been
read: Popper (1959/2002, p. 58), "Duhem denies (Engl. transl. p. 188) the possibility of crucial
experiments", and Maiocchi (1990, p. 392).
- *First citation.* The agent recommends dropping Duhem: "(Quine, 1951)". Quine is verified, and the one
  report of Duhem read on this point does not support the attribution.
- *Second citation.* The agent recommends "which Duhem rejects (1954, p. 188, as reported by Popper,
  1959/2002, p. 58)". Popper gives Duhem's page and is already in the list. Maiocchi can be cited
  instead, or as well; that adds an entry.

**Status of the marks.** 2 stand, both on Duhem (1954), awaiting the user's ruling on Q115. Q116 (Doya et
al.: keep the report through Wimmer, or drop) is also open.

### 17.65 Q115 and Q116 ruled; no mark remains (the user, 2026-10-02)

> Do as you recommended. Also, you can drop Doya.

**Rulings (R2-146).** Applied at commit 6673753.
- **Q115.** §2.5: "the underdetermination of theory by evidence (Quine, 1951)", without Duhem; and "which
  Duhem rejects (1954, p. 188, as reported by Popper, 1959/2002, p. 58)". Duhem (1954) has no entry in the
  reference list, since it is cited only at second hand and the list holds the work that was read.
- **Q116.** Doya et al. (2007) is dropped from §2.1: "(Knill & Pouget, 2004; Friston, 2010)". The entry for
  Wimmer (2022), which was in the list only to report it, is removed.

**The check of §17.56 is closed.** `integrated_outline.md` carries no **[verify]** mark. Of the 61 marks on
56 works with which the check began:

| Outcome | Works |
|---|---|
| Verified against the work's own text, and in the reference list | 47 |
| Cited at second hand, the reporting work named and in the list | 2: Berwick and Weinberg (1984), through Smith (1986); Duhem (1954), through Popper (1959/2002) |
| Dropped: the work said something else | 3: Franke et al. (2016); Bruineberg et al. (2022); Lassiter (2017) |
| Dropped: the user could not obtain it and the sentence did not need it | 2: Krantz et al. (1971); Doya et al. (2007) |
| Replaced by the work that was in fact read | 2: Rizzi (1990) by Rizzi (2001); Yalcin's "Context probabilism" by his "Bayesian expressivism", both 2012 |

**Sentences reworded because the source said something narrower or different.** §1.4, context and measure
(R2-139); §1.4, Spohn's "ordinal conditional functions" (R2-138); §2.5, the clause on the elicited prior
(R2-140); the footnote of §5.2.4, Chomsky's "arguably" (R2-143).

**A check made at the close.** Each author–year citation in the text was matched to the reference list.
Those with no entry are all second-hand citations, as APA has it: Dalrymple et al. (1998), Fox and Hackl
(2006) and Magri (2009), through Chierchia et al. (2012); Matsumoto (1995), through Katzir (2007); and
the two of the table above. Fifteen entries of the list are not cited in the outline's text; the list's
scope note has it cover the notebook's appendices as well, and these were not checked against the
notebook here.

**Not part of this check.** The verification concerned the outline. `main.ipynb`'s References cell and
its citations were not re-examined.

### 17.66 The notebook's citations checked; three marks the outline's check had missed (the user, 2026-10-02)

> now check the notebook citations.

**Ruling (R2-147).** A check, not an edit: nothing in `main.ipynb` is changed. The findings wait for the
user's word (Q117).

**A correction to §17.65.** That section says the outline carries no **[verify]** mark. The search was for
the literal mark, and three qualified ones in the reference list were missed. They are cleared at commit
733cc46, under the instruction of §17.56:

| Entry | Was | Now | Source |
|---|---|---|---|
| Pogodin et al. (2021) | `34*. [verify pages]` | `34*, 13924-13936.` | the proceedings' own BibTeX record |
| Salinas & Thier (2000) | `[verify issue number]` after the DOI | mark removed; *27*(1), 15-21 stands | PubMed and Crossref |
| Turrigiano et al. (1998) | `[verify issue number]` after the DOI | mark removed; *391*(6670), 892-896 stands | PubMed and Crossref |

The outline now holds the string "verify" nowhere, in any spelling.

**Method.** As in §17.56. Each entry's record was compared with the DOI's Crossref registration, or, for
the seven entries without a DOI, with Crossref's record of the book and with the reference lists of
Chierchia et al. (2012), Katzir (2007) and Tomlinson et al. (2013). Each claim was compared with the work's
own text where it is held (`agent/Bogacz_2017_Free_Energy_Tutorial.md`; `agent/literature/`), and with its
abstract otherwise. No file was downloaded.

**The reference list (21 entries).** Every record is correct: the fourteen with a DOI match Crossref in
authors, year, title, journal, volume, issue and pages, and the seven without match the records found.
Twenty works are cited in the text and all twenty have an entry. Four findings:

| | Finding | Recommendation |
|---|---|---|
| N1 | The header says "DOIs are given wherever the publisher has assigned one". Four of the seven entries without one have a registered DOI: Chierchia (2004), 10.1093/oso/9780195171976.003.0003; Chierchia et al. (2012), 10.1515/9783110253382.2297; Geurts (2010), 10.1017/CBO9780511975158; Levinson (2000), 10.7551/mitpress/5526.001.0001. The outline's list omits the same four. | Add the four DOIs, in both lists. |
| N2 | Kennedy (2007) has an entry and is cited nowhere in the notebook. | Remove the entry from the notebook's list. |
| N3 | "Danskin's theorem" (Text cell 3, §8.5) carries no year. | "Danskin's theorem (Danskin, 1967)". |
| N4 | Two entries differ in form from the outline's: Grice (1975), "*Syntax and semantics: Vol. 3. Speech acts* (pp. 41–58)" against "*Syntax and semantics: Speech acts* (Vol. 3, pp. 41-58)"; Xiang et al. (2022), "*15*, Article 9" against "*15*(9)". | One form for each; the notebook's is APA's in both cases. |

**Bogacz (2017).** The notebook names him in some sixty places. Every equation number (6, 7, 20–21, 25,
29, 34, 42, 48–50, 51–57, 59–61, 66, 71), every section number (§§2, 2.4, 3, 5, 5.1, 6), Fig. 3, footnote 3,
the numbers of Exercise 1, and the quotation on the second connection of \(\theta\) agree with the tutorial.
Four findings:

| | Finding | Recommendation |
|---|---|---|
| N5 | Text cells 1 and 2 give pages (p. 200; p. 206, twice; p. 207, twice). The tutorial file is the PubMed Central text, which has no pagination, so the pages are not checked. | Check against the journal's PDF, which the user would have to supply; or drop the pages, since the equation numbers locate the passages. |
| N6 | Text cell 3, §7: Eqs. (25) and (29) "are stated at the inference stage, before plasticity is introduced". Both stand in his §2.5, "Learning the relationship between variables", after §2.4 has given the plasticity rules for \(v_p\) and \(\Sigma\), and the sentence after Eq. (25) calls the rule Hebbian. The tutorial does not support the clause. | "Both are stated for his single-node example (§2.5), and both are exactly our quantity". |
| N7 | Appendix B quotes "Local computation" as a block and ends it at "these inputs." The tutorial's sentence continues "(rather than information encoded in other parts of the circuit)". The omission is unmarked. | Restore the parenthesis, or mark the omission. |
| N8 | Text cell 3, §3: unit variance "is the minimum admitted by Friston (2005) and adopted by Bogacz". The tutorial reports that the minimum "is imposed by Friston (2005) on the estimated variance" (§2.4, with footnote 3); it does not say that it adopts it. Friston (2005) was not read: PubMed Central does not release its text to an automated reader. | "the minimum that Friston (2005) imposes on the estimated variance, as reported by Bogacz (§2.4)"; or the user supplies Friston (2005). |

One point of wording, not listed as a finding: \(\theta^\ast=u/v_p\) is the optimum of Bogacz's linear example
as the notebook derives it. The tutorial does not state it, and a comment in Code Cell 2 calls it "his own
solution".

**The other works.**

| Work | Claim in the notebook | Result |
|---|---|---|
| Turrigiano et al. (1998) | synaptic scaling: a unit-wide multiplicative factor driven by activity | Supported by the abstract: the strength of all of a neuron's inputs changes as a function of activity, each synapse in proportion to its strength. |
| Frank & Goodman (2012); Goodman & Frank (2016) | the Rational Speech Act literature; the probabilistic accounts | Supported by the abstracts. Whether the 2012 paper uses the term *literal* (Text cell 3, §7) is not checked. |
| Chierchia et al. (2012) | grammatical account, with a covert exhaustification operator | Supported (pp. 2303–2304). The chapter also supports the neo-Gricean class for Horn (1972) and Sauerland (2004) (p. 2303) and Horn's lexical scales (p. 2301). |
| Chierchia (2010) | atomicity "unstable, in the sense of Chierchia (2010)" | Supported (p. 120: unstable individuals fall on either side of the atom/sum divide across precisifications). |
| Sauerland (2004) | a weak inference first, its negation by a further assumption | Supported at second hand: Katzir (2007, p. 672) and Chierchia et al. (2012, p. 2300, "the epistemic step"). Sauerland (2004) itself is not held. |
| Katzir (2007) | **N9.** Listed among the grammatical accounts, whose mechanism is given as "a covert exhaustification operator in the parse" | Not supported. Katzir frames his account "in terms of global, neo-Gricean reasoning … for ease of presentation only" (p. 671) and states it as a conversational principle, (21) (p. 679); the exhaustive operator appears only in a footnote that sketches a recasting (p. 679, fn. 10). |
| Chierchia (2004) | **N10.** The same mechanism | Imprecise. As Chierchia et al. (2012, p. 2303) report it, Chierchia (2004) derives implicatures "by means of compositional rules which apply recursively"; the operator is that of the 2012 chapter. Chierchia (2004) is not held. |
| Gazdar (1979) | **N11.** Derives "in the first instance the epistemically weak inference", with Sauerland (2004) | Not supported by any source held. Katzir (2007, p. 672) attributes the two-step architecture to Soames (1982), Hirschberg (1985/1991), Horn (1989) and Sauerland (2004), and does not name Gazdar. Gazdar (1979) is not held. |
| Horn (1972) | **N12.** The O corner "is never lexicalized in a natural language" (Appendix C), cited directly | The outline cites the same observation at second hand, "Horn, 1972, as reported by Katzir & Singh, 2013" (§5.3.4), because the dissertation was not read. The notebook should cite it in the same way. The relations of the square (Appendix D) are also cited to Horn (1972) and are not checked. |
| Xiang et al. (2022) | **N13.** The design: Experiment 3's question, quoted, with "§2.3"; the endpoint-oriented thresholds as "a semantic convention tied to closed scales"; no participant saw both adjectives of an image set; Experiments 2 and 3 drew different participants | Not checked: the article is not held. The numbers come from the authors' data (`data/xiang_2022/`), and the abstract supports "threshold conventions postulated by semantic theory" only. |
| MacKay (1998) | a change of variable multiplies a density by its Jacobian; in the softmax basis a Dirichlet has one mode, at the mean | Not checked: no abstract is registered and the article is not held. |
| Salinas & Thier (2000) | gain modulation, driven by modulatory input | The title supports the term. The article has no abstract and is not held. |
| Levinson (2000) | the negation is the default; a generalized implicature is defeasible and not conventional meaning | Not checked: not held. |
| Danskin (1967); Davey & Priestley (2002); Geurts (2010); Grice (1975) | Danskin's theorem; complementation as an order-anti-isomorphism; a neo-Gricean account; maxims without a processing architecture | Not checked: not held. |

**Q117 (open).** What is to be done with N1 to N13, and which sources the user will supply. The agent's
recommendations are in the tables. For N9: take Katzir (2007) out of the grammatical parenthesis of
Appendix B, which leaves it uncited in the notebook, and out of the notebook's list. For N10: "compositional
rules or a covert exhaustification operator applying in the parse of that very utterance". For N11: wait
for Sauerland (2004) or Gazdar (1979), since the sentence may have to name Soames and Horn in Gazdar's
place.

**Sources wanted, in order of what they would settle.** Xiang et al. (2022), *Semantics and Pragmatics*
15(9), open access; Sauerland (2004); Levinson (2000), chapter 1; MacKay (1998); Bogacz (2017) in the
journal's pagination; Friston (2005); Salinas & Thier (2000); Gazdar (1979), chapter 3. Of less weight,
because the claims are general: Grice (1975), Geurts (2010), Davey & Priestley (2002), Danskin (1967),
Frank & Goodman (2012), Goodman & Frank (2016). A work that cannot be obtained can be cited at second
hand, or its sentence reworded, as in §§17.60–17.65.

### 17.67 The notebook's sources read in the user's copies; the edits specified (the user, 2026-10-02)

> I have added the major ones, but I can't find Gazdar, so I've added Stalnaker's 1980 review of this.

**Ruling (R2-148).** The eight files were identified from their own pages before anything was cited from
them. Each is the work its name gives. Nothing is applied: the edits below wait for the user's word (Q117).

**What was read.**

| File | Work | Result |
|---|---|---|
| `Bogacz_2017.pdf` | The journal's PDF, pp. 198–211 | **N5 closed.** Eq. (6) is on p. 200; Eqs. (50), (53) and (54) on p. 206; Eqs. (59)–(61) on p. 207. The five pages in Text cells 1 and 2 stand. The sentence on Friston's minimum is on p. 202. |
| `Friston_2005.pdf` | *Phil. Trans. R. Soc. B*, 360(1456), 815–836 | **N8 narrowed.** Friston writes \(\Sigma_i^{1/2}=1+\lambda_i\), with \(\lambda_i\) the lateral connection strengths (p. 822). He states no minimum. That the estimated variance has "the minimum value of 1" is Bogacz's statement of it (p. 202). |
| `MacKay_1998.pdf` | *Machine Learning*, 33(1), 77–86 | Supported. The location of a density's maximum is not invariant under a non-linear reparameterization (p. 77), and the Jacobian of the change to the softmax basis is proportional to \(\prod_i p_i\) (p. 79). In the softmax basis the most probable point of a Dirichlet is its mean (p. 80). MacKay does not say "a single mode". |
| `Salinas&Thier_2000.pdf` | *Neuron*, 27(1), 15–21, a meeting report | Supported: gain modulation is "a change in the response amplitude of a neuron that is independent of its selectivity", and multiplicative interactions are its trademark (p. 15). |
| `Sauerland_2004.pdf` | *Linguistics and Philosophy*, 27(3), 367–391 | **N11 confirmed.** Gazdar's scalar implicature is \(K\neg\psi\), "the speaker is certain that \(\psi\) is false" (p. 369). Soames (1982) and Horn (1989) hold that the maxims yield only \(\neg K\psi\) (p. 383). Sauerland derives \(\neg K\psi\) first, the primary implicature, and \(K\neg\psi\) by a second step, the secondary implicature (pp. 383, 388). The notebook's sentence is right for Sauerland and wrong for Gazdar. |
| `Stalnaker_1980_GazdarReview.pdf` | *Language*, 56(4), 902–905 | Read. It confirms the book's record (Academic Press, 1979, xv + 186 pp.). It does not discuss the epistemic form of Gazdar's scalar implicatures, so it is not cited; Sauerland (2004) is the reporting work. |
| `Levinson_2000.pdf` | Chapter 1, pp. 11–72 | Supported. A generalized implicature is "a default inference" (p. 11); conversational implicatures are cancellable and non-conventional (p. 15); the inference rests on general expectations and not on "direct computations about speaker-intentions" (p. 22); the Q heuristic, "What you do not say is not the case", is restricted to sets of salient alternates, and gives "some" > 'not all' (p. 36). |
| `xiang-kennedy-xu-leffel-2022.pdf` | *Semantics and Pragmatics*, Volume 15, Article 9, 1–64 | **N13 narrowed.** Supported: 48 image sets of five images, each paired with two antonyms, 96 items (pp. 16, 21); Experiment 1 names no adjective (p. 17); the latin square shows no participant both adjectives of an image set (p. 22; Experiment 3 follows the same procedure, p. 26); Experiment 3's question (p. 26, §2.3.1); the smoothing of zero priors by 0.00001 and the mirrored priors of an antonym pair (p. 31). Two points of wording. The authors report their thresholds as "very close to what we would expect from theories that postulate semantic conventions" for closed-scale adjectives (p. 42) and offer "some initial evidence" (p. 47); "attribute" is stronger than that. Experiments 2 and 3 are reported with separate samples, 116 and 135 participants (pp. 21, 26); the article does not say whether any person took part in both. |

**Still not read**, and not supplied: Gazdar (1979), Grice (1975), Geurts (2010), Davey & Priestley (2002),
Danskin (1967), and the full texts of Frank & Goodman (2012) and Goodman & Frank (2016). The claims made
with them are general, and their records are verified (§17.66).

**The edits specified for `main.ipynb`.** Each was string has been counted once in its cell.

| | Cell | Was | Now |
|---|---|---|---|
| S1 (N6) | Text cell 3, §7 | Both are stated at the inference stage, before plasticity is introduced, and both are exactly our quantity: | Both are stated for his single-node example (§2.5), and both are exactly our quantity: |
| S2 (N3) | Text cell 3, §8.5 | (Danskin's theorem, invoked without proof; its hypotheses hold because \(x^\ast\) is unique by §8.1) | (Danskin, 1967; the theorem is invoked without proof, and its hypotheses hold because \(x^\ast\) is unique by §8.1) |
| S3 (N8) | Text cell 3, §3 | This is the minimum admitted by Friston (2005) and adopted by Bogacz to keep the error-unit dynamics from diverging; | This is the minimum that Friston (2005) imposes on the estimated variance, as Bogacz reports it (p. 202; Friston writes \(\Sigma^{1/2}=1+\lambda\), p. 822), to keep the error-unit dynamics from diverging; |
| S4 (N7) | Appendix B, *Locality* | … associated with these inputs. | … associated with these inputs (rather than information encoded in other parts of the circuit). |
| S5 (N11) | Appendix B | Gazdar (1979) and Sauerland (2004) derive in the first instance the epistemically weak inference that the speaker was not in a position to assert the stronger alternative, and reach its negation only through a further assumption about what the speaker knows, where Levinson (2000) takes the negation itself as the default. | Gazdar (1979) derives directly the strong inference that the speaker is certain the stronger alternative is false (as reported by Sauerland, 2004, p. 369). Sauerland (2004, pp. 383, 388) derives in the first instance the weak inference that the speaker is not certain of the stronger alternative, and reaches its negation only by a further step. Levinson (2000, p. 36) takes the negation itself as the default. |
| S6 (N9) | Appendix B | grammatical (Chierchia, 2004; Katzir, 2007; Chierchia et al., 2012) | grammatical (Chierchia, 2004; Chierchia et al., 2012) |
| S7 (N10) | Appendix B | a covert exhaustification operator in the parse of that very utterance for the second | compositional rules or a covert exhaustification operator applying in the parse of that very utterance for the second |
| S8 (N12) | Appendix C, §4 | the vertex Horn (1972) observes is never lexicalized in a natural language. | the vertex that is not lexicalized as one word (Horn, 1972, as reported by Katzir & Singh, 2013). |
| S9 (N12) | Appendix D, §2 | being disjoint and not exhaustive (Horn, 1972). | being disjoint and not exhaustive. |
| S10 (N13) | Appendix F, §1 | Xiang et al. attribute the endpoint-oriented thresholds of the absolute classes to a semantic convention tied to closed scales. | Xiang et al. relate the endpoint-oriented thresholds of the absolute classes to a semantic convention for closed-scale adjectives (pp. 42, 47). |
| S11 (N13) | Appendix F, §8 | Experiments 2 and 3 drew different participants | Experiments 2 and 3 were run on separate samples of participants |
| S12 | Text cell 4 | (MacKay, 1998). … MacKay's result that in the softmax basis a Dirichlet has a single mode, and that the mode coincides with the mean. | (MacKay, 1998, pp. 77, 79). … MacKay's (1998, p. 80) result that in the softmax basis the most probable point of a Dirichlet is its mean. |
| S13 (N1, N2, N9, N12) | References | The header's sentence on DOIs; no DOI on Chierchia (2004), Chierchia et al. (2012), Geurts (2010), Levinson (2000); entries for Katzir (2007) and Kennedy (2007) | "APA 7th. DOIs are given where one is registered for the edition cited."; the four DOIs of N1 added; the entries for Katzir (2007) and Kennedy (2007) removed, neither being cited in the notebook after S6; an entry for Katzir & Singh (2013) added, as in the outline's list |
| S14 | Code Cell 2, a comment | his own solution theta* = u / v_p | the optimum of his linear example, theta* = u / v_p, |

S14 changes a comment in a code cell and no executable line. S9 removes a citation from a sentence that
defines the relation it names.

**The edits specified for the outline's reference list.** The four DOIs of N1, on Chierchia (2004),
Chierchia et al. (2012), Geurts (2010) and Levinson (2000). For N4, Grice (1975) as "*Syntax and semantics:
Vol. 3. Speech acts* (pp. 41-58)", and Xiang et al. (2022) as "*Semantics and Pragmatics, 15*, Article 9",
which is how the journal's own first page numbers it.

**Q117 (open).** Whether S1–S14 and the six changes to the outline's list are applied as specified. The
notebook's edits are prose and one comment; they are applied on a scratch copy and verified by a full run.

### 17.68 The remaining sources read; two more findings (the user, 2026-10-02)

> I have also uploaded the other ones of less weight besides Grice, so take a look at those and we will look
> at all the changes needed together.

**Ruling (R2-149).** Five files, each identified from its own pages and each the work named. Nothing is
applied.

| File | Work | Result |
|---|---|---|
| `Frank&Goodman_2012.pdf` | *Science*, 336(6084), 998 | **N14.** The article's model has a listener who applies Bayes' rule to a speaker who chooses words in proportion to their specificity. It defines no literal listener and does not use the word *literal*. It supports "the Rational Speech Act literature" and "probabilistic accounts", and it draws the speaker's words from "the set of words that apply". It does not support the two sentences that concern the literal listener. |
| `Good&Frank_2016.pdf` | *Trends in Cognitive Sciences*, 20(11), 818–829 | Supported. The pragmatic listener (p. 819), "a set of alternative utterances" and "the 'literal listener'", who updates "under the assumption that the literal meaning of the utterance is true" (p. 820), and the recursion between them (pp. 821, 823). |
| `Geurts_2010.pdf` | Chapter 1, "Gricean pragmatics", pp. 5–26 | Supported: the theory is "thoroughly Gricean in spirit" (p. 5), and a Gricean theory is one in which expectations of cooperation "serve to make inferences about the speaker's intentional state" (p. 12). Geurts's own label is *Gricean*; the notebook's *neo-Gricean* is the class as Chierchia et al. (2012, p. 2303) define it, and no edit is proposed. The chapter also sets out Grice's maxims from Grice (1975/1989) (pp. 10–11). |
| `Davey_2002_ordered_sets.pdf` | Chapter 1, "Ordered sets", pp. 1–32 | Supported: the dual of an ordered set and the Duality Principle (p. 14); \(A\subseteq B\) if and only if \(P\setminus A\supseteq P\setminus B\), with the complementation map an order-isomorphism onto the dual (p. 22). "Order-anti-isomorphism" is the notebook's term. |
| `Danskin_1967.pdf` | The book, 126 pp. | **N15.** The result the notebook uses is Theorem II (p. 24): if the optimizing set is a single point, the ordinary partial derivatives of the optimized function exist and equal those of \(F\) at that point. It stands under the chapter's hypotheses: the inner variable lies in a compact space, and \(F\) and its partial derivatives are continuous (p. 19). The notebook says the theorem's "hypotheses hold because \(x^\ast\) is unique". Uniqueness is one hypothesis; compactness is the other, and \(x\) here ranges over an unbounded space. Coercivity, which §8.2 states, supplies it. |

**Grice (1975)** is the one work cited directly and not read. That it "states maxims" is supported at second
hand (Geurts, 2010, pp. 10–11; Goodman & Frank, 2016, p. 819). That it "says nothing about processing
architecture" is a negative claim that only the text could confirm. Gazdar (1979) is cited through Sauerland
(2004) (S5).

**Edits added to those of §17.67, and one revised.**

| | Cell | Was | Now |
|---|---|---|---|
| S2, revised (N3, N15) | Text cell 3, §8.5 | (Danskin's theorem, invoked without proof; its hypotheses hold because \(x^\ast\) is unique by §8.1) | (Danskin, 1967, p. 24; the theorem is invoked without proof. It requires a unique maximizer, which §8.1 gives, and a compact set for \(x\), which the coercivity of §8.2 supplies) |
| S15 (N14) | Text cell 3, §7 | What *literal* denotes here is distinct from what it denotes in the Rational Speech Act literature (Frank & Goodman, 2012) and in the Gricean literature (Grice, 1975). | What *literal* denotes here is distinct from what it denotes in the Rational Speech Act literature (Goodman & Frank, 2016, p. 820). |
| S16 (N14) | Text cell 4 | follows the practice of the probabilistic accounts (Frank & Goodman, 2012; Goodman & Frank, 2016). | follows the practice of the probabilistic accounts (Goodman & Frank, 2016, pp. 819–820). |
| S17 | Appendix D, §2 | (Davey & Priestley, 2002) | (Davey & Priestley, 2002, pp. 14, 22) |

S15 drops the clause on the Gricean literature, because Grice (1975) is not read and none of the Gricean
sources held uses *literal* as a term. If the user supplies Grice (1975), the clause can stay with a page.
S2 adds a mathematical remark, the compact set, and is the user's to rule on as a matter of substance.

**The whole list for Q117.** S1 and S3–S14 as in §17.67; S2 as revised here; S15–S17; and the six changes
to the outline's reference list. Seventeen edits to `main.ipynb`, of which S14 touches a comment in a code
cell and the others prose.

### 17.69 Grice read; S2 checked; all edits applied (the user, 2026-10-02)

> Grice is added. Now check it.
> S9 and S13 are approved.
> Double check your S2 addition. If it is correct, then apply it.

**Grice (1975).** `grice1975.pdf` is a scan of the chapter, pp. 41–58, with no text layer; every page was
read as an image.

| Claim in the notebook | Result |
|---|---|
| Grice "states maxims" (Appendix B) | Supported: the Cooperative Principle and the maxims of Quantity, Quality, Relation and Manner (pp. 45–46). |
| Grice "says nothing about processing architecture" (Appendix B) | **N16.** Too strong. A conversational implicature "must be capable of being worked out; for even if it can in fact be intuitively grasped, unless the intuition is replaceable by an argument", it does not count as one; and Grice gives "a general pattern for the working out" (p. 50). He names no process by which a hearer arrives at the implicature, and he has no scales and no sets of alternatives. |
| What *literal* denotes "in the Gricean literature" (Text cell 3, §7) | Supported: what is said is "closely related to the conventional meaning of the words", on the assumption that the speaker "was speaking standard English, and speaking literally" (p. 44). The clause that S15 was to drop can stay. |

**S2, checked.** Danskin's Theorem II (p. 24) needs a single optimizing point and, with the rest of his
Chapter III, a compact space for the inner variable (p. 19). In Text cell 3, \(r_L=\varphi_L-\ell_0+\varphi_S\)
and \(r_u=\varphi_u-\mu_u\) contain no \(\theta_u\), so \(\mathcal F(x,\theta_u)\le-\tfrac12(\lVert r_L\rVert^2+\lVert r_u\rVert^2)\)
whatever \(\theta_u\) is. For \(\theta_u\) in a bounded neighbourhood the maximizer therefore lies in one closed
ball, the maximum over that ball equals the maximum over the whole space, and the theorem applies on the
ball. Uniqueness is §8.1's. A numerical test on a random instance (\(K=41\), \(m=2\), six values of
\(\theta_u\) from \(-2\) to \(3\)) gives the derivative of \(\tilde{\mathcal F}\) by central differences equal to
\(\partial\mathcal F/\partial\theta_u\) at \(x^\ast\) within \(7\times10^{-10}\). The remark is correct. Its
wording gains a clause that says why the compact set does not depend on \(\theta_u\).

**Rulings (R2-150).** S9 and S13 approved; S2 applied, being correct. Asked which of the other edits to
apply, with three options, the user chose "All of them": S1–S17, S15 in the form below, the new S18, and
the six changes to the outline's list. Q117 is closed.

**Edits as applied where they differ from §§17.67–17.68.**

| | Cell | Was | Now |
|---|---|---|---|
| S2 | Text cell 3, §8.5 | (Danskin's theorem, invoked without proof; its hypotheses hold because \(x^\ast\) is unique by §8.1) | (Danskin, 1967, p. 24; the theorem is invoked without proof. It requires a unique maximizer, which §8.1 gives, and a compact set for \(x\), which the coercivity of §8.2 supplies, its bound being free of \(\theta_u\)) |
| S15 | Text cell 3, §7 | (Frank & Goodman, 2012) and in the Gricean literature (Grice, 1975). | (Goodman & Frank, 2016, p. 820) and in the Gricean literature (Grice, 1975, p. 44). |
| S18 (N16) | Appendix B | Grice (1975) states maxims and says nothing about processing architecture; it is the neo-Gricean formalizations that make | Grice (1975, pp. 45–46) states maxims and requires of an implicature only that it be capable of being worked out, though it may in fact be intuitively grasped (p. 50); he does not say by what process. It is the neo-Gricean formalizations that make |

**Applied.** `main.ipynb` at commit 74ba898: 25 string replacements in 9 cells, which are S1–S18 with S12
and S13 in their parts. One touches a comment in Code Cell 2; no executable line changes. The edits were
made on a scratch copy, which was run in full: `RUNNER OK`, 0 errors, 8 figures, 914 s. Against the stored notebook: 1,966 of 1,975 output lines identical and the other 9 begin `cost:`; the figures are byte-equal; 91 links of the table of contents resolve; the 66 equation tags are unchanged; all 20 entries are cited. The
outline's reference list at commit 3d16f25: the four DOIs, and the entries for Grice (1975) and Xiang et
al. (2022) in the notebook's form.

**The notebook's reference list after the edits.** Twenty entries. Katzir (2007) and Kennedy (2007) are
out, neither being cited; Katzir and Singh (2013) is in. Gazdar (1979), Grice (1975) and Horn (1972) carry
no DOI. Every work cited in the notebook's text has an entry, and every entry is cited.

**What stays as it was.** Gazdar (1979) and Horn (1972) are not read. Gazdar is cited for his scalar
implicature through Sauerland (2004) and, with others, as a neo-Gricean account; Horn is cited for the O
corner through Katzir and Singh (2013) and, directly, for lexical scales, which Chierchia et al. (2012,
p. 2301) and Sauerland (2004, p. 367) report of him. `agent/decisions.md` records the first of these
findings as CF1 since September; it is marked resolved there.

**The check of the notebook's citations is closed.** Of the thirteen findings of §17.66 and the three
added since (N14–N16): N5 needed no edit, the pages being right; the others are met by S1–S18.

## 18. Round BL: literature that Sections 3–6 introduce on the point (opened 2026-10-02)

### 18.1 The review (the user, 2026-10-02)

> good. Now let's open a new task. We have made a lot of additions to sections 4 and 5. Some of the backgrounds literature cited there should be declared in the background sections instead of being introduced on the point. Can you review sections 3-6 and see what should be moved to or added to the background sections?

**Ruling (R2-151).** A review, not an edit: nothing in `integrated_outline.md` is changed. The findings
wait for the user's word (Q118–Q121).

**Method.** §§3–6 of the outline at commit 3d16f25 were read in full, and every use of a source was set
against §§0–2. A source counts as declared when the background states what it says; its name alone does
not suffice. The rule is the composition guide's Entry 8 with R2-1 and R2-21: the background reports the
literature, and a divergence of the proposal from a source, or the proposal's own answer to a question,
stays in §§3–6. Each finding therefore names what moves and what stays.

**A. Literature that appears in §§3–6 and nowhere in the background.**

| | Literature | Where it is now | Proposed place | What stays |
|---|---|---|---|---|
| BL-1 | Atomicity (Chierchia, 2010): stable and unstable atoms (pp. 120–122); counting needs stable atoms and measuring does not (pp. 118, 122, 124) | Used without a source in §3.3 ("predicates of unstable atomicity", "the number of atoms the predicate resolves"); cited in §4.2.1; defined in §5.3.1; footnote `countmeasure` at §5.3.4 | §1.7, beside the bullet on the \(k/n\) values of a finite domain | Conjecture I; "in the architecture's quantities"; the footnote's last two sentences, which are this paper's reading |
| BL-2 | The two threshold models of the RSA family: LG (Lassiter & Goodman, 2017) and QF (Qing & Franke, 2014, as implemented by Xiang et al.) | §4.2.1, *How the architecture differs*, first sub-bullet. §1.7 mentions "Xiang et al.'s Bayesian pragmatic models" without naming them | §1.7, with the bullet on the models' fit | The second and third sub-bullets, which describe the architecture |
| BL-3 | Xiang et al.'s (2022) design and method: the three experiments and what each asks; 96 items in three classes; shapes and artefacts; one image set per antonym pair, no participant seeing both adjectives; their linking hypotheses; their fit by \(R^2\) at \(\lambda=3\) and cost 2 and over 110 settings; the thresholds they reverse-engineer (their §4) and the term *endpoint-oriented*; their caveats on the elicited prior (their §2.1.2) | Scattered over §4.2.0, §4.2.1 (*Scope*, *The class-to-entry map*, *The five positions*, *Elicitation*, *The exposure ensemble*) and §4.2.6. §1.7 gives three bullets of results and no design | §1.7 for the design and the models; §2.5 for their caveats on the elicited prior, beside Degen et al. (§1.3 already describes Degen et al.'s elicitation in full) | Stipulations (a) to (c), partition R1, the four differences of method, each with a pointer back |
| BL-4 | The minimum and maximum standards (Kennedy & McNally, 2005, p. 356): true of a non-zero degree, and of the maximal degree | §4.2.1, *The class-to-entry map*. §1.7 defines the maximum standard and the relative class, and uses "minimum-standard" without defining it | §1.7, the bullet on degree semantics | The map itself, which is a stipulation |
| BL-5 | Whether an antonym pair divides its scale without remainder: complementary only by default (Rotstein & Winter, 2004, pp. 259, 265, 280); *not open* entails *closed* (Kennedy & McNally, 2005, p. 359) | Footnote `totalpartial` at §5.3.3. §4.2.1's antonym relation is tested with no literature behind it | §1.7 | Conjecture III; the architecture's prediction in §4.2.1 |
| BL-6 | The square of opposition and its unlexicalized O corner (Horn, 1972, as reported by Katzir & Singh, 2013); Horn's account by implicature and the tie-break by counting negations (Katzir & Singh, 2013); the same gap in the connectives and the modal verbs. The terms *contrary* and *contradictory*, which §4.2.1 uses, belong to the same square | §5.3.4, *The gap* and the first two sentences of *Beside Horn's account* | §1.7, or §1.6 item 2 (which entries a scale lexicalizes) | *What the corner is here*; Conjecture IV; the last sentence of *Beside Horn's account* |
| BL-7 | Two accounts of a statement that is not false and not thereby true: affirmative and refutative assertions (Vickers, 1989, pp. 6–8); supervaluation (Chierchia, 2010, pp. 118–119) | §5.1.4, *One formal account*, and footnote `supervaluation`, which compares the two | §1.7, with BL-1 | *Affirmability*, which is the paper's notion (R2-110); *The two classes*; *The boundary*; *In the architecture* |
| BL-8 | Locality as a bound on computation, in three lines: syntax (Berwick & Weinberg, 1984, as reported by Smith, 1986; Chomsky, 2008); cognitive science (Fodor, 1983; Simon, 1962; I. van Rooij, 2008; Kwisthout & van Rooij, 2020); probabilistic inference (Pearl, 1988; Lauritzen & Spiegelhalter, 1988) | Footnote `localcomplexity` at §5.2.4, 221 words. Footnote `local` at §1.4 notes a resemblance in motivation to Chomskian locality and reserves its position; the sources for that motivation are in this footnote, four sections later | §2.3, after the bullet on the role of locality; §1.4's footnote then points to it | The complexity argument of §5.2.4, with a pointer |
| BL-9 | Weight sharing as a violation of locality and its two repairs (Millidge et al., 2022, Appendix A; Pogodin et al., 2021); unit-wide multiplicative factors (Turrigiano et al., 1998; Salinas & Thier, 2000) | Footnote `sharedgain` at §3.4, and again in §5.2.4 | §2.3, after weight transport, for weight sharing; §2.4's last bullet, beside three-factor rules, for the multiplicative factors | In §3.4: which repair is the analogue of one gain per utility unit, that the transfer is untested, that the factors do not supply the rule of Eq. (20) |

**B. Declared in the background by name, and stated only on the point.**

| | Literature | Where it is now | Proposed place | What stays |
|---|---|---|---|---|
| BL-10 | The symmetry problem. §1.6 item 1 names it (Fox & Katzir, 2011; Breheny et al., 2018) and does not say what it is | Stated in §5.2.6 (Katzir, 2007, pp. 672–674) | §1.6 item 1 | The four replies of §5.2.6 |
| BL-11 | Levinson's (2000) defaults. §1.6 item 4 has one clause, "defaults that spare recomputation" | §5.2.1 adds that a default is keyed to an alternative set at the utterance and is defeasible | §1.6 item 4, one sentence | The comparison with the learned gain |
| BL-12 | Bogacz (2017): six facts that §3 and §6.2 cite by "cf." and that §2.2 does not state. (i) The weights between levels are a free matrix, each entry with its own Hebbian product (Eq. 56); §2.2 step 9 says the vector form "is not needed here", and §3.3 needs it. (ii) Parameters are updated after each observation and need not converge (§2.4). (iii) Error nodes are assumed fast (§§5.1, 6). (iv) \(v_p\) is a weight on a tonically active unit (§§2.3–2.4, Eq. 19). (v) The optimum of the linear example (§2.5, Eq. 25). (vi) The interneuron of §5 removes a matrix inverse (Eqs. 59–63) | Footnotes `converge`, `timescale`, `ell0`, `relay`; §§3.3, 6.2 | §2.2, steps 5, 6, 7, 9 and 10 | Every comparison with the architecture: under R2-1 the divergence is §3's. The footnotes shorten to "cf. §2.2, step n" |

**C. Relied on with no citation in the text.**

| | Literature | Where it is now | Proposed place |
|---|---|---|---|
| BL-13 | Cost. §6.3 opens with "Neo-Gricean pragmatics, Relevance Theory, and RSA all assign a role to cost" and closes on "bounded optimality and resource-rational analysis"; §6.4 returns to resource-rational analysis. Neither cites a source or points back. §1.6 item 4 and §1.2 hold part of it (Horn, 1984; Levinson, 2000; Sperber & Wilson, 1995; Lieder & Griffiths, 2020; \(C(u)\) in \(S_1\)). The reference list holds the rest uncited: Russell & Subramanian (1995), Griffiths et al. (2015), Rosen (1985), Abramsky et al. (2026), Kauffman (2005), Hofstadter (1979), Turing (1936), Wolpert (2008). `sections_3-6.md` cited them in the passages that became §§6.3–6.4; the consolidation kept the entries and dropped the citations | §1.6 item 4 gains bounded optimality and names what each theory counts as cost; §§6.3–6.4 point to it. Whether the eight entries are cited again or dropped is Q120 |
| BL-14 | The basis of a mode. §3.6 says that as a density in \(s\) the mode "would move by the logit map's Jacobian", and §3.2 that "log-odds is the standard coordinate for a proportion"; neither cites. The notebook grounds the first in MacKay (1998, pp. 77, 79). Under Entry 10 the ground and its citation belong to the paper | §2.2, the bullet on the delta and the Laplace approximation: the mode an approximation keeps depends on the basis in which the density is written. §3.2's sentence needs a source or is cut |
| BL-15 | §6.5: "multidimensional semantics with sharp lexical boundaries" (nbtc 3 §9.3). §1.7's table has no row for multidimensional predicates, and neither the outline nor the notebook cites a source for them | §1.7, if a source is supplied; otherwise the limitation stands as a statement about the architecture alone |

**D. Checked and left where they are.**

- The "cf. Bogacz" footnotes of §3 state divergences, which are §3's (R2-1). Only the source's side moves (BL-12).
- Givant and Halmos (2009) on duality, §5.1.2: a mathematical instrument used at the point; the book is introduced in §1.4.
- §5.2.7 beside Katzir: a comparison. Katzir's construction is declared in §1.6 item 1 with the same pages.
- Kennedy and McNally (2005) at p. 354 in §3.2 and p. 351 in §5.1.1: both declared in §1.7's table.
- Ronai and Xiang (2024) in §5.2.1: declared in §1.6 item 3, in the same words. §5.2.1 can cut its copy to the pointer it already carries.
- Degen et al. (2015) in §4.1.1, Whittington and Bogacz (2017) in §3.1, RSA and wonky-world RSA in §§3.2 and 4.1.1, and Xiang et al.'s semantic convention in §§4.2.1 and 6.1: each declared in §§1.2, 1.3, 1.7 or 2.3.
- §5.1.1's identities of a scale, §5.1.2's two reversals and §5.2.3's *Mary came*: the paper's own analysis, with no source to declare. *Mary came* varies where negation falls, as focus alternatives do (Rooth, 1985, 1992; §1.6 item 3); a "cf. §1.6" would mark the relation.

**Outside the review's scope, noted.** §§1.1 and 1.2 carry no citation in their bullets, though the list
holds their sources uncited (Chierchia, 2017; Franke, 2011; Goodman & Stuhlmüller, 2013). Bogacz and Gurney
(2007) and Lewis and Bastiaansen (2015) are likewise listed and cited nowhere; `background_sections.md`
cited them in what became §2.4.

**Effect on length.** The passages that move come to about 1,300 words, of which 700 are five footnotes
of §§3.4 and 5. About 370 go to §§2.3–2.4 and the rest to §§1.6, 1.7 and 2.5. §1.7 is 622 words and would
receive BL-1 to BL-7. Section 1 is already 5,234 words against a target of 3,400.

**Questions.**

- **Q118.** Does Vickers's account belong in the background (BL-7)? Affirmability is the paper's notion and
  Vickers a comparison (R2-110). The background would report Vickers and supervaluation as two accounts of
  borderline cases and apply neither. The agent recommends moving it, since §5.1.4 otherwise introduces two
  works and a comparison between them in the middle of its own argument.
- **Q119.** Where do BL-1 and BL-4 to BL-7 go? In §1.7 under unnumbered sub-headings, as §1.3 has (the
  agent's recommendation: no pointer changes, and nothing refers to §1.8), or in a new subsection before the
  synthesis.
- **Q120.** The eight uncited entries behind §6.3 (BL-13): cite them again in §6.3, or drop them from the
  list?
- **Q121.** How much of Xiang et al.'s design moves (BL-3)? The agent recommends the experiments, the
  items, the image types, the antonym design and the two models to §1.7, and their caveats on the prior to
  §2.5; the linking hypotheses and the fitting procedure stay in §4.2.1, where the method is contrasted.

### 18.2 The rulings on §18.1; the structure and the text specified (the user, 2026-10-02)

> Good. We probably need to organize 1.7 into subsections, since it's gaining more content. Bl-10 to 15 should also be addressed. I am not sure if BL-14 and BL-15 need citations, since they are there own arguments per se, so list them as tasks to look into.
> Q118: yes, his account should go into the background section 1 along with supervaluation. They should be an additional subsection after section 1.7.
> Q119: see above. Besides that, several extra-long subsections also need to be divided into subsubsections, in particular 1.3, 1.4, and 1.5. 1.3 should be divided into three subsections as given by the current three sub-headings. 1.5 needs two subsubsections, the first four entries go to 1.5.1, and the rest go to 1.5.2.
> Q120: can you say more?
> Q121: approved.
> sections 1.1 and 1.2 need appropriate citations added. So list that as open task.
> Also, the target explanandum in 1.1 has widened, so we should rework through section 1.1 and add a section 1.0 if needed.
> The word budget of section 1 can be raised if necessary.

**Rulings (R2-152).**

- **Q118, closed.** Vickers's account and supervaluation go to Section 1, in a new subsection after §1.7. It
  is §1.8, and the synthesis becomes §1.9. Nothing in the outline refers to §1.8.
- **Q119, closed.** §1.7 is divided into subsections. §1.3 is divided in three by its present sub-headings.
  §1.5 is divided in two: its first four entries are §1.5.1 and the rest §1.5.2. §1.4 is to be divided too;
  the user gives no division, and the agent proposes one (Q122).
- **Q121, closed.** Approved as recommended: the experiments, the items, the image types, the antonym
  design and the two models go to §1.7; Xiang et al.'s caveats on the prior go to §2.5; the linking
  hypotheses and the fitting procedure stay in §4.2.1.
- **BL-10 to BL-13** are to be addressed. BL-10 to BL-12 are specified below. BL-13 waits for Q120.
- **BL-14 and BL-15** become tasks to look into (below): they may need no citation, being the paper's own
  arguments.
- **Section 1's word budget** may be raised. The table of word allocation is re-derived when the edits are
  applied.

**Q120, explained (open).** The eight entries are Russell and Subramanian (1995), Griffiths et al. (2015),
Rosen (1985), Abramsky et al. (2026), Kauffman (2005), Hofstadter (1979), Turing (1936) and Wolpert (2008).

- *Where they come from.* On 2026-09-24 the user approved a lead sentence and a footnote for the section on
  cost, and the agent's review of the literature on self-reference was accepted with amendments
  (`agent/history.md`, the entry of that date; `agent/decisions.md`, the entry on cost). `sections_3-6.md`
  §§5.4–5.5 carried the citations as follows.

  | Entry | What it was cited for | How it was checked on 2026-09-24 |
  |---|---|---|
  | Rosen (1985); Abramsky et al. (2026) | A system can be driven by an anticipated future state, not an actual one (step 2 of the argument) | Abramsky et al. read, from the user's reading list. Rosen from memory, unverified |
  | Kauffman (2005) | The fixed point \(C=\mathrm{cost}(\text{dynamics given }C)\), reached across inferences as an eigenform | Record searched and confirmed; not read |
  | Russell & Subramanian (1995) | Bounded optimality optimizes a program against its cost from outside, not by the running program | Record searched and confirmed; not read |
  | Turing (1936); Wolpert (2008) | The footnote: the argument does not rest on the classical limits of self-reference | Wolpert's record confirmed; Turing not recorded as checked |
  | Hofstadter (1979) | The footnote: self-reference treated as a process unfolding in time | From memory, unverified |
  | Griffiths et al. (2015) | Resource-rational analysis brings costs into a computational-level analysis (now §6.4) | Already in the list |

- *What happened.* `integrated_outline.md` never carried these citations: the consolidation that produced it
  (added at commit 7ecc834) condensed §§5.4–5.5 into the present §§6.3–6.4 and kept the claims without their
  sources.
  The lead sentence lost its five citations too (Horn, 1984; Levinson, 2000; Sperber & Wilson, 1995; Frank &
  Goodman, 2012; Goodman & Frank, 2016), and the approved footnote is gone. The entries stayed in the list.
- *The two options.* (a) Restore: §6.3 regains the citations on its present sentences and the approved
  footnote, and §6.4 regains Griffiths et al. (2015) and Lieder and Griffiths (2020). Three sentences of
  §§6.3–6.4 are claims about a literature and at present cite nothing. None of the eight works is held in
  `agent/literature/`, so each restored citation carries **[verify]** until its source is supplied; Rosen
  and Hofstadter were never checked at all. (b) Drop: the eight entries leave the list, and §§6.3–6.4 are
  reworded so that no sentence asserts what a literature holds: "bounded optimality and resource-rational
  analysis optimize a computation against externally represented costs" and "a system can be driven only by
  an anticipated future state" would go or be restated as the paper's own.
- *The agent's recommendation.* (a), in two parts. What moves to the background is only the lead: which
  theories of pragmatics give cost a role, in §1.6 item 4, where four of its five sources are already
  cited. The works on self-reference stay cited in §6.3: they are instruments of the paper's own argument
  and motivate nothing in the proposal, which is the ground on which BL-14 and BL-15 are doubted. If the
  user would rather not supply eight sources for one subsection, (b) is the smaller job, and the footnote is
  the part that can go with least loss.

**The structure of Section 1 as specified.**

- 1.0 *(proposed; Q124)*
- 1.1 Scalar implicature and the target explanandum *(to be reworked; Q124)*
- 1.2 RSA as a computational-level theory
- 1.3 Prior-based strengthening and its liabilities
  - 1.3.1 Prior insensitivity
  - 1.3.2 Wonky-world RSA and the inverse comparison
  - 1.3.3 Anti-exhaustivity
- 1.4 Grammatical exhaustification and embedded readings *(division proposed by the agent; Q122)*
  - 1.4.1 What "grammatical" names: the operator and its insertion sites — the six entries from "Grammatical accounts represent" to "The property relevant to this paper"
  - 1.4.2 Where world knowledge enters — "Pose the question this raises" and "State the position"
  - 1.4.3 The context set and the Bayesian prior — "Relate the context set to a Bayesian prior", with its six sub-entries
  - 1.4.4 The empirical record on embedded readings — the last two entries
- 1.5 The demarcation problem
  - 1.5.1 The classification, and the tension between the two accounts — the first four entries, the table included
  - 1.5.2 The tension read through the kernel, and what the classification leaves open — the other five
- 1.6 The source and bounds of alternatives *(gains BL-10 and BL-11; BL-13 after Q120)*
- 1.7 Scales: definition, structure, thresholds, and extreme-favouring interpretation
  - 1.7.1 What a scale is — the two questions, the table, the two distinctions
  - 1.7.2 The square of opposition and its unlexicalized corner — BL-6
  - 1.7.3 Degree semantics: standards, classes and antonym pairs — the present entry, BL-4, BL-5
  - 1.7.4 Xiang et al. (2022): materials, models and findings — BL-2, BL-3, and the present four entries
- 1.8 Borderline cases: supervaluation, stable atoms, and affirmable assertions — BL-7 and BL-1
- 1.9 Section 1 synthesis

The headings of §§1.4.1–1.4.4, 1.5.1, 1.5.2, 1.7.1–1.7.4 and 1.8 are the agent's.

**Three choices the agent made, each open to the user.**

- *Atomicity is placed in §1.8, not §1.7 (Q123).* Chierchia defines a stable atom by precisification,
  which is supervaluation's notion, so the definition cannot precede it. §3.3 and §4.2.1 point to §1.8.
- *The connectives and the modal verbs stay in §5.3.4.* That they have the same gap is stated there
  without a page, and Katzir and Singh (2013) is not held, so the sentence is not copied into the
  background.
- *BL-12 changes §2.2 only.* The footnotes of §3 that compare the architecture with Bogacz keep their
  wording: once §2.2 states the source's side, their "cf." has something to refer to.

**Sources read for the new sentences.** Katzir (2007, pp. 672–674) for the symmetry problem. Levinson
(2000, pp. 16, 36, 42) for the definition of a generalized implicature, the contrast sets and
defeasibility. Xiang et al. (2022, §§2.1–2.3, pp. 14–27) for the materials and the three experiments.
Bogacz (2017, §§2.3–2.5, 4.2, 5, 6) for the five additions to §2.2. Every other sentence that enters the
background is moved from §§3–5 in its present, verified wording.

**The edits.** Fifty-three, each with its anchor checked to occur once in the outline at 3d16f25 and the
whole sequence checked to apply in order (`bl_edits.py`). ⏎ marks a line break. After them every footnote
is defined and used once; three footnotes are deleted (`supervaluation`, `totalpartial`,
`localcomplexity`). The outline grows by 909 words: Section 1 goes from 5,242 to 6,490 and Section 2 from
2,798 to 3,341, and Sections 3, 4 and 5 lose 40, 173 and 669.

**Structure of §§1.3–1.5 and §1.7 (headings and the phrases that refer across them).**

| | Site | Was | Now |
|---|---|---|---|
| ST-1 | §1.3 | ### Prior insensitivity | ### 1.3.1 Prior insensitivity |
| ST-2 | §1.3 | ### Wonky-world RSA and the inverse comparison | ### 1.3.2 Wonky-world RSA and the inverse comparison |
| ST-3 | §1.3 | ### Anti-exhaustivity | ### 1.3.3 Anti-exhaustivity |
| ST-4 | §1.3.1 | Wonky-world RSA, below, is the authors' own response to the mismatch | Wonky-world RSA (§1.3.2) is the authors' own response to the mismatch |
| ST-5 | §1.4 | - Grammatical accounts represent scalar alternatives compositionally | ### 1.4.1 What "grammatical" names: the operator and its insertion sites ⏎⏎ - Grammatical accounts represent scalar alternatives compositionally |
| ST-6 | §1.4 | - Pose the question this raises. Grammatical accounts present | ### 1.4.2 Where world knowledge enters ⏎⏎ - Pose the question this raises. Grammatical accounts present |
| ST-7 | §1.4 | - Relate the context set to a Bayesian prior. | ### 1.4.3 The context set and the Bayesian prior ⏎⏎ - Relate the context set to a Bayesian prior. |
| ST-8 | §1.4 | - Review the mixed empirical record. | ### 1.4.4 The empirical record on embedded readings ⏎⏎ - Review the mixed empirical record. |
| ST-9 | §1.4.3 | where logical strength does not decide (see above in this section) | where logical strength does not decide (§1.4.2) |
| ST-10 | §1.4.3 | The discussion therefore bears on the position taken above: | The discussion therefore bears on the position of §1.4.2: |
| ST-11 | §1.5 | ## 1.5 The demarcation problem ⏎⏎ - Debates about | ## 1.5 The demarcation problem ⏎⏎ ### 1.5.1 The classification, and the tension between the two accounts ⏎⏎ - Debates about |
| ST-12 | §1.5 | - Derive the kernel row from §1.2's equations | ### 1.5.2 The tension read through the kernel, and what the classification leaves open ⏎⏎ - Derive the kernel row from §1.2's equations |
| ST-13 | §1.5.2 | - Read the tension through §1.4's comparison of a context set with a Bayesian prior: | - Read the tension through §1.4.3's comparison of a context set with a Bayesian prior: |
| ST-14 | §1.7 | - Pose two questions about how a scale is formally defined. | ### 1.7.1 What a scale is ⏎⏎ - Pose two questions about how a scale is formally defined. |

**§1.6.**

| | Site | Was | Now |
|---|---|---|---|
| BL-10a | §1.6 item 1 | The symmetry problem forces some restriction (Fox & Katzir, 2011; Breheny et al., 2018). | The symmetry problem forces some restriction (Fox & Katzir, 2011; Breheny et al., 2018). The problem is that, if every stronger sentence counts as an alternative, each stronger alternative has a symmetric partner that licenses the opposite inference: for *some*, both *all* and *some but not all*. Given the utterance the two cannot both be false, so a hearer could infer only that the speaker is ignorant of both, whereas the attested inference is *not all*; *some but not all* has therefore to be kept out of the set (Katzir, 2007, pp. 672–674). |
| BL-11a | §1.6 item 4 | defaults that spare recomputation (Levinson, 2000); | defaults that spare recomputation (Levinson, 2000): a generalized implicature is one that an utterance carries unless unusual contextual assumptions defeat it (p. 16), and a scalar one is drawn over a contrast set of salient alternates, such as ⟨*all*, *some*⟩ (p. 36), so the default is keyed to an alternative set and is defeasible (p. 42); |

**§1.7, new §1.8, and the synthesis.**

| | Site | Was | Now |
|---|---|---|---|
| BL-4/5/6/2/3 | §1.7 (new §§1.7.2–1.7.4) | - In degree semantics, a gradable predicate relates a degree to a threshold. Maximum-standard absolute adjectives have closed scales and conventional endpoint standards; relative adjectives have open scales and context-dependent thresholds (Kennedy, 2007). | ### 1.7.2 The square of opposition and its unlexicalized corner ⏎⏎ - Of the four corners of the square of opposition, *all*, *some*, *no* and *not all*, the last, the O corner, is not lexicalized as one word, in the quantifiers or in the other categories that have such a square (Horn, 1972, as reported by Katzir & Singh, 2013). ⏎ - For Horn the O corner need not be lexicalized because *some* implicates it. By the same reasoning *some* need not be lexicalized if the O corner is, and the tie is broken by counting negations: of two inventories that cover the same ground, the one with fewer negations is lexicalized (Katzir & Singh, 2013). ⏎⏎ ### 1.7.3 Degree semantics: standards, classes and antonym pairs ⏎⏎ - In degree semantics, a gradable predicate relates a degree to a threshold. Maximum-standard absolute adjectives have closed scales and conventional endpoint standards; relative adjectives have open scales and context-dependent thresholds (Kennedy, 2007). A maximum-standard adjective is true of what has the maximal degree of its property, and a minimum-standard adjective of what has a non-zero degree of it (Kennedy & McNally, 2005, p. 356; Xiang et al., 2022, §1.1). ⏎ - Whether a pair of antonymous absolute adjectives divides its scale without remainder is disputed. Rotstein and Winter (2004, pp. 259, 265, 280) propose that a pair of a total and a partial adjective, such as *dry* and *wet*, is complementary only by default. The total adjective's standard is fixed at the lower bound of the partial adjective's scale, the partial adjective's standard can lie anywhere on that scale, and in some contexts an object is neither: a moist towel may be deemed neither wet nor dry. Kennedy and McNally (2005, p. 359) hold the opposite for such pairs: *the door is not open* entails *the door is closed*. ⏎⏎ ### 1.7.4 Xiang et al. (2022): materials, models and findings ⏎⏎ - Xiang et al. (2022) test two Bayesian pragmatic models of the RSA family against judgements of gradable adjectives. In LG (Lassiter & Goodman, 2017) the threshold is a free variable that the pragmatic listener infers jointly with the degree, from a uniform prior over thresholds. In QF (Qing & Franke, 2014, as implemented by Xiang et al.) the threshold distribution is derived from its expected communicative success, as a convention a community settles on, and the listener reasons about a speaker who already knows that distribution. Both take an elicited prior as the listener's prior, and both carry a rationality parameter \(\lambda\) and an utterance cost (their §1.2.2). ⏎ - The materials are 48 sets of five images, 24 of artefacts and 24 of geometric shapes; within a set the images differ in the degree to which they show one property (their §2.1.1). Each set is paired with two antonymous adjectives, which gives 96 items. For each image type the adjectives are six maximum-standard, six minimum-standard and nine relative, in twelve antonym pairs (their §2.2.1). Positions are numbered in each adjective's own orientation, from the least degree of its property to the greatest, so an antonym pair orders one image set in opposite directions (their §2.1.2). ⏎ - Three experiments use these materials. Experiment 1 elicits a prior without naming an adjective: participants choose the one image that is "most likely", and the proportion of choices at each position, pooled over participants, serves as the prior over the five positions (their §§2.1.1–2.1.2). Experiment 2 elicits truth-value judgements: participants mark every image that a sentence such as *It is striped* "appropriately describes" (their §2.2.1). Experiment 3 elicits posterior degree judgements: after "I saw an X. It was ADJ", participants guess how ADJ the X was by choosing exactly one of the five images (their §2.3.1). In Experiments 2 and 3 shapes and artefacts were tested on separate groups, and no participant saw both adjectives of an image set. |
| BL-3b | §1.7.4 | - Xiang et al.'s Bayesian pragmatic models fit communicated meanings well but fit threshold judgements poorly, especially for absolute adjectives. They conclude that | - The two models fit communicated meanings well but fit threshold judgements poorly, especially for absolute adjectives. Xiang et al. reverse-engineer a threshold distribution from Experiment 2 and call the thresholds of the closed-scale adjectives *endpoint-oriented* (their §4). They conclude that |
| BL-7/1 | new §1.8; synthesis renumbered §1.9 | ## 1.8 Section 1 synthesis | ## 1.8 Borderline cases: supervaluation, stable atoms, and affirmable assertions ⏎⏎ - Pose the question whether a statement that is not false is thereby true. Two accounts in the literature answer that it is not, on different grounds. ⏎ - **Supervaluation.** A vague predicate has a positive extension, a negative extension and a gap between them, and a statement is definitely true when it is true on every way of making the context fully precise (Chierchia, 2010, pp. 118–119). What is not false is then not thereby definitely true, and a case in the gap is neither. ⏎ - **Stable atoms.** Chierchia (2010, pp. 120–122) defines atomicity on that basis: a property's atoms are stable when they are its atoms in every precisification of the context, and unstable otherwise. Counting requires a property with stable minimal entities, "the same ones in every precisification" (p. 122), and numerals presuppose such a property (p. 124). Measuring does not: with a property whose atoms are vaguely specified, "we don't know what to count, not even in principle (although we will of course be able to measure)" (p. 118). Chierchia's claim concerns which nouns combine with numerals. ⏎ - **Affirmative and refutative assertions.** Vickers (1989, pp. 6–8) gives a formal account for assertions judged on finite observations. An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse, and an assertion with a boundary case becomes affirmative or refutative as the boundary is excluded or included. His example is a height of exactly six feet, which can be refuted and never affirmed. ⏎ - **How the two differ.** They treat negation differently. Under supervaluation negation is classical on each way of making the context precise, so a tautology is definitely true even where the predicate has no stable value. On Vickers's account negation turns an affirmative assertion into a refutative one (1989, p. 8), so the negation of what can be affirmed is not itself something that can be affirmed. ⏎⏎ ## 1.9 Section 1 synthesis |
| BL-syn | §1.9 | and what kind of object a scale is and what makes an item belong to one. | and what kind of object a scale is and what makes an item belong to one. ⏎ - The literature also leaves open why one corner of the square of opposition goes unlexicalized, beyond a tie-break by counting negations; whether a pair of antonymous absolute adjectives divides its scale without remainder; and, between supervaluation and Vickers's account, what a statement that is not false still lacks. |

**Section 2 and the footnote of §1.4.**

| | Site | Was | Now |
|---|---|---|---|
| BL-8a | §1.4, footnote `local` | this paper notes the resemblance and reserves its position on it. | this paper notes the resemblance and reserves its position on it (see §2.3 for the literatures in which a locality condition bounds computation). |
| BL-12a | §2.2 step 5 | and a network of nodes computes them with local operations. | and a network of nodes computes them with local operations. In that network the prior mean \(v_p\) is the weight of a connection from a tonically active neuron (§2.3). |
| BL-12b | §2.2 step 6 | are learned by ascending \(F\), with rules of Hebbian form. | are learned by ascending \(F\), with rules of Hebbian form. They are updated after each observation and, the observations differing, never converge; they stay near the values at which the expected change is zero (§2.4). |
| BL-12c | §2.2 step 7 | (§2.5, Eqs. 22–29), of the form \(g(v)=\theta h(v)\). | (§2.5, Eqs. 22–29), of the form \(g(v)=\theta h(v)\). In the linear case, \(g(v)=\theta v\), the rule for \(\theta\) is the product of an error and a state activity, \(\partial F/\partial\theta=\varepsilon_u\phi\) (Eq. 25). |
| BL-12d | §2.2 step 9 | 9. **A hierarchy**, stated with one scalar per level, each level predicting the one below (after §4.2, whose vector form is not needed here). | 9. **A hierarchy** (§4.2, Eqs. 51–56), each level predicting the one below; it is stated here with one scalar per level. In the vector form the weights between two levels are a matrix, each entry learned by its own product of an error and a state activity (Eq. 56), and the same matrix carries the prediction down and, transposed, the error up (Eqs. 53–54). |
| BL-12e | §2.2 step 10 | 10. **Learning the variance of a single prediction-error node** with a local rule (§5.1, Eqs. 57–66). | 10. **Local plasticity for the variances** (§5, Eqs. 57–66). In the vector form the rules that learn the variances contain a matrix inverse, so the change of one weight would depend on the weights of other synapses. Bogacz removes the inverse by adding to each prediction-error node an interneuron whose activity holds the quantity the rule needs (§5.1, Eqs. 59–63). The error nodes are assumed to settle much faster than the rest of the network, and under that separation they converge to stable fixed points (§§5.1, 6). |
| BL-9a | §2.3, the bullet on the role of locality | and later work relaxes that requirement (Millidge et al., 2020). | and later work relaxes that requirement (Millidge et al., 2020). Weight sharing is a further recognized violation: Millidge et al. (2022, Appendix A) identify it in convolutional predictive-coding networks and remove it by giving each position its own weights, and Pogodin et al. (2021) approximate it by local means, with lateral Hebbian connections and a sleep-like phase that equalizes untied weights. |
| BL-8b | §2.3, a new bullet before the last | - Place Bogacz's construction in the landscape. | - Note the other literatures in which a locality condition serves to bound computation. In syntax, locality conditions are motivated by efficient computation. Subjacency is given a functional source in the parser (Berwick & Weinberg, 1984, as reported by Smith, 1986, pp. 224–225). Chomsky (2008, pp. 138, 143) derives the Phase Impenetrability Condition from minimal computation, since material once transferred need not be looked back at, and takes binary Merge to follow, arguably, from a restriction of computational resources. In cognitive science, restricted access to information is a condition of tractable computation. Encapsulated modules are fast because they consult limited information (Fodor, 1983, p. 70). In a nearly decomposable hierarchy, each subsystem's short-run behaviour is approximately independent of the others' (Simon, 1962, p. 474). Cognitive models are required to be tractable (I. van Rooij, 2008), and for predictive processing tractability depends on the structure of the model and on the number of competing hypotheses per level (Kwisthout & van Rooij, 2020). In probabilistic inference, a network's local structure is what makes exact inference efficient: each node computes from the messages of its neighbours (Pearl, 1988, pp. 145–146; Lauritzen & Spiegelhalter, 1988). Bogacz states his two constraints as conditions of biological plausibility (§2.2). How the senses of "local" in these literatures relate to his is not examined here. ⏎ - Place Bogacz's construction in the landscape. |
| BL-9b | §2.4, last bullet | is not confined to strictly two-factor rules (Frémaux & Gerstner, 2016). | is not confined to strictly two-factor rules (Frémaux & Gerstner, 2016). Multiplicative factors that act on a whole unit are established as well, as in synaptic scaling (Turrigiano et al., 1998) and gain modulation (Salinas & Thier, 2000); they are driven by activity level or by modulatory input. |
| BL-3c | §2.5, the bullet on the elicited prior | and the prior elicited for one set of items varies with the task that elicits it (§1.3). | and the prior elicited for one set of items varies with the task that elicits it (§1.3). Xiang et al. (2022, §2.1.2) raise the doubt about their own elicited prior: the prompt was unnatural, an aggregate of single choices may not correspond to any individual's prior, and a slider task on the same image sets gave largely uniform priors. They leave the validity of elicitation methods to future work and remain confident in their task (§1.7.4). |

**Sections 3 and 4: what stays, with its pointer.**

| | Site | Was | Now |
|---|---|---|---|
| BL-1a | §3.3 | for predicates of unstable atomicity, \(\theta_L\) is learned | for predicates of unstable atomicity (§1.8), \(\theta_L\) is learned |
| BL-9c | §3.4, footnote `sharedgain` | [^sharedgain]: Weight sharing is a recognized violation of locality in predictive coding. Millidge, Tschantz and Buckley (2022, Appendix A) identify it in convolutional predictive-coding networks and remove it by giving each position its own weights, the analogue here of one gain per utility unit. Pogodin, Mehta, Lillicrap and Latham (2021) approximate weight sharing by local means, with lateral Hebbian connections and a sleep-like phase that equalizes untied weights; whether the method transfers to units with different profiles, as the two utility units here, is untested. The gain of one projection to which §3.3 commits has precedent in form: unit-wide multiplicative factors are established, as in synaptic scaling (Turrigiano et al., 1998) and gain modulation (Salinas & Thier, 2000). They are driven by activity level or by modulatory input, however, not by the product Eq. (20) requires, so they do not supply its learning rule. | [^sharedgain]: One gain for two units is weight sharing, a recognized violation of locality (§2.3). Of the two repairs reported there, giving each position its own weights is the analogue here of one gain per utility unit; whether the approximation by local means transfers to units with different profiles, as the two utility units here, is untested. The gain of one projection to which §3.3 commits has precedent in form in the unit-wide multiplicative factors of §2.4. Those are driven by activity level or by modulatory input, however, not by the product Eq. (20) requires, so they do not supply its learning rule. |
| BL-3d | §4.2.0, H1 | which they apply to the thresholds they reverse-engineer from truth-value judgements (their §4). | which they apply to the thresholds they reverse-engineer from truth-value judgements (their §4; §1.7.4). |
| BL-4a | §4.2.1, the class-to-entry map | The ground is the two classes' standards. A maximum-standard adjective is true of what has the maximal degree of its property, and a minimum-standard adjective of what has a non-zero degree of it (Kennedy & McNally, 2005, p. 356; Xiang et al., 2022, §1.1). | The ground is the two classes' standards, the maximal degree and a non-zero degree (§1.7.3). |
| BL-1b | §4.2.1, why \(n\) and \(\Lambda\) are swept | that predicates with unstable atomicity (Chierchia, 2010) have weaker lexical strength (§5.3.1) | that predicates with unstable atomicity (Chierchia, 2010; §1.8) have weaker lexical strength (§5.3.1) |
| BL-2a | §4.2.1, how the architecture differs |   - Xiang et al. test two Bayesian pragmatic models of the RSA family. In LG (Lassiter & Goodman, 2017) the threshold is a free variable that the pragmatic listener infers jointly with the degree, from a uniform prior over thresholds. In QF (Qing & Franke, 2014, as implemented by Xiang et al.) the threshold distribution is derived from its expected communicative success, as a convention a community settles on, and the listener reasons about a speaker who already knows that distribution. Both take the elicited prior as the listener's prior, and both carry a rationality parameter \(\lambda\) and an utterance cost (Xiang et al., §1.2.2). |   - Xiang et al. test two Bayesian pragmatic models of the RSA family, LG and QF (§1.7.4). In LG the pragmatic listener infers the threshold; in QF the threshold distribution is a convention the speaker already knows. Both take the elicited prior as the listener's prior. |
| BL-3e | §4.2.1, the five positions | Experiment 3 asks for a guess of the degree ("how ADJ was the X that the speaker saw?"; Xiang et al., §2.3) among five unlabelled images per scale. | Experiment 3 asks for a guess of the degree among five unlabelled images per scale (§1.7.4). |
| BL-3f | §4.2.1, elicitation: Xiang et al.'s position | Xiang et al.'s position: they aggregate Experiment 1's "most likely" choices, use them as a proxy for the prior, and enter them as their models' prior. They acknowledge that the prompt was unnatural, that an aggregate may not correspond to an individual's prior, and that a slider task gave nearly uniform priors. They leave the validity of prior elicitation to future work while remaining confident in their task (their §2.1.2). They read | Xiang et al.'s position: they enter Experiment 1's aggregate as their models' prior, with caveats of their own (§§1.7.4, 2.5). They read |
| BL-3g | §4.2.1, stipulation (a) | Xiang et al.'s prior is also pooled from one response per participant, the most likely of the five images, and so is a spread of individual choices rather than any listener's prior. Xiang et al. raise this caveat themselves (their §2.1.2), and they report that a slider task gave nearly uniform priors on the same image sets. | Xiang et al.'s prior is also pooled from one response per participant, and so is a spread of individual choices rather than any listener's prior, a caveat they raise themselves (§2.5). |
| BL-3h | §4.2.1, the exposure ensemble | in Xiang et al.'s design no participant saw both adjectives of an image set. | in Xiang et al.'s design no participant saw both adjectives of an image set (§1.7.4). |

**Section 5: what stays, with its pointer.**

| | Site | Was | Now |
|---|---|---|---|
| BL-7a | §5.1.4 | - **One formal account.** Vickers (1989, pp. 6–8) gives one formal account of such a distinction, for assertions judged on finite observations.[^supervaluation] An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse, and an assertion with a boundary case becomes affirmative or refutative as the boundary is excluded or included. | - **Two formal accounts.** Vickers's (1989) affirmative and refutative assertions and supervaluation (Chierchia, 2010) each give a formal account of such a distinction (§1.8). What follows uses Vickers's terms, and no choice is made between the two accounts. |
| BL-7b | §5.1.4, footnote `supervaluation` (deleted) | [^supervaluation]: Supervaluation gives another account. A vague predicate has a positive extension, a negative extension and a gap between them, and a statement is definitely true when it is true on every way of making the context fully precise (Chierchia, 2010, pp. 118–119). What is not false is then not thereby definitely true, and a case in the gap is neither. The two accounts treat negation differently. Under supervaluation negation is classical on each way of making the context precise, so a tautology is definitely true even where the predicate has no stable value. On Vickers's account negation turns an affirmative assertion into a refutative one (1989, p. 8), so the negation of what can be affirmed is not itself something that can be affirmed. No choice is made between the two here. | *(deleted)* |
| BL-11b | §5.2.1 | because they remain keyed to an alternative set at the utterance and are defeasible within the trial. | because they remain keyed to an alternative set at the utterance and are defeasible within the trial (§1.6). |
| BL-9d | §5.2.4, locality | whose transfer to units with different profiles is untested (§3.4). | whose transfer to units with different profiles is untested (§§2.3, 3.4). |
| BL-8c | §5.2.4, complexity | and so bounds the work done at a level;[^localcomplexity] the complexity argument asks | and so bounds the work done at a level, as locality conditions do in other literatures (§2.3); the complexity argument asks |
| BL-10b | §5.2.6 | - **The symmetry problem** (Katzir, 2007, pp. 672–674) does not arise here. For Katzir, *all* and *some but not all* are two alternatives of *some*. Denying both contradicts the utterance, only an ignorance inference follows, and one of the two has to be excluded from the set. | - **The symmetry problem** (§1.6) does not arise here. |
| BL-1c | §5.3.1 | Atomicity here follows the definition by Chierchia (2010, pp. 120–122): a property's atoms are stable when they are its atoms in every precisification of the context, and unstable otherwise. | Atomicity here follows Chierchia's (2010) definition of stable and unstable atoms (§1.8). |
| BL-5a | §5.3.3 | (§3.4), not on antonymy.[^totalpartial] | (§3.4), not on antonymy. The literature on such pairs is divided (§1.7.3). |
| BL-6a | §5.3.4, the gap | - **The gap.** Of the four corners of the square of opposition, *all*, *some*, *no* and *not all*, the last, the O corner, is not lexicalized as one word, in the quantifiers or in the other categories that have such a square (Horn, 1972, as reported by Katzir & Singh, 2013). | - **The gap.** The O corner of the square of opposition, *not all*, is not lexicalized as one word (§1.7.2). |
| BL-6b | §5.3.4, beside Horn's account | - **Beside Horn's account.** For Horn the O corner need not be lexicalized because *some* implicates it. By the same reasoning *some* need not be lexicalized if the O corner is, and the tie is broken by counting negations: of two inventories that cover the same ground, the one with fewer negations is lexicalized (Katzir & Singh, 2013). That takes as given which corners are the negative ones. | - **Beside Horn's account.** Horn's account, with its tie-break by counting negations (§1.7.2), takes as given which corners are the negative ones. |
| BL-5b | §5.3.3, footnote `totalpartial` (deleted) | [^totalpartial]: Rotstein and Winter (2004, pp. 259, 265, 280) propose that a pair of a total and a partial adjective, such as *dry* and *wet*, is complementary only by default. The total adjective's standard is fixed at the lower bound of the partial adjective's scale, the partial adjective's standard can lie anywhere on that scale, and in some contexts an object is neither: a moist towel may be deemed neither wet nor dry. Kennedy and McNally (2005, p. 359) hold the opposite for such pairs: *the door is not open* entails *the door is closed*. | *(deleted)* |
| BL-8d | §5.2.4, footnote `localcomplexity` (deleted) | [^localcomplexity]: That a locality condition serves to bound computation has precedent in three lines of literature. In syntax, locality conditions are motivated by efficient computation. Subjacency is given a functional source in the parser (Berwick & Weinberg, 1984, as reported by Smith, 1986, pp. 224–225). Chomsky (2008, pp. 138, 143) derives the Phase Impenetrability Condition from minimal computation, since material once transferred need not be looked back at, and takes binary Merge to follow, arguably, from a restriction of computational resources. In cognitive science, restricted access to information is a condition of tractable computation. Encapsulated modules are fast because they consult limited information (Fodor, 1983, p. 70). In a nearly decomposable hierarchy, each subsystem's short-run behaviour is approximately independent of the others' (Simon, 1962, p. 474). Cognitive models are required to be tractable (I. van Rooij, 2008), and for predictive processing tractability depends on the structure of the model and on the number of competing hypotheses per level (Kwisthout & van Rooij, 2020). In probabilistic inference, a network's local structure is what makes exact inference efficient: each node computes from the messages of its neighbours (Pearl, 1988, pp. 145–146; Lauritzen & Spiegelhalter, 1988). Bogacz (2017) states his two locality constraints as conditions of biological plausibility (§2.2). How the senses of "local" in these literatures relate to his is not examined here. | *(deleted)* |
| BL-1d | §5.3.4, footnote `countmeasure` | [^countmeasure]: A precedent for a difference of this kind is Chierchia (2010). Counting requires a property with stable minimal entities, "the same ones in every precisification" (p. 122), and numerals presuppose such a property (p. 124). Measuring does not: with a property whose atoms are vaguely specified, "we don't know what to count, not even in principle (although we will of course be able to measure)" (p. 118). The comparison takes | [^countmeasure]: A precedent for a difference of this kind is Chierchia's (2010) contrast between counting, which requires stable atoms, and measuring, which does not (§1.8). The comparison takes |

**Open tasks of round BL.**

| Task | What | Waits for |
|---|---|---|
| BL-A | Apply the fifty-three edits above; re-derive the table of word allocation and Section 1's target | The user's word; Q122 and Q123 if the user changes either |
| BL-13 | Cost: restore or drop the eight entries; the lead of §6.3 declared in §1.6 item 4 | Q120 |
| BL-14 | Look into whether §3.6's remark on the Jacobian and §3.2's "log-odds is the standard coordinate for a proportion" need a source. First reading: the former is a mathematical fact and needs none, though the notebook cites MacKay (1998) for it; the latter is a claim about practice, and either gains a source or is reworded as the paper's own reason | The agent, then the user |
| BL-15 | Look into whether §6.5's "multidimensional semantics with sharp lexical boundaries" needs a source. First reading: it states a limit of the architecture and asserts nothing of a literature, so it needs none unless the paper wants to say which predicates are multidimensional | The agent, then the user |
| BL-16 | §§1.1 and 1.2 carry no citation in their entries. `background_sections.md` cited Chierchia (2017), Franke (2011), Frank and Goodman (2012), Goodman and Stuhlmüller (2013) and Goodman and Frank (2016) there. Held: Grice (1975), Sauerland (2004), Geurts (2010, ch. 1), Frank and Goodman (2012), Goodman and Frank (2016), Chierchia et al. (2012). Not held: Chierchia (2017), Franke (2011), Goodman and Stuhlmüller (2013) | Done with BL-17, since both rewrite §1.1 |
| BL-17 | Rework §1.1 for the widened explanandum; add §1.0 if needed (plan below) | Q124 |
| BL-18 | *Contrary* and *contradictory*: §4.2.1 uses "contraries" undefined. A definition belongs in §1.7.2 and wants a source the paper holds | The user |
| BL-19 | Bogacz and Gurney (2007) and Lewis and Bastiaansen (2015) are listed and cited nowhere; `background_sections.md` cited them in what became §2.4 | The user |

**BL-17, a plan for §1.0 and §1.1 (Q124).** §1.1 is headed "Scalar implicature and the target
explanandum", and its fifth entry defines the paper's explanandum as where belief mass settles relative to
the *all* region. Three things have since changed. The headline criterion is the mode's position, not mass
(§4.1.2). The evaluation has a second object, the absolute gradable adjectives (§4.2). And Section 5
addresses two further patterns, the gap between antonyms and the unlexicalized O corner. The plan:

- **§1.0, "The explananda".** One short subsection that says what Section 1 is about. The object is scalar
  resolution (§0). Four patterns of it are established in the literature, and each is named with the
  subsection that reports it: the implicature of *some* (§1.1), with its weak dependence on the prior
  (§1.3.1); endpoint-oriented thresholds in absolute adjectives (§§1.7.3–1.7.4); degrees that neither
  member of an antonym pair is true of (§1.7.3); and the unlexicalized O corner (§1.7.2). The first two are
  evaluated in §4 and the last two are the subject of conjectures in §5, and §1.0 says so by pointer only.
  It then names the questions the literature leaves open about what computes these patterns (§§1.2–1.6,
  1.8).
- **§1.1, retitled "Scalar implicature".** It keeps the entries on the inference, the prejacent, the
  Gricean account, the two inferences and the lexical alternative, each with its citation (BL-16). The
  entry that defines the explanandum moves to §1.0 and is restated for the four patterns. The entry on the
  evaluation criteria describes the design, so under Entry 8 it shrinks to one sentence and a pointer to
  §4.1.2.
- **Whether §1.0 is needed.** The alternative is to widen §1.1 in place. The agent recommends §1.0: the
  patterns are reported in four different subsections, and a reader meets the adjectives in §1.7 with no
  earlier statement that they are an explanandum.

**Questions.**

- **Q120 (open).** Restore the eight citations in §§6.3–6.4, or drop the entries and reword? Explained
  above; the agent recommends restoring, with the sources to be supplied.
- **Q122.** Is §1.4 divided as proposed, in four?
- **Q123.** Does atomicity sit in §1.8 with supervaluation, or in §1.7?
- **Q124.** Is the plan for §1.0 and §1.1 the one to draft?

### 18.3 Q120 and Q122–Q124 ruled; §1.0, §1.1, §1.2 and the cost citations specified (the user, 2026-10-02)

> Q120: restore.
> Q122: approved.
> Q123: approved.
> Q124: approved.

**Rulings (R2-153).**

- **Q120, closed: restore.** §§6.3–6.4 regain their citations and the footnote approved on 2026-09-24, and
  §1.6 item 4 declares bounded optimality and resource-rational analysis (BL-13, below).
- **Q122, closed.** §1.4 is divided in four, as §18.2 specifies.
- **Q123, closed.** Atomicity sits in §1.8, after supervaluation.
- **Q124, closed.** A new §1.0, "The explananda", and §1.1 retitled "Scalar implicature" (BL-17, below).
  BL-16, the citations of §§1.1–1.2, is specified with it.

No ruling says to apply. The seventy-two edits of §§18.2–18.3 wait for the user's word (task BL-A).

**BL-13, how the restoration differs from the wording of 2026-09-24.**

- *The lead keeps its sources, less one.* Frank and Goodman (2012) is not cited for cost: the paper has no
  cost term (read in the held copy). RSA's cost is cited to Goodman and Frank (2016, p. 822, Box 1).
- *One sentence returns with its citation.* The outline has no sentence that Kauffman (2005) could attach
  to, so the sentence on the cross-trial proxy reaching the fixed point as an eigenform is restored
  (BL-13e).
- *The footnote* is the approved one with the dashes replaced by commas and "Appendix G" by "nb appdx. G".
  The notebook has Eq. (G2).
- *Marks.* Seven citations carry **[verify]** at their first occurrence: Russell and Subramanian (1995),
  Griffiths et al. (2015), Rosen (1985), Kauffman (2005), Turing (1936), Wolpert (2008) and Hofstadter
  (1979). None was read against its text, and none is held. Abramsky et al. (2026) carries no mark: the
  agent read it on 2026-09-24 from the user's reading list (`agent/history.md`), though the file is not in
  `agent/literature/`, and no page is cited.

**BL-16 and BL-17, the sources read.** Every citation added to §§1.1–1.2 is from a held copy:

| Claim | Source and place |
|---|---|
| The implicature is a default that contextual assumptions defeat | Levinson (2000, p. 16, his (3b); p. 42) |
| Explicit and implicit cancellation | Geurts (2010, p. 19), reporting Grice |
| The maxim of Quantity | Grice (1975, pp. 45–46) |
| The derivation for *some* and *all* | Katzir (2007, p. 672) |
| The weak inference first, the strong by a further step | Sauerland (2004, pp. 383, 388); Chierchia et al. (2012, p. 2300), who name it the epistemic step after Sauerland and say it "does not follow from Gricean maxims and logic alone" |
| Implicature derived within grammar, by exhaustification | Chierchia et al. (2012, pp. 2297, 2300) |
| Gazdar against multiplying lexical ambiguities | Chierchia et al. (2012, p. 2309), as reporting work; Gazdar (1979) is not held |
| A pragmatic account preferred where it covers the same facts | Geurts (2010, p. 16), on Grice's Modified Occam's Razor |
| RSA's equations | Goodman and Frank (2016, pp. 819–820, their Eqs. 1–4); the cost term is their Box 1 (p. 822) |
| The reasoning that lowers the stronger state | Goodman and Frank (2016, pp. 820–821, a reference game; pp. 823–824, *some*) |
| Reference games | Frank and Goodman (2012) |
| Tasks that vary the speaker's knowledge | Goodman and Stuhlmüller (2013), as reported by Goodman and Frank (2016, pp. 823–824); not held |

Chierchia (2017) and Franke (2011), which `background_sections.md` cited here, are not used: neither is
held, and the held sources cover the claims. Their entries, and Goodman and Stuhlmüller's (cited at second
hand), stay in the list; whether the first two are dropped is the user's to say (task BL-19 takes them in).

**BL-17, what changes beyond citations.**

- §1.0 is new: the four patterns, which sections evaluate or conjecture on them, the explananda as graded,
  and a map of Section 1.
- §1.1's entry "Define the paper's explanandum as graded", which speaks of belief mass, is deleted; §1.0
  restates it for all four patterns without naming a read-out.
- §1.1's entry on the evaluation criteria shrinks to a pointer (Entry 8). Its last sentence, that meeting a
  criterion does not establish the mechanism or the trajectory, is said nowhere else, so it moves to §4.1.2
  (BL-17d).
- §1.1's "ignorance inference" and "scalar inference" become the weak (primary) and strong (secondary)
  inferences, the sources' terms. The weak inference is said to be compatible with ignorance; it is not
  itself an inference of ignorance.

**The edits.** Nineteen, validated with the fifty-three of §18.2 as one sequence of seventy-two against the
outline at 3d16f25. With all of them, Section 1 goes from 5,242 to 6,921 words, Section 2 from 2,798 to
3,341, Section 3 from 4,761 to 4,721, Section 4 from 7,908 to 7,754, Section 5 from 6,637 to 5,968 and
Section 6 from 2,605 to 2,771; the outline from 30,779 to 32,304.

**BL-17 and BL-16: §1.0, §1.1 and §1.2.**

| | Site | Was | Now |
|---|---|---|---|
| BL-17a | new §1.0; §1.1 retitled | ## 1.1 Scalar implicature and the target explanandum | ## 1.0 The explananda ⏎⏎ - State what Section 1 reports. The object is scalar resolution, the selection of a value on a scale (§0). Four patterns of it are established or disputed in the literature: ⏎   1. **The implicature of *some*.** *Some* is resolved outside the region of *all* (§1.1), and the resolution depends on the listener's prior less than a Bayesian baseline predicts (§1.3.1). ⏎   2. **Endpoint-oriented thresholds.** The thresholds of absolute gradable adjectives lie at or near an endpoint of their scale, and such adjectives are interpreted towards it (§§1.7.3–1.7.4). ⏎   3. **Degrees that neither antonym is true of.** Whether a pair of antonymous absolute adjectives divides its scale without remainder is disputed (§1.7.3). ⏎   4. **The unlexicalized O corner.** Of the four corners of the square of opposition, *not all* has no single word (§1.7.2). ⏎ - The first two patterns are evaluated in §4.1 and §4.2. The third arises in §4.2's data and, with the fourth, is the subject of conjectures in §5. ⏎ - Define the explananda as graded. The evaluations ask where on the scale a belief settles and whether it has moved, not whether a reading is present or absent (see §§4.1.2 and 4.2.0). ⏎ - The rest of Section 1 reports what the literature holds about what computes these patterns: the probabilistic account and its liabilities (§§1.2–1.3), the grammatical account (§1.4), the classification that divides the two (§1.5), the alternatives both use (§1.6), the scales over which the patterns are stated (§1.7), and the status of a statement that is not false (§1.8). ⏎⏎ ## 1.1 Scalar implicature |
| BL-16a | §1.1, first entry | - The inference from *some \(P\)* to *not all \(P\)* is systematic but defeasible. It should not be | - The inference from *some \(P\)* to *not all \(P\)* is systematic but defeasible (Levinson, 2000, pp. 16, 42): it can be cancelled explicitly, by a rider, or implicitly, by the context (Geurts, 2010, p. 19, after Grice). It should not be |
| BL-16b | §1.1, the Gricean account | the listener may infer that *all* is not assertable. | the listener may infer that *all* is not assertable (Grice, 1975, pp. 45–46, for the maxim of Quantity; Katzir, 2007, p. 672, for the derivation with *some*). |
| BL-16c | §1.1, the two inferences | - Distinguish the ignorance inference, in which the speaker does not know that all, from the scalar inference, in which the speaker believes that not all. Grammatical accounts treat the latter as exhaustification rather than ordinary mind-reading. | - Distinguish the two inferences this account yields. The reasoning by itself gives the weak, or primary, inference that the speaker does not believe that all, which is compatible with the speaker's ignorance. The strong, or secondary, inference that the speaker believes that not all needs a further step, the epistemic step, which the maxims do not supply (Sauerland, 2004, pp. 383, 388; Chierchia et al., 2012, p. 2300). Grammatical accounts derive the strong inference by exhaustification and not by reasoning about the speaker (Chierchia et al., 2012, pp. 2297, 2300; §1.4). |
| BL-17b | §1.1, the entry that defines the explanandum (moved to §1.0) | - Define the paper's explanandum as graded. The evaluation asks where belief mass settles relative to the *all* region and whether it moved away from that region. | *(deleted)* |
| BL-17c | §1.1, the entry on the evaluation criteria | - Explain the evaluation criteria (see §4.1.2; nbtc 4, Parts C and D). Each read-out has a position criterion and a shift criterion. The mode position criterion, the headline, tests for implicature; the mode shift criterion tests for the signature of strengthening. The mass position and mass shift criteria are stated on the normalized read-out, for comparison with RSA. Meeting a criterion does not by itself establish the mechanism or the trajectory by which the implicature was reached. | - How the paper tests for the implicature, and for strengthening as a mechanism that would produce it, is stated in §4.1.2 (nbtc 4, Parts C and D). |
| BL-17d | §4.1.2, the entry on the conjunctions | and a downward mass shift can leave *all* the most probable single state. | and a downward mass shift can leave *all* the most probable single state. Meeting a criterion does not by itself establish the mechanism or the trajectory by which the implicature was reached. |
| BL-16d | §1.1, the lexical alternative | - Address the lexical alternative. A default meaning of *some but not all* is inadequate because cancellation and embedded readings require a mechanism that preserves the weak meaning and determines where enrichment applies. | - Address the lexical alternative, on which *some* is ambiguous and means *some but not all* on one of its readings. Gazdar argued that multiplying lexical ambiguities misses a generalization (as reported by Chierchia et al., 2012, p. 2309), and where a pragmatic account covers the same facts it is preferred, since it derives from general principles what a lexical account stipulates (Geurts, 2010, p. 16, on Grice's Modified Occam's Razor). An account has in any case to preserve the weak meaning, for cancellation, and to determine where enrichment applies, for embedded readings (§1.4). |
| BL-16e | §1.2, first entry | - RSA formalizes pragmatic interpretation as Bayesian inversion of a speaker model: | - RSA formalizes pragmatic interpretation as Bayesian inversion of a speaker model (Goodman & Frank, 2016, pp. 819–820; the utterance cost is a refinement of the speaker's utility, their Box 1, p. 822): |
| BL-16f | §1.2, how the implicature arises | Hearing *some* consequently reduces the posterior probability of that state. | Hearing *some* consequently reduces the posterior probability of that state (Goodman & Frank, 2016, pp. 820–821, for the reasoning in a reference game, and pp. 823–824 for *some*). |
| BL-16g | §1.2, RSA as a baseline | It has captured pragmatic effects in reference games and knowledge-sensitive implicature tasks. | It has captured pragmatic effects in reference games (Frank & Goodman, 2012) and in implicature tasks that vary what the speaker knows (Goodman & Stuhlmüller, 2013, as reported by Goodman & Frank, 2016, pp. 823–824). |

**BL-13: cost.**

| | Site | Was | Now |
|---|---|---|---|
| BL-13a | §1.6 item 4 | resource-rational analysis (Lieder & Griffiths, 2020). | bounded optimality, on which a program is optimized against its cost from outside, by its designer or architecture (Russell & Subramanian, 1995) **[verify]**; resource-rational analysis, which brings the costs of a computation into a computational-level analysis (Griffiths et al., 2015 **[verify]**; Lieder & Griffiths, 2020). |
| BL-13b | §6.3, the lead | - Neo-Gricean pragmatics, Relevance Theory, and RSA all assign a role to cost. The relevant question | - Neo-Gricean pragmatics (cf. Horn, 1984; Levinson, 2000), Relevance Theory (cf. Sperber & Wilson, 1995), and RSA (cf. Goodman & Frank, 2016, p. 822) all assign a role to cost (§§1.2, 1.6). The relevant question |
| BL-13c | §6.3, the anticipated state | would require an anticipated future state. The system contains no such anticipatory mechanism. | would require an anticipated future state: a system can be driven by an anticipated future state, not by an actual one (Rosen, 1985 **[verify]**; Abramsky et al., 2026). The system contains no such anticipatory mechanism. |
| BL-13d | §6.3, the fixed point | except at a fixed point satisfying \(C=\mathrm{cost}(\text{dynamics given }C)\). | except at a fixed point satisfying \(C=\mathrm{cost}(\text{dynamics given }C)\).[^selfref] |
| BL-13e | §6.3, the cross-trial proxy | provided that a halting signal is available (§6.2). | provided that a halting signal is available (§6.2). Iterated, it reaches the fixed point as an eigenform (Kauffman, 2005) **[verify]** if the map is a contraction; without one, convergence is not guaranteed. |
| BL-13f | §6.3, the nearest position | - Bounded optimality and resource-rational analysis optimize a computation against externally represented costs. | - Bounded optimality (Russell & Subramanian, 1995) and resource-rational analysis (Lieder & Griffiths, 2020) optimize a computation against externally represented costs (§1.6). |
| BL-13g | §6.4 | - Resource-rational analysis does not contradict this point. | - Resource-rational analysis (Griffiths et al., 2015; Lieder & Griffiths, 2020; §1.6) does not contradict this point. |
| BL-13h | Section 6, a footnote restored | Its algebra and empirical consequences remain to be developed (§5.4). | Its algebra and empirical consequences remain to be developed (§5.4). ⏎⏎ [^selfref]: The argument does not rest on the classical limits of self-reference, namely Gödel's incompleteness theorems, the undecidability of halting (Turing, 1936) **[verify]**, or the physical limits on self-prediction (Wolpert, 2008) **[verify]**, which concern systems in general. The dynamics here are predictable from outside to within constants (nb appdx. G, Eq. G2), and the argument needs only the weaker, temporal premise. For self-reference treated as a process unfolding in time and not as paradox, see Hofstadter (1979) **[verify]** and Abramsky et al. (2026). |

**Sources wanted, to clear the seven marks.**

| Work | Claim to check |
|---|---|
| Russell, S., & Subramanian, D. (1995). Provably bounded-optimal agents. *Journal of Artificial Intelligence Research, 2*, 575–609 | A program is optimized against its cost from outside, by its designer or architecture, not by the running program |
| Griffiths, T. L., Lieder, F., & Goodman, N. D. (2015). Rational use of cognitive resources: Levels of analysis between the computational and the algorithmic. *Topics in Cognitive Science, 7*(2), 217–229 | Resource-rational analysis brings the costs of computation into a computational-level analysis |
| Rosen, R. (1985). *Anticipatory systems: Philosophical, mathematical and methodological foundations*. Pergamon Press | A system can be driven by an anticipated future state, not an actual one |
| Kauffman, L. H. (2005). EigenForm. *Kybernetes, 34*(1/2), 129–150 | An eigenform is the fixed point that a recursive process reaches |
| Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society, s2-42*(1), 230–265 | The undecidability of halting |
| Wolpert, D. H. (2008). Physical limits of inference. *Physica D, 237*(9), 1257–1281 | Physical limits on a system's prediction of itself |
| Hofstadter, D. R. (1979). *Gödel, Escher, Bach: An eternal golden braid*. Basic Books | Self-reference treated as a process unfolding in time |

Abramsky et al. (2026), *Royal Society Open Science, 13*, 261059, would let the two places it is cited
carry a section number.

**Open tasks of round BL after this section.** BL-A (apply the seventy-two edits and re-derive the table of
word allocation). BL-14 and BL-15 (to look into: whether a source is needed). BL-18 (*contrary* and
*contradictory* defined in §1.7.2, from a held source). BL-19 (the entries listed and cited nowhere: Bogacz
and Gurney, 2007; Lewis and Bastiaansen, 2015; and, after this section, Chierchia, 2017, and Franke, 2011).
The seven marks, each cleared when its source is supplied.

### 18.4 Franke et al. (2016) listed as a task; the seventy-two edits applied (the user, 2026-10-02)

> good. Before you apply, list Franke(2016) which we dropped earlier for the elicitation point as an open task. We want to look more closely at what he claimed and see if we want to incorporate the claim into section 2.

**Rulings (R2-154).**

- **BL-20 is opened** (below).
- **Applied.** "Before you apply" is taken as the user's word to apply once the task is listed. The
  seventy-two edits of §§18.2–18.3 are in `integrated_outline.md` at commit fb3c3a2. BL-A is closed.

**BL-20 (open). Franke et al. (2016) and the elicited prior.**

- *What was dropped.* §§1.3 and 2.5 cited it for "an elicited prior varies with the method that elicits
  it". The paper does not say that, and the citation was dropped from both places at R2-140 (§17.59,
  commit 247d784). §2.5's clause now rests on §1.3's own computation and is limited to one set of items.
  The entry is not in the reference list.
- *What the record already holds about the paper* (§17.56, finding 1, from the authors' copy). It compares
  three measures of a subjective belief: slider ratings, a give-a-number task, and a choice between two
  intervals. It models each task's responses as generated from one latent belief through a link function
  of that task, reports two places where the model misfits, and concludes that "mean slider ratings are
  consistent with other measures of subjective belief, namely from give-a-number and paired comparison
  tasks" (p. 6 of the authors' copy). The record is confirmed: *Proceedings of the 38th Annual Conference
  of the Cognitive Science Society*, pp. 2669–2674.
- *Where else it now appears.* Xiang et al. (2022, pp. 19–20) lean on it for their own prior. They liken
  their task to its give-a-number task, report that its give-a-number measures "are at least consistent
  with the measures from the other two tasks", and then report that their own slider task, a version of
  its mean slider rating task, gave largely uniform priors. §2.5 carries the last of these since BL-3c.
- *What to look into.* (i) Exactly what the paper claims: consistency of the three measures under a
  common latent belief, and how strong that claim is given the two misfits. (ii) Whether the claim belongs
  in Section 2, where it would stand against §2.5's evidence that an elicited prior varies with the task
  (§1.3's computation on Degen et al.'s items; Xiang et al.'s slider result), so that §2.5 reports both
  sides. (iii) Whether the link-function idea, one belief read through a task-specific response function,
  bears on §2.5's position that an elicited response is filtered through a decision and response process.
- *Source.* Not in `agent/literature/`. The earlier reading was of the authors' open copy, kept in a
  session cache outside the repository. The paper is to be read again in a copy the user supplies, and a
  citation, if one is added, is taken from that copy.

**The table of word allocation, re-derived.** By the method of §§17.54–17.55: each section is counted from
its heading to the next, with subheadings and footnotes and without the reference list, and each target is
the section's share of a total of 20,000 words, rounded to ten. The user allowed Section 1's budget to
rise (§18.2); keeping the rule and the total raises it by the section's growth.

| Part | Was: outline, target | Now: outline, share, target |
|---|---|---|
| Section 0 | 817, 530 | 830, 2.6%, 510 |
| Section 1 | 5,234, 3,400 | 6,924, 21.4%, 4,280 |
| Section 2 | 2,810, 1,830 | 3,343, 10.3%, 2,070 |
| Section 3 | 4,759, 3,100 | 4,723, 14.6%, 2,920 |
| Section 4 | 7,907, 5,140 | 7,756, 24.0%, 4,810 |
| Section 5 | 6,622, 4,310 | 5,970, 18.5%, 3,690 |
| Section 6 | 2,602, 1,690 | 2,773, 8.6%, 1,720 |
| Total | 30,751, 20,000 | 32,319, 20,000 |

The previous "outline" column was measured at commit 007b52e; the outline had since changed by the edits
of §§17.56–17.69, so it stood at 30,793 by this count before the present edits. The total of 20,000 is now
62 per cent of the outline's length.

**Checks on the applied outline.** Every anchor occurred once before any change was made, and the sequence
applied in order. The file was read back and equals the text built. Nineteen footnotes are each defined
and used once; `supervaluation`, `totalpartial` and `localcomplexity` are gone and `selfref` is new. Every
pointer to a subsection of Section 1 names a heading that exists. The notebook points only to §§4–6 of the
paper, whose numbers did not change. Seven **[verify]** marks stand, all on the restored citations of
§18.3.

**Open tasks of round BL.** BL-14 and BL-15 (whether a source is needed). BL-18 (*contrary* and
*contradictory*). BL-19 (entries cited nowhere: Bogacz & Gurney, 2007; Lewis & Bastiaansen, 2015;
Chierchia, 2017; Franke, 2011). BL-20 (Franke et al., 2016). The seven marks.

### 18.5 BL-14 and BL-15: is a citation needed? (the user, 2026-10-02)

> Let's look at Bl-14 and Bl-15 first. What do you say about there need for citation?

**Ruling (R2-155).** The agent's assessment, with wording proposed. Nothing is applied (Q125).

**BL-14. Three sentences, which differ.**

1. *§3.6: "as a density in \(s\), \(q\)'s mode would move by the logit map's Jacobian."* No citation is
   needed. It is a fact of calculus that a reader can check in a line, and the argument is the paper's own.
2. *§3.2: "log-odds is the standard coordinate for a proportion."* This is not an argument of the paper's.
   It is an appeal to what is standard, and nothing supports it. The one source held on the matter says
   otherwise: MacKay (1998, p. 77) calls the probability simplex "the traditional choice" and argues for
   the softmax basis against it. The clause should not stand as it is. It can be cut, since the first
   motive (the threshold as a log-gain) stands alone, or replaced by a reason the notebook already gives
   and the outline does not: over \(\zeta\) every Beta prior has its mode inside the scale, and over \(s\)
   several of the evaluation's priors have none or have it at an endpoint (nbtc 4, Part D).
3. *§3.6: "The mode is read over \(\zeta\), a stipulation motivated by the grid's measure being uniform in
   \(\zeta\)."* The outline gives one of the notebook's two grounds for this stipulation and omits the
   stronger. Under Entry 10 the ground of a stipulation belongs to the paper. The omitted ground is the
   paper's own argument, and its general form is MacKay's result that in the softmax basis the most
   probable point of a Dirichlet is its mean (p. 80), which the notebook cites.

*Where MacKay would be cited, if at all.* Not for the Jacobian. He is the source for a property of the
construction's own approximation: the delta keeps a mode (§2.2, step 8), and "maximum a posteriori
optimization of parameters and the Laplace approximation for the marginal likelihood are both
basis-dependent methods" (p. 77, abstract; "it is well known that the location of the maximum of a density
\(f\) is not invariant with respect to a non-linear reparameterization", same page). That is a statement of
the literature about the method the paper builds on, and the paper's headline criterion is a mode. One
sentence in §2.2 would declare it, and §3.6 would then state a divergence the background has prepared.
This is optional: the argument holds without it.

**BL-15. §6.5: "not compatible with multidimensional semantics with sharp lexical boundaries".** No
citation is needed: the sentence states a limit of the architecture and asserts nothing of a literature.
What it lacks is a definition. "Multidimensional semantics" names no notion the outline has introduced, and
the term has another sense in a source the outline uses: Chierchia et al. (2012, p. 2298) call sentence
meaning "a multidimensional phenomenon" because it involves the computation of alternatives. The notebook
means a predicate over \(d\) jointly inferred degree scales (nbtc 3 §9.3) and gives the reason for the
limit: a grid over \(d\) scales costs \(K^d\) nodes, and the parametric representations that avoid the cost
cannot represent sharp exclusions. The outline's sentence should say that. A source would be needed only
if the paper went on to say which predicates of a language are multidimensional, which it does not.

**Proposed edits.** Anchors checked against the outline at fb3c3a2.

| | Site | Was | Now |
|---|---|---|---|
| BL-14a | §3.2, the coordinate | and log-odds is the standard coordinate for a proportion. | and in \(\zeta\) every Beta prior has its mode inside the scale, which the mode criteria need (§3.6). |
| BL-14b | §3.6, the mode read over \(\zeta\) | The mode is read over \(\zeta\), a stipulation motivated by the grid's measure being uniform in \(\zeta\) (nbtc 4, Part D). | The mode is read over \(\zeta\), a stipulation, since a mode depends on the coordinate it is read in (§2.2). Two reasons motivate \(\zeta\). The grid's measure is uniform in it. And over \(\zeta\) every \(\mathrm{Beta}(\alpha,\beta)\) prior has its mode inside the scale, at the point where \(s\) equals its mean, the two-outcome case of MacKay's (1998, p. 80) result for the softmax basis; over \(s\) the flat prior has no mode, and the skewed and delta-like priors of §4.1.1 have theirs at an endpoint, which the logit coordinate excludes (nbtc 4, Part D). |
| BL-14c | §2.2, the delta and the Laplace approximation | A Laplace approximation can retain both a mode and a covariance (Friston et al., 2007). | A Laplace approximation can retain both a mode and a covariance (Friston et al., 2007). Where the mode lies depends on the basis in which the density is written: maximum a posteriori estimation and the Laplace approximation are both basis-dependent (MacKay, 1998, p. 77). |
| BL-15a | §6.5, architectural limits | - The architecture is not compatible with multidimensional semantics with sharp lexical boundaries in its current form (nbtc 3 §9.3). | - A predicate over several jointly inferred scales is compatible with the derivations, but a grid over \(d\) scales costs \(K^d\) nodes, and the parametric representations that would avoid that cost cannot represent sharp lexical exclusions. In its current form the architecture therefore does not reach predicates that are both multidimensional and sharply bounded (nbtc 3 §9.3). |

BL-14a and BL-15a are what the two findings require. BL-14b carries the notebook's second ground into the
paper. BL-14c is the optional declaration in the background.

**Question (Q125).** Which of the four are applied? The agent recommends all four; the least that answers
the two tasks is BL-14a and BL-15a.
