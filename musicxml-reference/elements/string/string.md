[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> string

# The \<string\> element

Parent elements: [\<frame-note\>](../frame-note/),
[\<technical\>](../technical/)

The \<string\> element is used with tablature notation, regular notation
(where it is often circled), and chord diagrams. String numbers start
with 1 for the highest pitched full-length string.

## Content

[string-number](../../data-types/string-number/)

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

[\<barre\>](../../examples/barre-element/),
[\<bend\>](../../examples/bend-element/), [\<fingering\>
(Frame)](../../examples/fingering-element-frame/), [\<fret\>
(Frame)](../../examples/fret-element-frame/),
[\<pluck\>](../../examples/pluck-element/),
[\<pre-bend\>](../../examples/pre-bend-element/),
[\<release\>](../../examples/release-element/),
[\<tap\>](../../examples/tap-element/), [\<technical\>
(Tablature)](../../examples/technical-element-tablature/), [Tutorial:
Chord Symbols](../../examples/tutorial-chord-symbols/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
