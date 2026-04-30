[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> attributes

# The \<attributes\> element

Parent elements: [\<measure\> (partwise)](../measure-partwise/),
[\<part\> (timewise)](../part-timewise/)

![](../../../static/elements/attributes.png)

The \<attributes\> element contains musical information that typically
changes on measure boundaries. This includes key and time signatures,
clefs, transpositions, and staving. When attributes are changed
mid-measure, it affects the music in score order, not in MusicXML
document order.

## Content

In this order

- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)
- [\<divisions\>](../divisions/) (Optional)
- [\<key\>](../key/) (Zero or more times)
- [\<time\>](../time/) (Zero or more times)
- [\<staves\>](../staves/) (Optional)
- [\<part-symbol\>](../part-symbol/) (Optional)
- [\<instruments\>](../instruments/) (Optional)
- [\<clef\>](../clef/) (Zero or more times)
- [\<staff-details\>](../staff-details/) (Zero or more times)
- Exactly one of the following
  - [\<transpose\>](../transpose/) (Zero or more times)
  - [\<for-part\>](../for-part/) (Zero or more times)
- [\<directive\>](../directive/) (Zero or more times)
- [\<measure-style\>](../measure-style/) (Zero or more times)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<attributes\>](../../examples/attributes-element/),
[\<barline\>](../../examples/barline-element/),
[\<beat-repeat\>](../../examples/beat-repeat-element/),
[\<cancel\>](../../examples/cancel-element/), [\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<divisions\> and
\<duration\>](../../examples/divisions-and-duration-elements/),
[\<double\>](../../examples/double-element/),
[\<except-voice\>](../../examples/except-voice-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<line-detail\>](../../examples/line-detail-element/),
[\<measure-distance\>](../../examples/measure-distance-element/),
[\<measure-repeat\>](../../examples/measure-repeat-element/),
[\<multiple-rest\>](../../examples/multiple-rest-element/),
[\<part-symbol\>](../../examples/part-symbol-element/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/),
[\<score-timewise\>](../../examples/score-timewise-element/),
[\<slash\>](../../examples/slash-element/),
[\<staff-type\>](../../examples/staff-type-element/),
[\<staves\>](../../examples/staves-element/),
[\<transpose\>](../../examples/transpose-element/),
[\<unpitched\>](../../examples/unpitched-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial: Chord
Symbols](../../examples/tutorial-chord-symbols/), [Tutorial: Hello,
World](../../examples/tutorial-hello-world/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
