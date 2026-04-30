[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> transpose

# The \<transpose\> element

Parent element: [\<attributes\>](../attributes/)

The \<transpose\> element represents what must be added to a written
pitch to get a correct sounding pitch. It is used for encoding parts for
transposing instruments that are in written vs. concert pitch.

## Content

In this order

- [\<diatonic\>](../diatonic/) (Optional)
- [\<chromatic\>](../chromatic/) (Required)
- [\<octave-change\>](../octave-change/) (Optional)
- [\<double\>](../double/) (Optional)

## Attributes

  Name     Type                                             Required?   Description
  -------- ------------------------------------------------ ----------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  id       [ID](../../data-types/xsd-ID/)                   No          Specifies an ID that is unique to the entire document.
  number   [staff-number](../../data-types/staff-number/)   No          Allows a transposition to apply to only the specified staff in the part. If absent, the transposition applies to all staves in the part. Per-staff transposition is most often used in parts that represent multiple instruments.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<double\>](../../examples/double-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<octave-change\>](../../examples/octave-change-element/),
[\<staff-type\>](../../examples/staff-type-element/),
[\<transpose\>](../../examples/transpose-element/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
