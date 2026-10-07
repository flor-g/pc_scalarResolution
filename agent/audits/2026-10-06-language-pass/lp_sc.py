"""Language pass: "§" for every reference to a section (Entry 9; the user's ruling on Q216),
and "This paper proposes" in the thesis statement (the user's ruling on Q215).

Drafted against the outline after lp_s0, lp_s1 and lp_sg were applied. The table of word
allocation (outline metadata) and the heading of §1.9 are not references and are unchanged.
"""

EDITS = [
    ("LPC-01", "§0, thesis statement", "S",
     r"**Thesis.** This study proposes that", r"**Thesis.** This paper proposes that"),
    ("LPC-02", "Roadmap", "C",
     r"- **Sections 1 and 2** give the background. Section 1 sets out",
     r"- **§§1 and 2** give the background. §1 sets out"),
    ("LPC-03", "Roadmap", "C",
     r"about alternatives and scales. Section 2 sets out", r"about alternatives and scales. §2 sets out"),
    ("LPC-04", "Roadmap", "C", r"- **Section 3** specifies", r"- **§3** specifies"),
    ("LPC-05", "Roadmap", "C", r"- **Section 4** evaluates", r"- **§4** evaluates"),
    ("LPC-06", "Roadmap", "C", r"- **Section 5** proposes", r"- **§5** proposes"),
    ("LPC-07", "Roadmap", "C",
     r"only the four to which Section 5 is dedicated", r"only the four to which §5 is dedicated"),
    ("LPC-08", "Roadmap", "C", r"- **Section 6** discusses", r"- **§6** discusses"),
    ("LPC-09", "§1.0", "C", r"- State what Section 1 reports.", r"- State what §1 reports."),
    ("LPC-10", "§1.0", "C", r"- The rest of Section 1 reports", r"- The rest of §1 reports"),
    ("LPC-11", "§3.4", "C", r"The proposal of Section 5 offers", r"The proposal of §5 offers"),
    ("LPC-12", "§3.7", "C", r"depends on a result of Section 4.", r"depends on a result of §4."),
    ("LPC-13", "note at the reference list", "C",
     r"It covers the background, Sections 3–6,", r"It covers the background, §§3–6,"),
]
