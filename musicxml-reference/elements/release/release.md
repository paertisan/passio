[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> release

# The \<release\> element

Parent element: [\<bend\>](../bend/)

The \<release\> element indicates that a bend is a release rather than a
normal bend or pre-bend. The first-beat and last-beat attributes of the
parent \<bend\> element are relative to the original note position, not
this offset value.

## Content

Always empty.

## Attributes

  Name     Type                                       Required?   Description
  -------- ------------------------------------------ ----------- ----------------------------------------------------------------------------------------
  offset   [divisions](../../data-types/divisions/)   No          Specifies where the release starts in terms of divisions relative to the current note.

## Examples

This element is used in the following examples:

[\<release\>](../../examples/release-element/)
