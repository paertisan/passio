[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> score-timewise

# The \<score-timewise\> element

Parent elements: None

The \<score-timewise\> element is the root element for a timewise
MusicXML score. It includes score header information followed by a
series of \<measure\> elements with \<part\> elements inside.

## Content

In this order

- In this order
  - [\<work\>](../work/) (Optional)
  - [\<movement-number\>](../movement-number/) (Optional)
  - [\<movement-title\>](../movement-title/) (Optional)
  - [\<identification\>](../identification/) (Optional)
  - [\<defaults\>](../defaults/) (Optional)
  - [\<credit\>](../credit/) (Zero or more times)
  - [\<part-list\>](../part-list/) (Required)
- [\<measure\>](../measure-timewise/) (One or more times)

## Attributes

  Name      Type                                   Required?   Description
  --------- -------------------------------------- ----------- --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  version   [token](../../data-types/xsd-token/)   No          The version attribute was added in Version 1.1 for the score-partwise and score-timewise documents. It provides an easier way to get version information than through the MusicXML public ID. The default value is 1.0 to make it possible for programs that handle later versions to distinguish earlier version files reliably. Programs that write MusicXML 1.1 or later files should set this attribute.

## Examples

This element is used in the following examples:

[\<score-timewise\>](../../examples/score-timewise-element/)
