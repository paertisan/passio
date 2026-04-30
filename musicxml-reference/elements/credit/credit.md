[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> credit

# The \<credit\> element

Parent elements: [\<score-partwise\>](../score-partwise/),
[\<score-timewise\>](../score-timewise/)

The \<credit\> element represents the appearance of the title, composer,
arranger, lyricist, copyright, dedication, and other text, symbols, and
graphics that commonly appear on the first page of a score. The
\<credit-words\>, \<credit-symbol\>, and \<credit-image\> elements are
similar to the \<words\>, \<symbol\>, and \<image\> elements for
directions. However, since the credit is not part of a measure, the
default-x and default-y attributes adjust the origin relative to the
bottom left-hand corner of the page. The enclosure for \<credit-words\>
and \<credit-symbol\> is none if not specified.

By default, a series of \<credit-words\> and \<credit-symbol\> elements
within a single \<credit\> element follow one another in sequence
visually. Non-positional formatting attributes are carried over from the
previous element by default.

## Content

In this order

- [\<credit-type\>](../credit-type/) (Zero or more times)
- [\<link\>](../link/) (Zero or more times)
- [\<bookmark\>](../bookmark/) (Zero or more times)
- Exactly one of the following
  - [\<credit-image\>](../credit-image/)
  - In this order
    - Exactly one of the following
      - [\<credit-words\>](../credit-words/)
      - [\<credit-symbol\>](../credit-symbol/)
    - In this order (Zero or more times)
      - [\<link\>](../link/) (Zero or more times)
      - [\<bookmark\>](../bookmark/) (Zero or more times)
      - Exactly one of the following
        - [\<credit-words\>](../credit-words/)
        - [\<credit-symbol\>](../credit-symbol/)

## Attributes

  Name   Type                                                       Required?   Description
  ------ ---------------------------------------------------------- ----------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  id     [ID](../../data-types/xsd-ID/)                             No          Specifies an ID that is unique to the entire document.
  page   [positiveInteger](../../data-types/xsd-positiveInteger/)   No          Specifies the page number where the \<credit\> should appear. This is an integer value that starts with 1 for the first page. Its value is 1 if not specified. Since credits occur before the music, these page numbers do not refer to the page numbering specified by the \<print\> element\'s page-number attribute.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<credit-image\>](../../examples/credit-image-element/),
[\<credit-symbol\>](../../examples/credit-symbol-element/),
[\<credit\>](../../examples/credit-element/)
