[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> metronome-beam

# The \<metronome-beam\> element

Parent element: [\<metronome-note\>](../metronome-note/)

![](../../../static/elements/metronome-beam.png)\
The \<metronome-beam\> element works like the \<beam\> element in
defining metric relationships, but does not include all the attributes
available in the \<beam\> element.

## Content

[beam-value](../../data-types/beam-value/)

## Attributes

  Name     Type                                         Required?   Description
  -------- -------------------------------------------- ----------- --------------------------------------------------------------------------------------------------------------------
  number   [beam-level](../../data-types/beam-level/)   No          Indicates eighth note through 1024th note beams using number values 1 thru 8 respectively. The default value is 1.

## Examples

This element is used in the following examples:

[\<metronome-note\>](../../examples/metronome-note-element/)
