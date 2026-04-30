[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> backup

# The \<backup\> element

Parent elements: [\<measure\> (partwise)](../measure-partwise/),
[\<part\> (timewise)](../part-timewise/)

![](../../../static/elements/backup.png)\
The \<backup\> and \<forward\> elements are required to coordinate
multiple voices in one part, including music on multiple staves. The
\<backup\> element is generally used to move between voices and staves.
Thus it does not include \<voice\> or \<staff\> elements. Duration
values should always be positive, and should not cross measure
boundaries or mid-measure changes in the \<divisions\> value.

## Content

In this order

- [\<duration\>](../duration/) (Required)
- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<backup\>](../../examples/backup-element/),
[\<except-voice\>](../../examples/except-voice-element/),
[\<forward\>](../../examples/forward-element/), [\<glissando\>
(Multiple)](../../examples/glissando-element-multiple/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/), [\<pedal\>
(Symbols)](../../examples/pedal-element-symbols/),
[\<voice\>](../../examples/voice-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial:
Percussion](../../examples/tutorial-percussion/)
