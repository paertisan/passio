[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> haydn

# The \<haydn\> element

Parent element: [\<ornaments\>](../ornaments/)

![](../../../static/elements/haydn.png)

The \<haydn\> element represents the Haydn ornament. This is defined in
the Standard Music Font Layout (SMuFL) as ornamentHaydn.

## Content

Always empty.

## Attributes

  ----------------------------------------------------------------------------------------------------------
  Name              Type                                               Required?         Description
  ----------------- -------------------------------------------------- ----------------- -------------------
  accelerate        [yes-no](../../data-types/yes-no/)                 No                If yes, the trill
                                                                                         accelerates during
                                                                                         playback. It is no
                                                                                         if not specified.

  beats             [trill-beats](../../data-types/trill-beats/)       No                The number of
                                                                                         distinct notes
                                                                                         during playback,
                                                                                         counting the
                                                                                         starting note but
                                                                                         not the two-note
                                                                                         turn. It is 3 if
                                                                                         not specified.

  color             [color](../../data-types/color/)                   No                Indicates the color
                                                                                         of an element.

  default-x         [tenths](../../data-types/tenths/)                 No                Changes the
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

  default-y         [tenths](../../data-types/tenths/)                 No                Changes the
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

  font-family       [font-family](../../data-types/font-family/)       No                A comma-separated
                                                                                         list of font names.

  font-size         [font-size](../../data-types/font-size/)           No                One of the CSS
                                                                                         sizes or a numeric
                                                                                         point size.

  font-style        [font-style](../../data-types/font-style/)         No                Normal or italic
                                                                                         style.

  font-weight       [font-weight](../../data-types/font-weight/)       No                Normal or bold
                                                                                         weight.

  last-beat         [percent](../../data-types/percent/)               No                The percentage of
                                                                                         the way through the
                                                                                         duration for
                                                                                         landing on the last
                                                                                         beat. It is 24 if
                                                                                         not specified.

  placement         [above-below](../../data-types/above-below/)       No                Indicates whether
                                                                                         something is above
                                                                                         or below another
                                                                                         element, such as a
                                                                                         note or a notation.

  relative-x        [tenths](../../data-types/tenths/)                 No                Changes the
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

  relative-y        [tenths](../../data-types/tenths/)                 No                Changes the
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

  second-beat       [percent](../../data-types/percent/)               No                The percentage of
                                                                                         the way through the
                                                                                         duration for
                                                                                         landing on the
                                                                                         second beat. It is
                                                                                         12 if not
                                                                                         specified.

  start-note        [start-note](../../data-types/start-note/)         No                The starting note
                                                                                         for playback,
                                                                                         relative to the
                                                                                         current note. It is
                                                                                         main if not
                                                                                         specified.

  trill-step        [trill-step](../../data-types/trill-step/)         No                The alternating
                                                                                         note for playback,
                                                                                         relative to the
                                                                                         current note. It is
                                                                                         whole if not
                                                                                         specified.

  two-note-turn     [two-note-turn](../../data-types/two-note-turn/)   No                Specifies the
                                                                                         two-note turn
                                                                                         included at the end
                                                                                         of the trill, if
                                                                                         any. It is none if
                                                                                         not specified.
  ----------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<haydn\>](../../examples/haydn-element/)
