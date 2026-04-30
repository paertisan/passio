[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> rights

# The \<rights\> element

Parent element: [\<identification\>](../identification/)

The \<rights\> element contains copyright and other intellectual
property notices. This is similar to the [Dublin Core rights
element](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/elements11/rights/).
Words, music, and derivatives can have different types, so multiple
\<rights\> elements with different type attributes are supported.

## Content

[string](../../data-types/xsd-string/)

## Attributes

  Name   Type                                   Required?   Description
  ------ -------------------------------------- ----------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------
  type   [token](../../data-types/xsd-token/)   No          Standard type values are music, words, and arrangement, but other types may be used. This attribute is only needed when there are multiple \<rights\> elements.

## Examples

This element is used in the following examples:

[\<identification\>](../../examples/identification-element/), [Tutorial:
Après un rêve](../../examples/tutorial-apres-un-reve/)
