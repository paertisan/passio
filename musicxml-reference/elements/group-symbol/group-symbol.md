[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> group-symbol

# The \<group-symbol\> element

Parent element: [\<part-group\>](../part-group/)

The \<group-symbol\> element indicates how the symbol for a group is
indicated in the score. It is none if not specified.

## Content

[group-symbol-value](../../data-types/group-symbol-value/)

## Attributes

  Name         Type                                 Required?   Description
  ------------ ------------------------------------ ----------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  color        [color](../../data-types/color/)     No          Indicates the color of an element.
  default-x    [tenths](../../data-types/tenths/)   No          Changes the computation of the default horizontal position. The origin is changed relative to the start of the first measure on the system. These values are used when the current measure or a succeeding measure starts a new system. Positive x is right and negative x is left.
  default-y    [tenths](../../data-types/tenths/)   No          Changes the computation of the default vertical position. The origin is changed relative to the top line of the staff. Positive y is up and negative y is down.
  relative-x   [tenths](../../data-types/tenths/)   No          Changes the horizontal position relative to the default position, either as computed by the individual program, or as overridden by the default-x attribute. Positive x is right and negative x is left.
  relative-y   [tenths](../../data-types/tenths/)   No          Changes the vertical position relative to the default position, either as computed by the individual program, or as overridden by the default-y attribute. Positive y is up and negative y is down.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<group-abbreviation-display\>](../../examples/group-abbreviation-display-element/),
[\<group-abbreviation\>](../../examples/group-abbreviation-element/),
[\<group-barline\>](../../examples/group-barline-element/),
[\<group-name-display\>](../../examples/group-name-display-element/),
[\<group-time\>](../../examples/group-time-element/)
