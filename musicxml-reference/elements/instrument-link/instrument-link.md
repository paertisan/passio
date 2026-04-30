[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> instrument-link

# The \<instrument-link\> element

Parent element: [\<part-link\>](../part-link/)

Multiple \<part-link\> elements can link a condensed part within a score
file to multiple MusicXML parts files. For example, a \"Clarinet 1 and
2\" part in a score file could link to separate \"Clarinet 1\" and
\"Clarinet 2\" part files. The \<instrument-link\> element distinguishes
which of the \<score-instrument\>s within a \<score-part\> are in which
part file.

## Content

Always empty.

## Attributes

  Name   Type                                   Required?   Description
  ------ -------------------------------------- ----------- ------------------------------------------------
  id     [IDREF](../../data-types/xsd-IDREF/)   Yes         Refers to a \<score-instrument\> id attribute.

## Examples

This element is used in the following examples:

[\<instrument-link\>](../../examples/instrument-link-element/)
