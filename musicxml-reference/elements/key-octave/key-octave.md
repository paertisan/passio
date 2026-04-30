[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> key-octave

# The \<key-octave\> element

Parent element: [\<key\>](../key/)

The \<key-octave\> element specifies in which octave an element of a key
signature appears. The content specifies the octave value using the same
values as the \<display-octave\> element.

## Content

[octave](../../data-types/octave/)

## Attributes

  Name     Type                                                       Required?   Description
  -------- ---------------------------------------------------------- ----------- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  number   [positiveInteger](../../data-types/xsd-positiveInteger/)   Yes         A positive integer that refers to the key signature element in left-to-right order.
  cancel   [yes-no](../../data-types/yes-no/)                         No          If set to yes, then the number refers to the canceling key signature specified by the \<cancel\> element in the parent \<key\> element. It cannot be set to yes if there is no corresponding \<cancel\> element within the parent \<key\> element. It is no if absent.

## Examples

This element is used in the following examples:

[\<key-octave\>](../../examples/key-octave-element/)
