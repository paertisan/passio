[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> metronome-tied

# The \<metronome-tied\> element

Parent element: [\<metronome-note\>](../metronome-note/)

The \<metronome-tied\> element indicates the presence of a tie within a
metric relationship mark. As with the \<tied\> element, both the start
and stop of the tie should be specified, in this case within separate
\<metronome-note\> elements.

## Content

Always empty.

## Attributes

  Name   Type                                         Required?   Description
  ------ -------------------------------------------- ----------- ----------------------------------------------------
  type   [start-stop](../../data-types/start-stop/)   Yes         Indicates if this is the start or stop of the tie.

## Examples

This element is used in the following examples:

[\<metronome-arrows\>](../../examples/metronome-arrows-element/),
[\<metronome-tied\>](../../examples/metronome-tied-element/)
