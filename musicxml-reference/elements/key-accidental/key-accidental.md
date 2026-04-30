[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> key-accidental

# The \<key-accidental\> element

Parent element: [\<key\>](../key/)

Non-traditional key signatures are represented using a list of altered
tones. The \<key-accidental\> element indicates the accidental to be
displayed in the key signature, represented in the same manner as the
\<accidental\> element. It is used for disambiguating microtonal
accidentals. The different element names indicate the different meaning
of altering notes in a scale versus altering a sounding pitch.

## Content

[accidental-value](../../data-types/accidental-value/)

## Attributes

  Name    Type                                                                           Required?   Description
  ------- ------------------------------------------------------------------------------ ----------- --------------------------------------------------------------------------------------------------
  smufl   [smufl-accidental-glyph-name](../../data-types/smufl-accidental-glyph-name/)   No          Specifies a Standard Music Font Layout (SMuFL) accidental character by its canonical glyph name.

## Examples

This element is used in the following examples:

[\<key\> (Non-Traditional)](../../examples/key-element-non-traditional/)
