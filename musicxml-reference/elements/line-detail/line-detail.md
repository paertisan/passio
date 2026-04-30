[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> line-detail

# The \<line-detail\> element

Parent element: [\<staff-details\>](../staff-details/)

If the \<staff-lines\> element is present, the appearance of each line
may be individually specified with a \<line-detail\> element.

The print-object attribute allows lines to be hidden within a staff.
This is used in special situations such as a widely-spaced percussion
staff where a note placed below the higher line is distinct from a note
placed above the lower line. Hidden staff lines are included when
specifying clef lines and determining \<display-step\> /
\<display-octave\> values, but are not counted as lines for the purposes
of the \<system-layout\> and \<staff-layout\> elements.

## Content

Always empty.

## Attributes

  Name           Type                                         Required?   Description
  -------------- -------------------------------------------- ----------- --------------------------------------------------------------------------
  line           [staff-line](../../data-types/staff-line/)   Yes         Indicates the staff line affected, numbered from bottom to top.
  color          [color](../../data-types/color/)             No          Indicates the color of an element.
  line-type      [line-type](../../data-types/line-type/)     No          Specifies if the line is solid, dashed, dotted, or wavy.
  print-object   [yes-no](../../data-types/yes-no/)           No          Specifies whether or not to print an object. It is yes if not specified.
  width          [tenths](../../data-types/tenths/)           No          Staff line width in tenths.

## Examples

This element is used in the following examples:

[\<line-detail\>](../../examples/line-detail-element/)
