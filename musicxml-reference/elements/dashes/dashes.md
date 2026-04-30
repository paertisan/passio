[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> dashes

# The \<dashes\> element

Parent element: [\<direction-type\>](../direction-type/)

![](../../../static/elements/dashes.png)

The \<dashes\> element represents dashes, used for instance with cresc.
and dim. marks.

## Content

Always empty.

## Attributes

  ----------------------------------------------------------------------------------------------------------------------
  Name              Type                                                           Required?         Description
  ----------------- -------------------------------------------------------------- ----------------- -------------------
  type              [start-stop-continue](../../data-types/start-stop-continue/)   Yes               Indicates if this
                                                                                                     is the start, stop,
                                                                                                     or continuation of
                                                                                                     the dashes.

  color             [color](../../data-types/color/)                               No                Indicates the color
                                                                                                     of an element.

  dash-length       [tenths](../../data-types/tenths/)                             No                The length of
                                                                                                     dashes in a dashed
                                                                                                     line.

  default-x         [tenths](../../data-types/tenths/)                             No                Changes the
                                                                                                     computation of the
                                                                                                     default horizontal
                                                                                                     position. The
                                                                                                     origin is changed
                                                                                                     relative to the
                                                                                                     start of the entire
                                                                                                     current measure, at
                                                                                                     either the left
                                                                                                     barline or the
                                                                                                     start of the
                                                                                                     system. Positive x
                                                                                                     is right and
                                                                                                     negative x is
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

  id                [ID](../../data-types/xsd-ID/)                                 No                Specifies an ID
                                                                                                     that is unique to
                                                                                                     the entire
                                                                                                     document.

  number            [number-level](../../data-types/number-level/)                 No                Distinguishes
                                                                                                     multiple dashes
                                                                                                     when they overlap
                                                                                                     in MusicXML
                                                                                                     document order.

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

  space-length      [tenths](../../data-types/tenths/)                             No                The length of
                                                                                                     spaces in a dashed
                                                                                                     line.
  ----------------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<dashes\>](../../examples/dashes-element/)
