[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> for-part

# The \<for-part\> element

Parent element: [\<attributes\>](../attributes/)

The \<for-part\> element is used in a concert score to indicate the
transposition for a transposed part created from that score. It is only
used in score files that contain a \<concert-score\> element in the
\<defaults\> element. This allows concert scores with transposed parts
to be represented in a single uncompressed MusicXML file.

## Content

In this order

- [\<part-clef\>](../part-clef/) (Optional)
- [\<part-transpose\>](../part-transpose/) (Required)

## Attributes

  Name     Type                                             Required?   Description
  -------- ------------------------------------------------ ----------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  id       [ID](../../data-types/xsd-ID/)                   No          Specifies an ID that is unique to the entire document.
  number   [staff-number](../../data-types/staff-number/)   No          Allows a transposition to apply to only the specified staff in the part. If absent, the transposition applies to all staves in the part. Per-staff transposition is most often used in parts that represent multiple instruments.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/)
