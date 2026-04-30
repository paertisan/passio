[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part-transpose

# The \<part-transpose\> element

Parent element: [\<for-part\>](../for-part/)

The child elements of the \<part-transpose\> element have the same
meaning as for the \<transpose\> element. However that meaning applies
to a transposed part created from the existing score file.

The \<chromatic\> element in a \<part-transpose\> element will usually
have a non-zero value, since octave transpositions can be represented in
concert scores using the \<transpose\> element.

## Content

In this order

- [\<diatonic\>](../diatonic/) (Optional)
- [\<chromatic\>](../chromatic/) (Required)
- [\<octave-change\>](../octave-change/) (Optional)
- [\<double\>](../double/) (Optional)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/)
