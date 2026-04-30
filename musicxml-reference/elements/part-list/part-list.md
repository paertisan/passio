[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part-list

# The \<part-list\> element

Parent elements: [\<score-partwise\>](../score-partwise/),
[\<score-timewise\>](../score-timewise/)

The \<part-list\> element identifies the different musical parts in this
document. Each part has an ID that is used later within the musical
data. Since parts may be encoded separately and combined later,
identification elements are present at both the score and \<score-part\>
levels.

There must be at least one \<score-part\>, combined as desired with
\<part-group\> elements that indicate braces and brackets. Parts are
ordered from top to bottom in a score based on the order in which they
appear in the \<part-list\>.

## Content

In this order

- [\<part-group\>](../part-group/) (Zero or more times)
- [\<score-part\>](../score-part/) (Required)
- Zero or more of the following
  - [\<part-group\>](../part-group/)
  - [\<score-part\>](../score-part/)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<instrument-link\>](../../examples/instrument-link-element/),
[\<score-timewise\>](../../examples/score-timewise-element/), [Tutorial:
Après un rêve](../../examples/tutorial-apres-un-reve/), [Tutorial:
Chopin Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial:
Chord Symbols](../../examples/tutorial-chord-symbols/), [Tutorial:
Hello, World](../../examples/tutorial-hello-world/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
