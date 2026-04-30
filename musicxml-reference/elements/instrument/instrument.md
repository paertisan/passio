[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> instrument

# The \<instrument\> element

Parent element: [\<note\>](../note/)

The \<instrument\> element distinguishes between \<score-instrument\>
elements in a \<score-part\>. If multiple \<score-instrument\> elements
are specified in a \<score-part\>, there should be an \<instrument\>
element for each note in the \<part\>. Notes that are shared between
multiple \<score-instrument\>s can have more than one \<instrument\>
element.

## Content

Always empty.

## Attributes

  Name   Type                                   Required?   Description
  ------ -------------------------------------- ----------- ---------------------------------------------------------
  id     [IDREF](../../data-types/xsd-IDREF/)   Yes         An IDREF back to the \<score-instrument\> id attribute.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[Tutorial: Percussion](../../examples/tutorial-percussion/)
