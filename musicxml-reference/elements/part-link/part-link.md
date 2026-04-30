[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> part-link

# The \<part-link\> element

Parent element: [\<score-part\>](../score-part/)

The \<part-link\> element allows MusicXML data for both score and parts
to be contained within a single compressed MusicXML file. It links a
\<score-part\> from a score document to MusicXML documents that contain
parts data. In the case of a single compressed MusicXML file, the link
href values are paths that are relative to the root folder of the zip
file.

## Content

In this order

- [\<instrument-link\>](../instrument-link/) (Zero or more times)
- [\<group-link\>](../group-link/) (Zero or more times)

## Attributes

  Name            Type                                               Required?   Description
  --------------- -------------------------------------------------- ----------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  xlink:href      [anyURI](../../data-types/xsd-anyURI/)             Yes         The href attribute provides the data that allows an application to find a remote resource or resource fragment. See the [definition in the XML Linking Language recommendation](https://www.w3.org/TR/xlink11/#link-locators).
  xlink:actuate   [xlink:actuate](../../data-types/xlink-actuate/)   No          The actuate attribute is used to communicate the desired timing of traversal from the starting resource to the ending resource. The default value is onRequest. See the [definition in the XML Linking Language recommendation](https://www.w3.org/TR/xlink11/#link-behaviors).
  xlink:role      [token](../../data-types/xsd-token/)               No          The role attribute indicates a property of the link. See the [definition in the XML Linking Language recommendation](https://www.w3.org/TR/xlink11/#link-semantics).
  xlink:show      [xlink:show](../../data-types/xlink-show/)         No          The show attribute is used to communicate the desired presentation of the ending resource on traversal from the starting resource. The default value is replace. See the [definition in the XML Linking Language recommendation](https://www.w3.org/TR/xlink11/#link-behaviors).
  xlink:title     [token](../../data-types/xsd-token/)               No          The title attribute describes the meaning of a link or resource in a human-readable fashion. See the [definition in the XML Linking Language recommendation](https://www.w3.org/TR/xlink11/#link-semantics).
  xlink:type      [xlink:type](../../data-types/xlink-type/)         No          The type attribute identifies XLink element types. In MusicXML, the value is always simple. See the [definition in the XML Linking Language recommendation](https://www.w3.org/TR/xlink11/#link-types).

## Examples

This element is used in the following examples:

[\<instrument-link\>](../../examples/instrument-link-element/),
[\<part-link\>](../../examples/part-link-element/)
