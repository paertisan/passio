[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> score-part

# The \<score-part\> element

Parent element: [\<part-list\>](../part-list/)

The \<score-part\> element collects part-wide information for each part
in a score. Often each MusicXML part corresponds to a track in a
Standard MIDI Format 1 file. In this case, the \<midi-device\> element
is used to make a MIDI device or port assignment for the given track or
specific MIDI instruments. Initial \<midi-instrument\> assignments may
be made here as well.

## Content

In this order

- [\<identification\>](../identification/) (Optional)
- [\<part-link\>](../part-link/) (Zero or more times)
- [\<part-name\>](../part-name/) (Required)
- [\<part-name-display\>](../part-name-display/) (Optional)
- [\<part-abbreviation\>](../part-abbreviation/) (Optional)
- [\<part-abbreviation-display\>](../part-abbreviation-display/)
  (Optional)
- [\<group\>](../group/) (Zero or more times)
- [\<score-instrument\>](../score-instrument/) (Zero or more times)
- [\<player\>](../player/) (Zero or more times)
- In this order (Zero or more times)
  - [\<midi-device\>](../midi-device/) (Optional)
  - [\<midi-instrument\>](../midi-instrument/) (Optional)

## Attributes

  Name   Type                             Required?   Description
  ------ -------------------------------- ----------- -------------
  id     [ID](../../data-types/xsd-ID/)   Yes         

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<ensemble\>](../../examples/ensemble-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<instrument-link\>](../../examples/instrument-link-element/),
[\<midi-device\>](../../examples/midi-device-element/),
[\<midi-instrument\>](../../examples/midi-instrument-element/),
[\<part-link\>](../../examples/part-link-element/),
[\<score-timewise\>](../../examples/score-timewise-element/),
[\<virtual-instrument\>](../../examples/virtual-instrument-element/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/),
[Tutorial: Chord Symbols](../../examples/tutorial-chord-symbols/),
[Tutorial: Hello, World](../../examples/tutorial-hello-world/),
[Tutorial: Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
