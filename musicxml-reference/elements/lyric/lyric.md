[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> lyric

# The \<lyric\> element

Parent element: [\<note\>](../note/)

![](../../../static/elements/lyric.png)\
The \<lyric\> element represents text underlays for lyrics. Two \<text\>
elements that are not separated by an \<elision\> element are part of
the same syllable, but may have different text formatting. A second
\<syllabic\> element is not allowed unless preceded by an \<elision\>
element.

If not otherwise specified:\

- The justify value is center.
- The placement value is below.
- The valign value is baseline.
- The halign value matches the justify value.

The print-object attribute can override a \<note\>\'s print-lyric
attribute in cases where only some lyrics on a note are printed, as when
lyrics for later verses are printed in a block of text rather than with
each note.

## Content

In this order

- Exactly one of the following
  - In this order
    - [\<syllabic\>](../syllabic/) (Optional)
    - [\<text\>](../text/) (Required)
    - In this order (Zero or more times)
      - In this order (Optional)
        - [\<elision\>](../elision/) (Required)
        - [\<syllabic\>](../syllabic/) (Optional)
      - [\<text\>](../text/) (Required)
    - [\<extend\>](../extend/) (Optional)
  - [\<extend\>](../extend/)
  - [\<laughing\>](../laughing/)
  - [\<humming\>](../humming/)
- [\<end-line\>](../end-line/) (Optional)
- [\<end-paragraph\>](../end-paragraph/) (Optional)
- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)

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

  id                [ID](../../data-types/xsd-ID/)                             No                Specifies an ID
                                                                                                 that is unique to
                                                                                                 the entire
                                                                                                 document.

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

  name              [token](../../data-types/xsd-token/)                       No                Indicates the name
                                                                                                 of the lyric type.
                                                                                                 Common examples are
                                                                                                 verse and chorus.

  number            [NMTOKEN](../../data-types/xsd-NMTOKEN/)                   No                Specifies the lyric
                                                                                                 line when multiple
                                                                                                 lines are present.

  placement         [above-below](../../data-types/above-below/)               No                Indicates whether
                                                                                                 something is above
                                                                                                 or below another
                                                                                                 element, such as a
                                                                                                 note or a notation.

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

  time-only         [time-only](../../data-types/time-only/)                   No                Specifies which
                                                                                                 lyrics are to be
                                                                                                 sung which times
                                                                                                 through a repeated
                                                                                                 section.
  ------------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<elision\>](../../examples/elision-element/),
[\<end-line\>](../../examples/end-line-element/),
[\<end-paragraph\>](../../examples/end-paragraph-element/), [\<extend\>
(Lyric)](../../examples/extend-element-lyric/),
[\<humming\>](../../examples/humming-element/),
[\<ipa\>](../../examples/ipa-element/),
[\<laughing\>](../../examples/laughing-element/),
[\<lyric\>](../../examples/lyric-element/),
[\<syllabic\>](../../examples/syllabic-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/)
