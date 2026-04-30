[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> chord

# The \<chord\> element

Parent element: [\<note\>](../note/)

![](../../../static/elements/chord.png)\
The \<chord\> element indicates that this note is an additional chord
tone with the preceding note.

The \<duration\> of a \<chord\> note does not move the musical position
within a \<measure\>. That is done by the \<duration\> of the first
preceding note without a \<chord\> element. Thus the \<duration\> of a
\<chord\> note cannot be longer than the preceding note.

In most cases the \<duration\> will be the same as the preceding note.
However it can be shorter in situations such as multiple stops for
string instruments. Here is an example from Mozart\'s Concerto No. 3 for
Violin, K. 216:\
![](../../../static/elements/chord-multiple-stop.png)\
If these first three notes are represented as a chord, the quarter notes
must be the ones with the \<chord\> element.

## Content

Always empty.

## Attributes

None.

## Examples

This element is used in the following examples:

[\<arpeggiate\>](../../examples/arpeggiate-element/),
[\<artificial\>](../../examples/artificial-element/), [\<assess\> and
\<player\>](../../examples/assess-and-player-elements/),
[\<beat-repeat\>](../../examples/beat-repeat-element/),
[\<chord\>](../../examples/chord-element/), [\<chord\> (Multiple
Stop)](../../examples/chord-element-multiple-stop/),
[\<damp-all\>](../../examples/damp-all-element/), [\<glissando\>
(Multiple)](../../examples/glissando-element-multiple/),
[\<non-arpeggiate\>](../../examples/non-arpeggiate-element/), [\<pedal\>
(Symbols)](../../examples/pedal-element-symbols/),
[\<pluck\>](../../examples/pluck-element/),
[\<staff\>](../../examples/staff-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial:
Percussion](../../examples/tutorial-percussion/)
