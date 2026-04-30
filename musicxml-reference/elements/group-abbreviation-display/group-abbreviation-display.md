[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> group-abbreviation-display

# The \<group-abbreviation-display\> element

Parent element: [\<part-group\>](../part-group/)

The \<group-abbreviation-display\> element is used for exact formatting
of multi-font text in group abbreviations to the left of the system. The
print-object attribute can be used to determine what, if anything, is
printed at the start of each system.

Formatting specified in the \<group-abbreviation-display\> element
overrides formatting specified in the \<group-abbreviation\> element.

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

[\<group-abbreviation-display\>](../../examples/group-abbreviation-display-element/),
[\<group-name-display\>](../../examples/group-name-display-element/)
