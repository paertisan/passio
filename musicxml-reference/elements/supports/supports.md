[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> supports

# The \<supports\> element

Parent element: [\<encoding\>](../encoding/)

The \<supports\> element indicates if a MusicXML encoding supports a
particular MusicXML element. This is recommended for elements like
\<beam\>, \<stem\>, and \<accidental\>, where the absence of an element
is ambiguous if you do not know if the encoding supports that element.
It also allows programs to indicate support for specific attributes, or
specific attributes with specific values. This lets applications
communicate, for example, that all system and/or page breaks are
contained in the MusicXML file.

## Content

Always empty.

## Attributes

  Name        Type                                       Required?   Description
  ----------- ------------------------------------------ ----------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  element     [NMTOKEN](../../data-types/xsd-NMTOKEN/)   Yes         Indicates the element that is supported or not by the encoding.
  type        [yes-no](../../data-types/yes-no/)         Yes         If yes, the absence of a particular element with a specified attribute or value is meaningful. It indicates that this information is not present in the score. If no, the absence is not meaningful because the encoding does not include this type of information.
  attribute   [NMTOKEN](../../data-types/xsd-NMTOKEN/)   No          Indicates a specific element attribute that is supported or not by the encoding.
  value       [token](../../data-types/xsd-token/)       No          Indicates a specific attribute value that is supported or not by the encoding. Only used together with the attribute attribute.

## Examples

This element is used in the following examples:

[\<identification\>](../../examples/identification-element/),
[\<supports\>](../../examples/supports-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial: Chord
Symbols](../../examples/tutorial-chord-symbols/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
