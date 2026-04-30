[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> ornaments

# The \<ornaments\> element

Parent element: [\<notations\>](../notations/)

Ornaments can be any of several types, followed optionally by
accidentals. The \<accidental-mark\> element\'s content is represented
the same as an \<accidental\> element, but with a different name to
reflect the different musical meaning.

## Content

In this order (Zero or more times)

- Exactly one of the following
  - [\<trill-mark\>](../trill-mark/)
  - [\<turn\>](../turn/)
  - [\<delayed-turn\>](../delayed-turn/)
  - [\<inverted-turn\>](../inverted-turn/)
  - [\<delayed-inverted-turn\>](../delayed-inverted-turn/)
  - [\<vertical-turn\>](../vertical-turn/)
  - [\<inverted-vertical-turn\>](../inverted-vertical-turn/)
  - [\<shake\>](../shake/)
  - [\<wavy-line\>](../wavy-line/)
  - [\<mordent\>](../mordent/)
  - [\<inverted-mordent\>](../inverted-mordent/)
  - [\<schleifer\>](../schleifer/)
  - [\<tremolo\>](../tremolo/)
  - [\<haydn\>](../haydn/)
  - [\<other-ornament\>](../other-ornament/)
- [\<accidental-mark\>](../accidental-mark/) (Zero or more times)

## Attributes

  Name   Type                             Required?   Description
  ------ -------------------------------- ----------- --------------------------------------------------------
  id     [ID](../../data-types/xsd-ID/)   No          Specifies an ID that is unique to the entire document.

## Examples

This element is used in the following examples:

[\<accidental-mark\>
(Ornament)](../../examples/accidental-mark-element-ornament/),
[\<delayed-inverted-turn\>](../../examples/delayed-inverted-turn-element/),
[\<delayed-turn\>](../../examples/delayed-turn-element/),
[\<haydn\>](../../examples/haydn-element/),
[\<inverted-mordent\>](../../examples/inverted-mordent-element/),
[\<inverted-turn\>](../../examples/inverted-turn-element/),
[\<inverted-vertical-turn\>](../../examples/inverted-vertical-turn-element/),
[\<level\>](../../examples/level-element/),
[\<mordent\>](../../examples/mordent-element/),
[\<schleifer\>](../../examples/schleifer-element/),
[\<shake\>](../../examples/shake-element/), [\<tremolo\>
(Double)](../../examples/tremolo-element-double/), [\<tremolo\>
(Single)](../../examples/tremolo-element-single/),
[\<trill-mark\>](../../examples/trill-mark-element/),
[\<turn\>](../../examples/turn-element/),
[\<vertical-turn\>](../../examples/vertical-turn-element/),
[\<wavy-line\>](../../examples/wavy-line-element/)
