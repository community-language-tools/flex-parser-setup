# A worked example

English | [Français](fr/exemple-commente.md)

This example follows a few English verb forms from description to tested grammar. The analyses were produced by HermitCrab, the version supplied with FLEx 9.2.11, with a small grammar written for this page. The alternations are orthographic, as in most corpora: the parser works on the written form.

## 1. The starting point

- **Description:** "The past tense is formed with *-ed*."
- **Lexicon:** *walk* (V), *walk* (N), *bake*, *hope*, *hop*, *see*, *agree*; *-ed* PST, *-ing* PROG, *-s* 3SG, *-s* PL.

| Form | Analyses | Assessment |
|---|---|---|
| *walked* | walk(V)-PST; walk(N)-PST | The second is unfounded |
| *walks* | walk(V)-3SG; walk(N)-PL | Both are justified |
| *baked* | none | Not accounted for |

## 2. Morphotactics: *walked*

The unfounded analysis arises because *-ed* was entered as an **unclassified affix**: the lexicon does not say to which category it attaches. The description did not say so explicitly either, since any reader would understand it.

The affix is now classified as inflectional and assigned to a slot in the affix template for verbs. *walked* then has one analysis. *walks* keeps two, as it should.

## 3. Morphophonology: *baked*

*bake* + *-ed* gives \**bakeed*. There are two ways to describe the alternation:

| | A. Allomorph *-d* after *e* | B. Rule: *e* is deleted after a consonant, before a suffix vowel |
|---|---|---|
| *baked*, *danced* | accounted for | accounted for |
| *baking*, *hoping* | **not** accounted for | accounted for |
| *agreed* | accounted for | **not** accounted for |
| *seeing* | accounted for | accounted for |
| Available in | XAmple and HermitCrab | HermitCrab only |

Solution A describes one suffix. Solution B expresses a generalisation, but its context is too narrow: before *-ed*, the *e* is also lost after a vowel. Once the context is extended, all forms in the table are accounted for.

Which solution is better is a question about the language: how general is the alternation, what conditions it, and which exceptions are there? The agent can compare the coverage of both. It cannot decide which one is the right description.

## 4. Interaction: *hoped*

With the rule in place, *hoped* has two analyses: hope-PST and hop-PST. The rule is not at fault. The grammar does not yet know that the consonant of *hop* is doubled, so it also accepts *hoped* as *hop* + *-ed*. Once doubling has been described, *hopped* is analysed and *hoped* keeps only hope-PST.

This is a common pattern: a gap in one part of the description appears as overgeneration elsewhere. It is also why every change is followed by a test of all earlier forms.

*singeing* remains. The rule predicts *singing* for *singe* + *-ing*, and *singeing* gets no analysis. This is a lexical exception, and has to be marked as such in the entry.

## 5. The test list

Expected **and** excluded analyses are recorded before each test:

| Form | Expected | Excluded |
|---|---|---|
| *walked* | walk(V)-PST | walk(N)-PST |
| *walks* | walk(V)-3SG, walk(N)-PL | |
| *hoped* | hope-PST | hop-PST |
| *hopped* | hop-PST | hope-PST |
| \**bakeed* | none | any |

Some attested forms are held out: they are not consulted while the grammar is being developed, and serve only to evaluate it afterwards.

## 6. The working cycle

| Phase | Content | Responsibility |
|---|---|---|
| **Evidence** | Relevant passages in the grammar, attested forms in the texts | The agent, with page and line references |
| **Proposal** | One or more analyses, with their consequences | The agent, marked as a proposal |
| **Decision** | Choice, modification or rejection | The linguist |
| **Implementation** | The change in FLEx, on a test copy | The agent, after approval |
| **Test** | The full test list, before and after | The agent; the linguist evaluates |
| **Record** | Decision, grounds, name and date | The agent |

The actual project is changed only after a separate decision, with a backup. See [Safety](safety.md).

**Next:** [The thirteen steps](setup-steps.md)
