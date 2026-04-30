[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> lyric-language

# The \<lyric-language\> element

Parent element: [\<defaults\>](../defaults/)

The \<lyric-language\> element specifies the default language for a
particular name and number of lyric.

## Content

Always empty.

## Attributes

  Name       Type                                       Required?   Description
  ---------- ------------------------------------------ ----------- -----------------------------------------------------------------------------------------------------------------
  xml:lang   [xml:lang](../../data-types/xml-lang/)     Yes         The default language for the specified lyric name and number.
  name       [token](../../data-types/xsd-token/)       No          The lyric name for which this is the default, corresponding to the name attribute in the \<lyric\> element.
  number     [NMTOKEN](../../data-types/xsd-NMTOKEN/)   No          The lyric number for which this is the default, corresponding to the number attribute in the \<lyric\> element.

## Examples

This element is used in the following examples:

[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/)
