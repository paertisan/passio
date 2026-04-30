[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> multiple-rest

# The \<multiple-rest\> element

Parent element: [\<measure-style\>](../measure-style/)

![](../../../static/elements/multiple-rest.png)

The \<multiple-rest\> element indicates multiple rests that span several
measures. The element text indicates the number of measures in the
multiple rest.

## Content

[positiveInteger](../../data-types/xsd-positiveInteger/)

## Attributes

  Name          Type                                 Required?   Description
  ------------- ------------------------------------ ----------- ---------------------------------------------------------------------------------------------------------------------------------
  use-symbols   [yes-no](../../data-types/yes-no/)   No          Specifies whether the multiple rests uses the 1-bar / 2-bar / 4-bar rest symbols, or a single shape. It is no if not specified.

## Examples

This element is used in the following examples:

[\<multiple-rest\>](../../examples/multiple-rest-element/)
