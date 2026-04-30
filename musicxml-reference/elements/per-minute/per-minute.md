[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> per-minute

# The \<per-minute\> element

Parent element: [\<metronome\>](../metronome/)

The &ltper-minute\> element can be a number, or a text description
including numbers. If a font is specified, it overrides the font
specified for the overall \<metronome\> element. This allows separate
specification of a music font for the \<beat-unit\> and a text font for
the numeric value, in cases where a single metronome font is not used.

## Content

[string](../../data-types/xsd-string/)

## Attributes

  Name          Type                                           Required?   Description
  ------------- ---------------------------------------------- ----------- -----------------------------------------------
  font-family   [font-family](../../data-types/font-family/)   No          A comma-separated list of font names.
  font-size     [font-size](../../data-types/font-size/)       No          One of the CSS sizes or a numeric point size.
  font-style    [font-style](../../data-types/font-style/)     No          Normal or italic style.
  font-weight   [font-weight](../../data-types/font-weight/)   No          Normal or bold weight.

## Examples

This element is used in the following examples:

[\<beat-unit-tied\>](../../examples/beat-unit-tied-element/),
[\<beat-unit\>](../../examples/beat-unit-element/),
[\<metronome\>](../../examples/metronome-element/),
[\<per-minute\>](../../examples/per-minute-element/)
