[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part-group

# The \<part-group\> element

Parent element: [\<part-list\>](../part-list/)

The \<part-group\> element indicates groupings of parts in the score,
usually indicated by braces and brackets. Braces that are used for
multi-staff parts should be defined in the \<attributes\> element for
that part. The \<part-group\> start element appears before the first
\<score-part\> in the group. The \<part-group\> stop element appears
after the last \<score-part\> in the group.

As with parts, a \<part-group\> can have a name and abbreviation. Values
for the child elements are ignored at the stop of a \<part-group\>.

A \<part-group\> element is not needed for a single multi-staff part. By
default, multi-staff parts include a brace symbol and (if appropriate
given the \<bar-style\>) common barlines. The symbol formatting for a
multi-staff part can be more fully specified using the \<part-symbol\>
element.

## Content

In this order

- [\<group-name\>](../group-name/) (Optional)
- [\<group-name-display\>](../group-name-display/) (Optional)
- [\<group-abbreviation\>](../group-abbreviation/) (Optional)
- [\<group-abbreviation-display\>](../group-abbreviation-display/)
  (Optional)
- [\<group-symbol\>](../group-symbol/) (Optional)
- [\<group-barline\>](../group-barline/) (Optional)
- [\<group-time\>](../group-time/) (Optional)
- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)

## Attributes

  Name     Type                                         Required?   Description
  -------- -------------------------------------------- ----------- ----------------------------------------------------------------------------------------------------------------------------------
  type     [start-stop](../../data-types/start-stop/)   Yes         Indicates the start or stop of the \<part-group\>.
  number   [token](../../data-types/xsd-token/)         No          Distinguishes overlapping and nested \<part-group\> elements, not a sequence of \<part-group\> elements. The default value is 1.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<group-abbreviation-display\>](../../examples/group-abbreviation-display-element/),
[\<group-abbreviation\>](../../examples/group-abbreviation-element/),
[\<group-barline\>](../../examples/group-barline-element/),
[\<group-name-display\>](../../examples/group-name-display-element/),
[\<group-time\>](../../examples/group-time-element/)
