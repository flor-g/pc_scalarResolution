# Revision 2: reorganizing the integrated outline

This file is the procedure record for the second revision of the dissertation outline. Its target
is `thesis_outline/integrated_outline.md` ("the outline" below). **Every revision is specified here
first and does not reach the outline until the user approves it and says to apply it** (§1.1).
Line numbers cite the outline as it stood on 2026-09-27, before any change.

Opened 2026-09-27. The first round covers the two background sections and the introduction; the
revision of Sections 3–6 is a later round.

**Status at a glance**

| Block | Tasks | Status |
|---|---|---|
| §2 Composition guide | CG1–CG5 | **Applied 2026-09-27** to `agent/composition guide.md` (the only file this round has changed) |
| §3 Section 0, Introduction | IN1–IN5 | IN1 titles, IN3 and IN4 approved (Q2, Q9); the rest specified |
| §4 Section 1 | S1-1–S1-7 | Specified; awaiting approval |
| §5 Section 2 | S2-0–S2-6 | S2-6 approved (R2-2–R2-5); the rest specified, awaiting approval. User ruling R2-1 (2026-09-27): the background is faithful to the literature; divergences go to Section 3 |
| §6 Pointers | P1 | Specified; applied after §§3–5, re-checked after Section 3's round |
| §7 Language sweep | L1–L4 | L4 approved (R2-5); the rest specified. Applied last. User ruling R2-2 (2026-09-27): the four terms are qualified before the footnote (L4) |
| §8 Section 3 intake | — | Holding list for content moved out of Section 2 |
| §9 Questions for the user | Q1–Q13 | All answered, 2026-09-27 |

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

`background_sections.md` and `sections_3-6.md` are not edited by this revision either; whether
they are retired now that the integrated outline exists is Q11.

### 1.2 Task identifiers and status

Tasks carry the prefix of their block: **CG** (composition guide), **IN** (Section 0), **S1-**
(Section 1), **S2-** (Section 2), **P** (pointers), **L** (language). A task's status is one of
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
- Every new citation is in the dissertation's reference list, which is
  `background_sections.md`'s (`agent/agent.md` §2, coupling 11); the outline names that list as
  authoritative (line 3).

### 1.6 New citations

Works proposed below that are **not yet in the reference list** are marked **[verify]**. Four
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

> The thesis of this dissertation is that scalar resolution can be modelled under the locality
> constraint of predictive coding, which then generates the structure of our present architecture; that
> in such an architecture scalar resolution is not a single feedforward pass but a joint
> settlement of the situation and utility states once the lexical state is clamped; and that
> scalar implicature can arise from that settlement as an algorithmic-level peculiarity, without
> explicit within-trial competition among alternatives.

The wording is the user's to settle (Q2). It must keep C10's scope qualifications: "at this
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
- Since no better alternative is available, the dissertation adopts the three-level distinction.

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

**Checked against the source, 2026-09-27** (`agent/Chierchia_scalarimplicature_2012.pdf`, pp.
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

**Terminology hazard (agent addition, Entry 5).** In this literature "local" means *embedded* or
*subsentential* ("locally exhaustified", line 101). In this dissertation, "locality" is Bogacz's.
Section 1.4 should say *embedded* throughout, and line 101's "locally exhaustified" becomes
"exhaustified at the embedded site".

### S1-2. Section 1.4: prior-independence and what fixes "coherence" and "adds information" (user, 2026-09-27; position taken, Q4)

Site: after line 102 ("…does not depend on the listener's current probabilistic beliefs about the
world"), which states the claim the discussion interrogates.

**The question, as posed by the user.** Grammatical accounts present themselves as a priori, or
prior-independent. If the process avoids reference to a prior, what identifies "coherence", and
what identifies an interpretation that "adds information" (line 100)?

**Faithfulness (R2-1).** The chapter does not call itself a priori or prior-independent; its
words are **blind** to, and **encapsulated** from, contextual knowledge (S1-1). The subsection
reports the claim in those words, and "prior-independent" enters only as the dissertation's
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
conclusion. The one pointer it carries is to where the dissertation's proposal represents world
knowledge and lexical content in one contest (P1 row 1-9).

### S1-3. Section 1.5: the tension between grammatical accounts and standard RSA (user, 2026-09-27)

Site: after line 110 (the contested classification of scalar implicature) and before line 111
("The dissertation does not decide…").

**Content: the tension stated point by point.** Section 1.5 has so far named the dispute
abstractly. The tension between the two accounts is its concrete instance, and each point below
should refer back with a pointer rather than restate (cf. Sections 1.2 and 1.4):

| | Standard RSA | Grammatical accounts |
|---|---|---|
| Locus | After composition: recursive reasoning over whole-utterance alternatives (Goodman & Frank, 2016) | Inside composition: the operator O at logical form (Chierchia et al., 2012) |
| Embedding | No embedded implicature without added machinery, such as lexical uncertainty (Potts et al., 2016; Bergen et al., 2016 [verify]) | Embedded implicature is predicted wherever O can be inserted |
| World knowledge | Enters through the prior \(P(s)\) in \(L_0\) and \(L_1\) | Blind by design (S1-1); knowledge re-enters through contextual variables, coherence and plausibility (S1-2) |
| Alternatives | A set the modeller stipulates | Structurally generated (Katzir, 2007) |
| Output | A graded posterior | Discrete readings, one per insertion site |

Then one sentence on attempts to **combine** the two, so the reader does not take the tension to be
an either–or choice: grammatically generated readings as the hypothesis space of a probabilistic
choice (Franke & Bergen, 2020 [verify]); RSA over exhaustified meanings (Champollion et al., 2019
[verify]). The dissertation takes no side in the dispute (line 111 stands) and reserves its
position under Entry 3b.

### S1-4. Section 1.6: four questions about the alternatives set (user, 2026-09-27)

Site: lines 114–119. The subsection is **reorganized around the user's four questions**. Each
existing bullet is folded under the question it answers, so none is lost. The questions are posed
under the supposition the user states: *suppose scalar resolution involves an alternatives set*.

| Question | Existing bullets folded in | Proposals in the literature (candidates) |
|---|---|---|
| **(a)** Does the set have a minimum and a maximum cardinality? | Line 117 (Katzir; Fox & Spector) | Minimum: the prejacent and at least one stronger alternative, otherwise nothing is excluded; this is definitional for Horn (1972) and Gazdar (1979). Maximum: the agent knows of **no proposal that sets a numeric bound**. Katzir (2007) bounds the set by structural complexity, which makes it finite for a finite lexicon. The symmetry problem forces some restriction (Fox & Katzir, 2011 [verify]; Breheny et al., 2018 [verify]). Evidence that numerals compete with *some* (Degen & Tanenhaus, 2015 [verify]) shows sets larger than a two-member scale. In RSA the set is fixed by the modeller (Goodman & Frank, 2016). |
| **(b)** Does the set contain every lexical entry on the given scale? | — | On lexical-scale accounts every scale-mate is an alternative (Horn, 1972). Scalar diversity (van Tiel et al., 2016 [verify]) shows that implicature rates differ across scales, which is hard to reconcile with a uniform scale-wide set. Katzir (2007) derives alternatives by structure, not by scale, so the question lapses on his account. |
| **(c)** If not, by what process are the members selected? | Lines 116 (Rooth; Kratzer & Shimoyama), 117, 118 (Ronai & Xiang) | Focus and context (Rooth, 1985, 1992); structural substitution and complexity (Katzir, 2007); relevance (Fox & Katzir, 2011 [verify]); exposure-sensitive accessibility, as distinct from contextual relevance (Ronai & Xiang, 2024). |
| **(d)** Computing the set takes effort: what motivates a system to compute it? | Line 119 (Levinson) | Cooperation (Grice, 1975); speaker and hearer economy (Horn, 1984); defaults that spare recomputation (Levinson, 2000); an effort-and-effect trade-off, under which enrichment is derived only when relevant (Sperber & Wilson, 1995); processing cost measured for scalar implicature (Bott & Noveck, 2004 [verify]); resource-rational analysis (Lieder & Griffiths, 2020). |

The model's own position on (c) and (d) is **not stated in Section 1.6** (Entry 8). Line 118's
second sentence ("The present model can encode exposure across trials…") is cut to a pointer
(P1 row 1-11). Line 119's contrast with Levinson is proposal content and moves to Section 5.1's
*Status of the present gain* (§8 intake, item K12).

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
  are the rationals *k/n*, a finite set. A dense scale is an idealization, which bears on the
  granularity *n* (pointer to Section 3.3; P1 row 1-14).

Line 128 (continuous state representation) stays as the subsection's close, with a pointer
(P1 row 1-15).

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
   dissertation builds against (pointer to the notebook's definition of "the construction"; P1
   row 2-5).

### S2-4. Section 2.4: the challenges (user's goal 4)

**Must cover the user's three challenges, each with the current lines folded in:**

1. **No implementation-level specification.** The negative-firing-rate problem (line 207); which
   populations carry predictions and errors (Bastos et al., 2012; Keller & Mrsic-Flogel, 2018;
   Furutachi & Hofer, 2026), and the circuit proposals of line 184; connectomes do not reach a
   language system (line 208); the gap between theory and implementation (Spratling, 2013). Also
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

### S2-5. Section 2.5: elicitation, falsifiability, and stipulations (user's goal 5)

**The user's three questions, and what the literature offers on each:**

1. **Is elicitation a good choice for learning what happened during inference?** The available
   data are offline elicitation (truth-value judgements, slider ratings; e.g. Degen et al., 2015;
   Xiang et al., 2022) and online measures (response times: Bott & Noveck, 2004 [verify];
   visual-world eye-tracking: Huang & Snedeker, 2009 [verify]; event-related potentials:
   Nieuwland et al., 2010 [verify]; mouse-tracking: Tomlinson et al., 2013 [verify]). An elicited
   response reports the **outcome** of inference, filtered through a response process, and not its
   **trajectory**. It bears on where inference settles and not on the order in which
   representations are computed, which is what question 2 asks (pointer to Section 4, which
   compares settled read-outs; P1 row 2-6).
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
   [verify], a protective belt around a hard core. Three practices follow from treating them so,
   and the outline's later sections already use all three: stipulations are **declared**; they are
   **varied** where they can be, as with the grid parameters (pointer to Section 4.1.3); and each
   result is stated **with the stipulations it depends on** (as "every verdict is conditional on…",
   line 305).

**Position (the user's instruction to take one, Q4, 2026-09-27; wording is an agent draft).**
The dissertation does not accept the empiricist assumption that a unique interpretation follows
from an observation: an elicited outcome is compatible with several constructions, and a good fit
does not select among them. Stipulations are therefore treated as auxiliary hypotheses. A
construction is judged representationally appropriate only relative to its declared stipulations,
each result is reported with the stipulations it depends on, and a stipulation is varied wherever
it can be. Elicitation is taken as evidence about where inference settles, not about how it gets
there.

### S2-6. The footnote on four terms, at the end of Section 2 (user, 2026-09-27)

**Proposed footnote text** (the user's definitions, in Entry 6 form):

> In this dissertation, "the simulation", "the architecture" and "the model" are not used
> interchangeably. All three are part of the dissertation's proposal, and they differ in
> generality. *The simulation* is the Python implementation of the architecture in `main.ipynb`
> and `appendix_E.ipynb`. *The architecture* is the mathematical model as presently specified and
> defined; it comprises the simulation together with every convergence and identifiability claim
> that does not depend on the simulation. Appendix E's relay belongs to both. *The model* is the
> collection of all mechanisms this dissertation proposes, whether specified or underspecified.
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
| 1-11 | 118 | Exposure encoded across trials in a learned weight | (see Section 5.1, *Status of the present gain*; main.ipynb appendix B) |
| 1-12 | 127 | Sections 4.2 and 5.2 examine endpoint orientation | (see Sections 4.2 and 5.2; main.ipynb appendix F); reformat |
| 1-13 | S1-4 | The model's answers to (c) and (d) | (see Section 5.1) |
| 1-14 | S1-5 | Granularity *n* and the threshold \(\theta_L\) | (see Section 3.3; main.ipynb appendix A) |
| 1-15 | 128 | A continuous state representation | (see Section 3.2; main.ipynb text cell 3 §1) |
| 2-4 | 171 | The implementation's sign convention | (main.ipynb text cell 3, preamble item 4) |
| 2-5 | S2-3 | Bogacz as the reference construction | (see Section 3; main.ipynb text cell 3, preamble item 4) |
| 2-6 | S2-5 | The evaluation compares settled read-outs | (see Sections 3.6 and 4.1) |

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

---

## 9. Questions for the user

All thirteen answered by 2026-09-27. Kept as the record.

- **Q1. The composition guide as applied.** *Confirmed by the user:* Entry numbers run on (1–9);
  Entry 6 sits in Section 1; the how-to-apply paragraphs stay. Entry 5b's `(c.f. "work")` is now
  `(cf. "work")` (applied 2026-09-27).
- **Q2. The thesis sentence (IN3), and "algorithmic specification" for "algorithmic goal"
  (IN4).** *Approved by the user.*
- **Q3. Chierchia, Fox and Spector (2012).** *The user added the chapter as
  `agent/Chierchia_scalarimplicature_2012.pdf`.* S1-1 and S1-2 are now checked against it, with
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
  from them. Added to `agent/agent.md` §1 on 2026-09-27, with this file and the chapter.
- **Q12. Baseline commit.** *Settled:* 7ecc834.
- **Q13. Scope of this round.** *Confirmed:* the round ends with the approval of §§3–7; Section
  1.8's synthesis (S1-6) and the placing of §8's intake follow.
