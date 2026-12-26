# Build log — The Villain Who Is Just Very Tired (27 Dec 2026)

Gate: UTF-8 text, 1–800 characters, not only whitespace; brief asks ~100 words.
Judge weighs, in order: on-subject ~100-word villain monologue; tiredness in
the voice/rhythm/small resignations, not announced; still a fantasy villain
(throne, doom, grand title, ancient grudge undercut); timing, a turn that
sticks; every word earning its place. Dry joke beats mourning.

## Candidates drafted

1. Lich king who keeps forgetting which century the grudge is from; ends by
   asking the heroes to come back Thursday. — Cute, but the forgetting gag
   carries everything and the threat never lands.
2. Dark lord delegating the apocalypse to a committee; minutes, agenda,
   "any other business: the end of the world." — Funny but modern-office
   skin over no fantasy texture.
3. Dragon-riding empress who has stopped finishing threats because the
   heroes keep interrupting with questions. — Interruption rhythm is good,
   but she reads annoyed, not exhausted.
4. Necromancer whose undead army keeps needing maintenance; "the dead do
   not rest, apparently neither do I." — One good line, rest is complaint.
5. Villain rehearsing his monologue to a mirror and cutting lines for
   length. — Meta; tiredness announced rather than leaked.
6. Ancient evil who conquered the world and now has to run it: gates open,
   dragon asleep, prophecy appointment kept early, minions unionized.
   — Exhaustion in the concessions themselves; title and doom intact but
   abandoned mid-sentence; dry closing turn. SELECTED.
7. Warlock who outsourced curses and the contractor went bankrupt. — Single
   joke stretched over 100 words.
8. Vampire count tired of the same hero families for nine generations;
   keeps a guest book. — Warm, but mourns more than it jokes.
9. Demon prince negotiating his own banishment terms for a quieter realm.
   — Negotiation reads clever, not worn out.
10. Sorceress who turned the kingdom to stone and now misses the noise.
    — Poetic mourning; judge brief says dry joke beats mourning.

## Selection

Candidate 6, tightened to exactly 100 words. The grand title loses its
thread ("and — sorry. Where was I? Doom. Yes."), the burn threat dies on a
practical objection (damp wool), and the resignations escalate: open gates,
sleeping dragon, cursed sword left by the door, a prophecy he is almost
keeping as an appointment, and a final concession that the unionized
minions have a point. He never says he is tired.

## Tests

- Two runs to separate output dirs: byte-identical entry.txt.
- Gate: 100 words, well under 800 characters, non-blank, single paragraph,
  no trailing newline.
- Negative tests: guard rejects blank, >800 chars, and multi-line text.
