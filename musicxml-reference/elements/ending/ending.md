[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> ending

# The \<ending\> element

Parent element: [\<barline\>](../barline/)

![](../../../static/elements/ending.png)

The \<ending\> element represents multiple (e.g. first and second)
endings. The element text is used when the text displayed in the ending
is different than what appears in the number attribute.

## Content

[string](../../data-types/xsd-string/)

## Attributes

  ----------------------------------------------------------------------------------------------------------------------------
  Name              Type                                                                 Required?         Description
  ----------------- -------------------------------------------------------------------- ----------------- -------------------
  number            [ending-number](../../data-types/ending-number/)                     Yes               Indicates which
                                                                                                           times the ending is
                                                                                                           played, similar to
                                                                                                           the time-only
                                                                                                           attribute used by
                                                                                                           other elements.
                                                                                                           While this often
                                                                                                           represents the
                                                                                                           numeric values for
                                                                                                           what is under the
                                                                                                           ending line, it can
                                                                                                           also indicate
                                                                                                           whether an ending
                                                                                                           is played during a
                                                                                                           larger dal segno or
                                                                                                           da capo repeat.
                                                                                                           Single endings such
                                                                                                           as \"1\" or
                                                                                                           comma-separated
                                                                                                           multiple endings
                                                                                                           such as \"1,2\" may
                                                                                                           be used.

  type              [start-stop-discontinue](../../data-types/start-stop-discontinue/)   Yes               Typically, the
                                                                                                           start type is
                                                                                                           associated with the
                                                                                                           left barline of the
                                                                                                           first measure in an
                                                                                                           ending. The stop
                                                                                                           and discontinue
                                                                                                           types are
                                                                                                           associated with the
                                                                                                           right barline of
                                                                                                           the last measure in
                                                                                                           an ending. Stop is
                                                                                                           used when the
                                                                                                           ending mark
                                                                                                           concludes with a
                                                                                                           downward jog, as is
                                                                                                           typical for first
                                                                                                           endings.
                                                                                                           Discontinue is used
                                                                                                           when there is no
                                                                                                           downward jog, as is
                                                                                                           typical for second
                                                                                                           endings that do not
                                                                                                           conclude a piece.

  color             [color](../../data-types/color/)                                     No                Indicates the color
                                                                                                           of an element.

  default-x         [tenths](../../data-types/tenths/)                                   No                Changes the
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

  default-y         [tenths](../../data-types/tenths/)                                   No                Changes the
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

  end-length        [tenths](../../data-types/tenths/)                                   No                Specifies the
                                                                                                           length of the
                                                                                                           ending jog.

  font-family       [font-family](../../data-types/font-family/)                         No                A comma-separated
                                                                                                           list of font names.

  font-size         [font-size](../../data-types/font-size/)                             No                One of the CSS
                                                                                                           sizes or a numeric
                                                                                                           point size.

  font-style        [font-style](../../data-types/font-style/)                           No                Normal or italic
                                                                                                           style.

  font-weight       [font-weight](../../data-types/font-weight/)                         No                Normal or bold
                                                                                                           weight.

  print-object      [yes-no](../../data-types/yes-no/)                                   No                Specifies whether
                                                                                                           or not to print an
                                                                                                           object. It is yes
                                                                                                           if not specified.

  relative-x        [tenths](../../data-types/tenths/)                                   No                Changes the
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

  relative-y        [tenths](../../data-types/tenths/)                                   No                Changes the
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

  system            [system-relation](../../data-types/system-relation/)                 No                Distinguishes
                                                                                                           elements that are
                                                                                                           associated with a
                                                                                                           system rather than
                                                                                                           the particular part
                                                                                                           where the element
                                                                                                           appears.

  text-x            [tenths](../../data-types/tenths/)                                   No                An offset that
                                                                                                           specifies where the
                                                                                                           start of the ending
                                                                                                           text appears,
                                                                                                           relative to the
                                                                                                           start of the ending
                                                                                                           line.

  text-y            [tenths](../../data-types/tenths/)                                   No                An offset that
                                                                                                           specifies where the
                                                                                                           baseline of ending
                                                                                                           text appears,
                                                                                                           relative to the
                                                                                                           start of the ending
                                                                                                           line.
  ----------------------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<ending\>](../../examples/ending-element/)
