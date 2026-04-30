[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part-name

# The \<part-name\> element

Parent element: [\<score-part\>](../score-part/)

The \<part-name\> and \<part-abbreviation\> elements describe the name
and abbreviation of a \<score-part\> element, respectively. Formatting
attributes for these elements were deprecated in Version 2.0 in favor of
the \<part-name-display\> and \<part-abbreviation-display\> elements.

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

  print-object      [yes-no](../../data-types/yes-no/)                         No                Specifies whether
                                                                                                 or not to print an
                                                                                                 object. It is yes
                                                                                                 if not specified.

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

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<ensemble\>](../../examples/ensemble-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<instrument-link\>](../../examples/instrument-link-element/),
[\<midi-device\>](../../examples/midi-device-element/),
[\<midi-instrument\>](../../examples/midi-instrument-element/),
[\<part-link\>](../../examples/part-link-element/),
[\<score-timewise\>](../../examples/score-timewise-element/),
[\<virtual-instrument\>](../../examples/virtual-instrument-element/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/),
[Tutorial: Chord Symbols](../../examples/tutorial-chord-symbols/),
[Tutorial: Hello, World](../../examples/tutorial-hello-world/),
[Tutorial: Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
