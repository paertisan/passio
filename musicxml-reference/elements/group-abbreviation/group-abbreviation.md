[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> group-abbreviation

# The \<group-abbreviation\> element

Parent element: [\<part-group\>](../part-group/)

The \<group-abbreviation\> element describes the abbreviation of a
\<part-group\> element. The formatting attributes are deprecated as of
Version 2.0 in favor of the new \<group-abbreviation-display\> element.

## Content

[string](../../data-types/xsd-string/)

## Attributes

  ------------------------------------------------------------------------------------------------------------------
  Name              Type                                                       Required?         Description
  ----------------- ---------------------------------------------------------- ----------------- -------------------
  color             [color](../../data-types/color/)                           No                Indicates the color
                                                                                                 of an element.

  default-x         [tenths](../../data-types/tenths/)                         No                Changes the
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

  default-y         [tenths](../../data-types/tenths/)                         No                Changes the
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

  font-family       [font-family](../../data-types/font-family/)               No                A comma-separated
                                                                                                 list of font names.

  font-size         [font-size](../../data-types/font-size/)                   No                One of the CSS
                                                                                                 sizes or a numeric
                                                                                                 point size.

  font-style        [font-style](../../data-types/font-style/)                 No                Normal or italic
                                                                                                 style.

  font-weight       [font-weight](../../data-types/font-weight/)               No                Normal or bold
                                                                                                 weight.

  justify           [left-center-right](../../data-types/left-center-right/)   No                Indicates left,
                                                                                                 center, or right
                                                                                                 justification. The
                                                                                                 default value
                                                                                                 varies for
                                                                                                 different elements.
                                                                                                 For elements where
                                                                                                 the justify
                                                                                                 attribute is
                                                                                                 present but the
                                                                                                 halign attribute is
                                                                                                 not, the justify
                                                                                                 attribute indicates
                                                                                                 horizontal
                                                                                                 alignment as well
                                                                                                 as justification.

  relative-x        [tenths](../../data-types/tenths/)                         No                Changes the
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

  relative-y        [tenths](../../data-types/tenths/)                         No                Changes the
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
  ------------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<group-abbreviation-display\>](../../examples/group-abbreviation-display-element/),
[\<group-abbreviation\>](../../examples/group-abbreviation-element/),
[\<group-name-display\>](../../examples/group-name-display-element/)
