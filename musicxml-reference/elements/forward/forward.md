[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> forward

# The \<forward\> element

Parent elements: [\<measure\> (partwise)](../measure-partwise/),
[\<part\> (timewise)](../part-timewise/)

The \<backup\> and \<forward\> elements are required to coordinate
multiple voices in one part, including music on multiple staves. The
\<forward\> element is generally used within voices and staves. Duration
values should always be positive, and should not cross measure
boundaries or mid-measure changes in the \<divisions\> value.

## Content

In this order

- [\<duration\>](../duration/) (Required)
- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)
  - [\<voice\>](../voice/) (Optional)
- [\<staff\>](../staff/) (Optional)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<forward\>](../../examples/forward-element/), [\<glissando\>
(Multiple)](../../examples/glissando-element-multiple/), [Tutorial:
Chopin Prelude](../../examples/tutorial-chopin-prelude/)
