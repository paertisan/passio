[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part-name-display

# The \<part-name-display\> element

Parent elements: [\<print\>](../print/),
[\<score-part\>](../score-part/)

The \<part-name-display\> element is used for exact formatting of
multi-font text in part names to the left of the system. The
print-object attribute can be used to determine what, if anything, is
printed at the start of each system.

Formatting specified in the \<part-name-display\> element overrides
formatting specified in the \<part-name\> element.

## Content

Zero or more of the following

- [\<display-text\>](../display-text/)
- [\<accidental-text\>](../accidental-text/)

## Attributes

  Name           Type                                 Required?   Description
  -------------- ------------------------------------ ----------- --------------------------------------------------------------------------
  print-object   [yes-no](../../data-types/yes-no/)   No          Specifies whether or not to print an object. It is yes if not specified.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<part-link\>](../../examples/part-link-element/),
[\<part-name-display\>](../../examples/part-name-display-element/)
