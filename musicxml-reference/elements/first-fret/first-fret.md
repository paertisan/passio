[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> first-fret

# The \<first-fret\> element

Parent element: [\<frame\>](../frame/)

The \<first-fret\> element indicates which fret is shown in the top
space of the frame; it is fret 1 if the element is not present.

## Content

[positiveInteger](../../data-types/xsd-positiveInteger/)

## Attributes

  Name       Type                                         Required?   Description
  ---------- -------------------------------------------- ----------- -----------------------------------------------------------------------
  location   [left-right](../../data-types/left-right/)   No          Indicates whether the text appears to the left or right of the frame.
  text       [token](../../data-types/xsd-token/)         No          Indicates how the first fret is represented in the fret diagram.

## Examples

This element is used in the following examples:

[\<barre\>](../../examples/barre-element/), [\<fret\>
(Frame)](../../examples/fret-element-frame/), [Tutorial: Chord
Symbols](../../examples/tutorial-chord-symbols/)
