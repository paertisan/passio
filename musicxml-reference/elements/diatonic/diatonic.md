[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> diatonic

# The \<diatonic\> element

Parent elements: [\<part-transpose\>](../part-transpose/),
[\<transpose\>](../transpose/)

The \<diatonic\> element specifies the number of pitch steps needed to
go from written to sounding pitch. This allows for correct spelling of
enharmonic transpositions. This value does not include \<octave-change\>
values; the values for both elements need to be added to the written
pitch to get the correct sounding pitch.

## Content

[integer](../../data-types/xsd-integer/)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<octave-change\>](../../examples/octave-change-element/),
[\<staff-type\>](../../examples/staff-type-element/),
[\<transpose\>](../../examples/transpose-element/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
