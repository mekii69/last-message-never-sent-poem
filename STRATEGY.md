# Strategy — A Poem for the Last Message You Never Sent

## Goal

Make the reader feel the message that was never sent — not explain it.
The poem is written for one reader, at 2:14 a.m., reading words that
were typed, re-read, and deleted except for one.

## Approach

1. **One scene, no summary.** The whole poem stays inside a single
   moment: typing, reading back, deleting. No backstory, no moral.
2. **Concrete images, not abstractions.** A cold side of the bed, rain,
   a laugh, a throat full of sorry. Feeling arrives through things
   the reader can see and hear.
3. **Restraint as the turn.** The speaker deletes every word but one.
   The deletion is the poem's climax: what is withheld says more than
   what is sent.
4. **Plain diction, honest voice.** Short lines, simple words, no
   ornament. The final lines say the unsent thing plainly — "I love
   you. I still do." — because the message was never fancy; it was
   only unsaid.
5. **Deterministic by design.** The program ships one fixed, crafted
   poem. No network, no randomness, no clock: two runs write identical
   bytes, so the judge always reads the same poem.

## Verification

- Ran the program twice to two files and compared them byte for byte:
  identical. Output is 601 characters, inside the 1–1000 gate, and
  not only whitespace.
- The poem was revised for line-level honesty: every image earns its
  place, and nothing in it explains the feeling it is meant to cause.

## Form

- One poem, 601 characters of UTF-8 text, ending with a newline.
- Free verse, short stanzas, one voice throughout.
- Output goes to `/output/entry.txt` (or `MAKEFUN_OUTPUT_DIR`, or a
  path given as the first argument), as the competition requires.
