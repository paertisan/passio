[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> degree-value

# The \<degree-value\> element

Parent element: [\<degree\>](../degree/)

The content of the \<degree-value\> element is a number indicating the
degree of the chord (1 for the root, 3 for third, etc).

## Content

[positiveInteger](../../data-types/xsd-positiveInteger/)

## Attributes

  ----------------------------------------------------------------------------------------------------------------------
  Name              Type                                                           Required?         Description
  ----------------- -------------------------------------------------------------- ----------------- -------------------
  color             [color](../../data-types/color/)                               No                Indicates the color
                                                                                                     of an element.

  default-x         [tenths](../../data-types/tenths/)                             No                Changes the
                                                                                                     computation of the
                                                                                                     default horizontal
                                                                                                     position. The
                                                                                                     origin is changed
                                                                                                     relative to the
                                                                                                     left-hand side of
                                                                                                     the note or the
                                                                                                     musical position
                                                                                                     within the bar.
                                                                                                     Positive x is right
                                                                                                     and negative x is
                                                                                                     left.\
                                                                                                     \
                                                                                                     This attribute
                                                                                                     provides
                                                                                                     higher-resolution
                                                                                                     positioning data
                                                                                                     than the \<offset\>
                                                                                                     element.
                                                                                                     Applications
                                                                                                     reading a MusicXML
                                                                                                     file that can
                                                                                                     understand both
                                                                                                     features should
                                                                                                     generally rely on
                                                                                                     this attribute for
                                                                                                     its greater
                                                                                                     accuracy.

  default-y         [tenths](../../data-types/tenths/)                             No                Changes the
                                                                                                     computation of the
                                                                                                     default vertical
                                                                                                     position. The
                                                                                                     origin is changed
                                                                                                     relative to the top
                                                                                                     line of the staff.
                                                                                                     Positive y is up
                                                                                                     and negative y is
                                                                                                     down.\
                                                                                                     \
                                                                                                     This attribute
                                                                                                     provides
                                                                                                     higher-resolution
                                                                                                     positioning data
                                                                                                     than the placement
                                                                                                     attribute.
                                                                                                     Applications
                                                                                                     reading a MusicXML
                                                                                                     file that can
                                                                                                     understand both
                                                                                                     attributes should
                                                                                                     generally rely on
                                                                                                     this attribute for
                                                                                                     its greater
                                                                                                     accuracy.

  font-family       [font-family](../../data-types/font-family/)                   No                A comma-separated
                                                                                                     list of font names.

  font-size         [font-size](../../data-types/font-size/)                       No                One of the CSS
                                                                                                     sizes or a numeric
                                                                                                     point size.

  font-style        [font-style](../../data-types/font-style/)                     No                Normal or italic
                                                                                                     style.

  font-weight       [font-weight](../../data-types/font-weight/)                   No                Normal or bold
                                                                                                     weight.

  relative-x        [tenths](../../data-types/tenths/)                             No                Changes the
                                                                                                     horizontal position
                                                                                                     relative to the
                                                                                                     default position,
                                                                                                     either as computed
                                                                                                     by the individual
                                                                                                     program, or as
                                                                                                     overridden by the
                                                                                                     default-x
                                                                                                     attribute. Positive
                                                                                                     x is right and
                                                                                                     negative x is left.
                                                                                                     It should be
                                                                                                     interpreted in the
                                                                                                     context of the
                                                                                                     \<offset\> element
                                                                                                     or directive
                                                                                                     attribute if those
                                                                                                     are present.

  relative-y        [tenths](../../data-types/tenths/)                             No                Changes the
                                                                                                     vertical position
                                                                                                     relative to the
                                                                                                     default position,
                                                                                                     either as computed
                                                                                                     by the individual
                                                                                                     program, or as
                                                                                                     overridden by the
                                                                                                     default-y
                                                                                                     attribute. Positive
                                                                                                     y is up and
                                                                                                     negative y is down.
                                                                                                     It should be
                                                                                                     interpreted in the
                                                                                                     context of the
                                                                                                     placement attribute
                                                                                                     if that is present.

  symbol            [degree-symbol-value](../../data-types/degree-symbol-value/)   No                Indicates that a
                                                                                                     symbol should be
                                                                                                     used in specifying
                                                                                                     the degree.

  text              [token](../../data-types/xsd-token/)                           No                Specifies how the
                                                                                                     value of the degree
                                                                                                     should be
                                                                                                     displayed. If the
                                                                                                     symbol attribute is
                                                                                                     present, the value
                                                                                                     of the text
                                                                                                     attribute follows
                                                                                                     the symbol.
  ----------------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<degree-alter\>](../../examples/degree-alter-element/),
[\<degree-type\>](../../examples/degree-type-element/),
[\<degree-value\>](../../examples/degree-value-element/), [Tutorial:
Chord Symbols](../../examples/tutorial-chord-symbols/)
