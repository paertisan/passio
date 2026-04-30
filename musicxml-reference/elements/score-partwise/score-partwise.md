[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> score-partwise

# The \<score-partwise\> element

Parent elements: None

The \<score-partwise\> element is the root element for a partwise
MusicXML score. It includes score header information followed by a
series of \<part\> elements with \<measure\> elements inside.

## Content

In this order

- In this order
  - [\<work\>](../work/) (Optional)
  - [\<movement-number\>](../movement-number/) (Optional)
  - [\<movement-title\>](../movement-title/) (Optional)
  - [\<identification\>](../identification/) (Optional)
  - [\<defaults\>](../defaults/) (Optional)
  - [\<credit\>](../credit/) (Zero or more times)
  - [\<part-list\>](../part-list/) (Required)
- [\<part\>](../part-partwise/) (One or more times)

## Attributes

  Name      Type                                   Required?   Description
  --------- -------------------------------------- ----------- --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  version   [token](../../data-types/xsd-token/)   No          The version attribute was added in Version 1.1 for the score-partwise and score-timewise documents. It provides an easier way to get version information than through the MusicXML public ID. The default value is 1.0 to make it possible for programs that handle later versions to distinguish earlier version files reliably. Programs that write MusicXML 1.1 or later files should set this attribute.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<movement-number\> and
\<movement-title\>](../../examples/movement-number-and-movement-title-elements/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/),
[Tutorial: Chord Symbols](../../examples/tutorial-chord-symbols/),
[Tutorial: Hello, World](../../examples/tutorial-hello-world/),
[Tutorial: Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
