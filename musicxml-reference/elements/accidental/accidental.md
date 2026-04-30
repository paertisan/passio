[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> accidental

# The \<accidental\> element

Parent element: [\<note\>](../note/)

![](../../../static/elements/accidental.png)\
The \<accidental\> element represents actual notated accidentals.

## Content

[accidental-value](../../data-types/accidental-value/)

## Attributes

  --------------------------------------------------------------------------------------------------------------------------------------
  Name              Type                                                                           Required?         Description
  ----------------- ------------------------------------------------------------------------------ ----------------- -------------------
  bracket           [yes-no](../../data-types/yes-no/)                                             No                Specifies whether
                                                                                                                     or not brackets are
                                                                                                                     put around a symbol
                                                                                                                     for an editorial
                                                                                                                     indication. If not
                                                                                                                     specified, it is
                                                                                                                     left to application
                                                                                                                     defaults.

  cautionary        [yes-no](../../data-types/yes-no/)                                             No                If yes, indicates
                                                                                                                     that this is a
                                                                                                                     cautionary
                                                                                                                     accidental. The
                                                                                                                     value is no if not
                                                                                                                     present.

  color             [color](../../data-types/color/)                                               No                Indicates the color
                                                                                                                     of an element.

  default-x         [tenths](../../data-types/tenths/)                                             No                Changes the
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

  default-y         [tenths](../../data-types/tenths/)                                             No                Changes the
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

  editorial         [yes-no](../../data-types/yes-no/)                                             No                If yes, indicates
                                                                                                                     that this is an
                                                                                                                     editorial
                                                                                                                     accidental. The
                                                                                                                     value is no if not
                                                                                                                     present.

  font-family       [font-family](../../data-types/font-family/)                                   No                A comma-separated
                                                                                                                     list of font names.

  font-size         [font-size](../../data-types/font-size/)                                       No                One of the CSS
                                                                                                                     sizes or a numeric
                                                                                                                     point size.

  font-style        [font-style](../../data-types/font-style/)                                     No                Normal or italic
                                                                                                                     style.

  font-weight       [font-weight](../../data-types/font-weight/)                                   No                Normal or bold
                                                                                                                     weight.

  parentheses       [yes-no](../../data-types/yes-no/)                                             No                Specifies whether
                                                                                                                     or not parentheses
                                                                                                                     are put around a
                                                                                                                     symbol for an
                                                                                                                     editorial
                                                                                                                     indication. If not
                                                                                                                     specified, it is
                                                                                                                     left to application
                                                                                                                     defaults.

  relative-x        [tenths](../../data-types/tenths/)                                             No                Changes the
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

  relative-y        [tenths](../../data-types/tenths/)                                             No                Changes the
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

  size              [symbol-size](../../data-types/symbol-size/)                                   No                Specifies the
                                                                                                                     symbol size to use
                                                                                                                     for an editorial
                                                                                                                     indication. If not
                                                                                                                     specified, it is
                                                                                                                     left to application
                                                                                                                     defaults.

  smufl             [smufl-accidental-glyph-name](../../data-types/smufl-accidental-glyph-name/)   No                References a
                                                                                                                     specific Standard
                                                                                                                     Music Font Layout
                                                                                                                     (SMuFL) accidental
                                                                                                                     glyph. This is used
                                                                                                                     both with the other
                                                                                                                     accidental value
                                                                                                                     and for
                                                                                                                     disambiguating
                                                                                                                     cases where a
                                                                                                                     single MusicXML
                                                                                                                     accidental value
                                                                                                                     could be
                                                                                                                     represented by
                                                                                                                     multiple SMuFL
                                                                                                                     glyphs.
  --------------------------------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<accidental\>](../../examples/accidental-element/), [\<alter\>
(Semitones)](../../examples/alter-element-semitones/),
[\<backup\>](../../examples/backup-element/),
[\<forward\>](../../examples/forward-element/),
[\<principal-voice\>](../../examples/principal-voice-element/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/),
[Tutorial: Tablature](../../examples/tutorial-tablature/)
