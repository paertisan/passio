[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part (timewise)

# The \<part\> element (timewise)

Parent element: [\<measure\> (timewise)](../measure-timewise/)

The \<part\> element includes the basic musical data such as \<note\>s
within a \<score-timewise\> document.

## Content

Zero or more of the following

- [\<note\>](../note/)
- [\<backup\>](../backup/)
- [\<forward\>](../forward/)
- [\<direction\>](../direction/)
- [\<attributes\>](../attributes/)
- [\<harmony\>](../harmony/)
- [\<figured-bass\>](../figured-bass/)
- [\<print\>](../print/)
- [\<sound\>](../sound/)
- [\<listening\>](../listening/)
- [\<barline\>](../barline/)
- [\<grouping\>](../grouping/)
- [\<link\>](../link/)
- [\<bookmark\>](../bookmark/)

## Attributes

  Name   Type                                   Required?   Description
  ------ -------------------------------------- ----------- -----------------------------------------------------------------------------
  id     [IDREF](../../data-types/xsd-IDREF/)   Yes         An IDREF back to a \<score-part\> element within the \<part-list\> element.

## Examples

This element is used in the following examples:

[\<score-timewise\>](../../examples/score-timewise-element/)
