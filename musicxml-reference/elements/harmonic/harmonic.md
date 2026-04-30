[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> harmonic

# The \<harmonic\> element

Parent element: [\<technical\>](../technical/)

The \<harmonic\> element indicates natural and artificial harmonics.
Allowing the type of pitch to be specified, combined with controls for
appearance/playback differences, allows both the notation and the sound
to be represented. Artificial harmonics can add a notated touching
pitch; artificial pinch harmonics will usually not notate a touching
pitch. The attributes for the \<harmonic\> element refer to the use of
the circular harmonic symbol, typically but not always used with natural
harmonics.

## Content

In this order

- Zero or one of the following
  - [\<natural\>](../natural/)
  - [\<artificial\>](../artificial/)
- Zero or one of the following
  - [\<base-pitch\>](../base-pitch/)
  - [\<touching-pitch\>](../touching-pitch/)
  - [\<sounding-pitch\>](../sounding-pitch/)

## Attributes

  ------------------------------------------------------------------------------------------------------
  Name              Type                                           Required?         Description
  ----------------- ---------------------------------------------- ----------------- -------------------
  color             [color](../../data-types/color/)               No                Indicates the color
                                                                                     of an element.

  default-x         [tenths](../../data-types/tenths/)             No                Changes the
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

  default-y         [tenths](../../data-types/tenths/)             No                Changes the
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

  font-family       [font-family](../../data-types/font-family/)   No                A comma-separated
                                                                                     list of font names.

  font-size         [font-size](../../data-types/font-size/)       No                One of the CSS
                                                                                     sizes or a numeric
                                                                                     point size.

  font-style        [font-style](../../data-types/font-style/)     No                Normal or italic
                                                                                     style.

  font-weight       [font-weight](../../data-types/font-weight/)   No                Normal or bold
                                                                                     weight.

  placement         [above-below](../../data-types/above-below/)   No                Indicates whether
                                                                                     something is above
                                                                                     or below another
                                                                                     element, such as a
                                                                                     note or a notation.

  print-object      [yes-no](../../data-types/yes-no/)             No                Specifies whether
                                                                                     or not to print an
                                                                                     object. It is yes
                                                                                     if not specified.

  relative-x        [tenths](../../data-types/tenths/)             No                Changes the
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

  relative-y        [tenths](../../data-types/tenths/)             No                Changes the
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
  ------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<artificial\>](../../examples/artificial-element/),
[\<natural\>](../../examples/natural-element/)
