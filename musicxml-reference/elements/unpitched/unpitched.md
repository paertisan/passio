[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> unpitched

# The \<unpitched\> element

Parent element: [\<note\>](../note/)

![](../../../static/elements/unpitched.png)\
The \<unpitched\> element represents notes that are notated on the staff
but lack definite pitch, such as unpitched percussion and speaking
voice. If the child elements are not present, the note is placed on the
middle line of the staff. This is generally used with a one-line staff.
Notes in percussion clef should always use an \<unpitched\> element
rather than a \<pitch\> element.

## Content

In this order (Optional)

- [\<display-step\>](../display-step/) (Required)
- [\<display-octave\>](../display-octave/) (Required)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<except-voice\>](../../examples/except-voice-element/),
[\<unpitched\>](../../examples/unpitched-element/), [Tutorial:
Percussion](../../examples/tutorial-percussion/)
