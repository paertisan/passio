[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> concert-score

# The \<concert-score\> element

Parent element: [\<defaults\>](../defaults/)

The presence of a \<concert-score\> element indicates that a score is
displayed in concert pitch. It is used for scores that contain parts for
transposing instruments.

A document with a \<concert-score\> element may not contain any
\<transpose\> elements that have non-zero values for either the
\<diatonic\> or \<chromatic\> elements. Concert scores may include
octave transpositions, so \<transpose\> elements with a \<double\>
element or a non-zero \<octave-change\> element value are permitted.

## Content

Always empty.

## Attributes

None.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/)
