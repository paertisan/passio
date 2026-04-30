[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> divisions

# The \<divisions\> element

Parent element: [\<attributes\>](../attributes/)

Musical notation duration is commonly represented as fractions. The
\<divisions\> element indicates how many divisions per quarter note are
used to indicate a note\'s duration. For example, if duration = 1 and
divisions = 2, this is an eighth note duration. Duration and divisions
are used directly for generating sound output, so they must be chosen to
take tuplets into account.

Using a \<divisions\> element lets us use just one number to represent a
duration for each note in the score, while retaining the full power of a
fractional representation. If maximum compatibility with Standard MIDI
1.0 files is important, do not have the divisions value exceed 16383.

## Content

[positive-divisions](../../data-types/positive-divisions/)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<attributes\>](../../examples/attributes-element/), [\<concert-score\>
and \<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<divisions\> and
\<duration\>](../../examples/divisions-and-duration-elements/),
[\<double\>](../../examples/double-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<part-symbol\>](../../examples/part-symbol-element/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/),
[\<score-timewise\>](../../examples/score-timewise-element/),
[\<staff-type\>](../../examples/staff-type-element/),
[\<staves\>](../../examples/staves-element/),
[\<unpitched\>](../../examples/unpitched-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial: Chord
Symbols](../../examples/tutorial-chord-symbols/), [Tutorial: Hello,
World](../../examples/tutorial-hello-world/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
