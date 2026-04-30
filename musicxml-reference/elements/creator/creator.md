[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> creator

# The \<creator\> element

Parent element: [\<identification\>](../identification/)

The \<creator\> element describes the creators of the score. This is
similar to the [Dublin Core creator
element](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/elements11/creator/).
The MusicXML format does not use the creator / contributor distinction
from Dublin Core.

## Content

[string](../../data-types/xsd-string/)

## Attributes

  Name   Type                                   Required?   Description
  ------ -------------------------------------- ----------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  type   [token](../../data-types/xsd-token/)   No          Distinguishes different creative contributions. Thus there can be multiple \<creator\> elements within an \<identification\> element. Standard values are composer, lyricist, and arranger. Other values may be used for different types of creative roles. This attribute should usually be used even if there is just a single \<creator\> element.

## Examples

This element is used in the following examples:

[\<identification\>](../../examples/identification-element/),
[\<movement-number\> and
\<movement-title\>](../../examples/movement-number-and-movement-title-elements/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/)
