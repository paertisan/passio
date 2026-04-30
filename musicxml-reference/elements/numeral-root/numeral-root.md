[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> numeral-root

# The \<numeral-root\> element

Parent element: [\<numeral\>](../numeral/)

The \<numeral-root\> element represents the Roman numeral or Nashville
number as a positive integer from 1 to 7.

## Content

[numeral-value](../../data-types/numeral-value/)

## Attributes

  ----------------------------------------------------------------------------------------------------------
  Name              Type                                           Required?         Description
  ----------------- ---------------------------------------------- ----------------- -----------------------
  color             [color](../../data-types/color/)               No                Indicates the color of
                                                                                     an element.

  default-x         [tenths](../../data-types/tenths/)             No                Changes the computation
                                                                                     of the default
                                                                                     horizontal position.
                                                                                     The origin is changed
                                                                                     relative to the
                                                                                     left-hand side of the
                                                                                     note or the musical
                                                                                     position within the
                                                                                     bar. Positive x is
                                                                                     right and negative x is
                                                                                     left.\
                                                                                     \
                                                                                     This attribute provides
                                                                                     higher-resolution
                                                                                     positioning data than
                                                                                     the \<offset\> element.
                                                                                     Applications reading a
                                                                                     MusicXML file that can
                                                                                     understand both
                                                                                     features should
                                                                                     generally rely on this
                                                                                     attribute for its
                                                                                     greater accuracy.

  default-y         [tenths](../../data-types/tenths/)             No                Changes the computation
                                                                                     of the default vertical
                                                                                     position. The origin is
                                                                                     changed relative to the
                                                                                     top line of the staff.
                                                                                     Positive y is up and
                                                                                     negative y is down.\
                                                                                     \
                                                                                     This attribute provides
                                                                                     higher-resolution
                                                                                     positioning data than
                                                                                     the placement
                                                                                     attribute. Applications
                                                                                     reading a MusicXML file
                                                                                     that can understand
                                                                                     both attributes should
                                                                                     generally rely on this
                                                                                     attribute for its
                                                                                     greater accuracy.

  font-family       [font-family](../../data-types/font-family/)   No                A comma-separated list
                                                                                     of font names.

  font-size         [font-size](../../data-types/font-size/)       No                One of the CSS sizes or
                                                                                     a numeric point size.

  font-style        [font-style](../../data-types/font-style/)     No                Normal or italic style.

  font-weight       [font-weight](../../data-types/font-weight/)   No                Normal or bold weight.

  relative-x        [tenths](../../data-types/tenths/)             No                Changes the horizontal
                                                                                     position relative to
                                                                                     the default position,
                                                                                     either as computed by
                                                                                     the individual program,
                                                                                     or as overridden by the
                                                                                     default-x attribute.
                                                                                     Positive x is right and
                                                                                     negative x is left. It
                                                                                     should be interpreted
                                                                                     in the context of the
                                                                                     \<offset\> element or
                                                                                     directive attribute if
                                                                                     those are present.

  relative-y        [tenths](../../data-types/tenths/)             No                Changes the vertical
                                                                                     position relative to
                                                                                     the default position,
                                                                                     either as computed by
                                                                                     the individual program,
                                                                                     or as overridden by the
                                                                                     default-y attribute.
                                                                                     Positive y is up and
                                                                                     negative y is down. It
                                                                                     should be interpreted
                                                                                     in the context of the
                                                                                     placement attribute if
                                                                                     that is present.

  text              [token](../../data-types/xsd-token/)           No                Indicates how the
                                                                                     numeral should appear
                                                                                     in the score. A
                                                                                     \<numeral-root\> value
                                                                                     of 5 with a \<kind\> of
                                                                                     major would have a text
                                                                                     attribute of \"V\" if
                                                                                     displayed as a Roman
                                                                                     numeral, and \"5\" if
                                                                                     displayed as a
                                                                                     Nashville number. The
                                                                                     display is
                                                                                     application-dependent
                                                                                     if not specified.
  ----------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<inversion\>](../../examples/inversion-element/),
[\<numeral-alter\>](../../examples/numeral-alter-element/),
[\<numeral-key\>](../../examples/numeral-key-element/),
[\<numeral-root\>](../../examples/numeral-root-element/)
