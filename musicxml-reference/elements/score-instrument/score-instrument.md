[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> score-instrument

# The \<score-instrument\> element

Parent element: [\<score-part\>](../score-part/)

The \<score-instrument\> element represents a single instrument within a
\<score-part\>. As with the \<score-part\> element, each
\<score-instrument\> has a required ID attribute, a name, and an
optional abbreviation.

A \<score-instrument\> element is also required if the score specifies
MIDI 1.0 channels, banks, or programs. An initial \<midi-instrument\>
assignment can also be made here. MusicXML software should be able to
automatically assign reasonable channels and instruments without these
elements in simple cases, such as where part names match General MIDI
instrument names.

The \<score-instrument\> element can also distinguish multiple
instruments of the same type that are on the same part, such as Clarinet
1 and Clarinet 2 instruments within a Clarinets 1 and 2 part.

## Content

In this order

- [\<instrument-name\>](../instrument-name/) (Required)
- [\<instrument-abbreviation\>](../instrument-abbreviation/) (Optional)
- In this order
  - [\<instrument-sound\>](../instrument-sound/) (Optional)
  - Zero or one of the following
    - [\<solo\>](../solo/)
    - [\<ensemble\>](../ensemble/)
  - [\<virtual-instrument\>](../virtual-instrument/) (Optional)

## Attributes

  Name   Type                             Required?   Description
  ------ -------------------------------- ----------- ------------------------------------------------------------------------------
  id     [ID](../../data-types/xsd-ID/)   Yes         An identifier for this \<score-instrument\> that is unique to this document.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<ensemble\>](../../examples/ensemble-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<instrument-link\>](../../examples/instrument-link-element/),
[\<midi-device\>](../../examples/midi-device-element/),
[\<midi-instrument\>](../../examples/midi-instrument-element/),
[\<part-link\>](../../examples/part-link-element/),
[\<virtual-instrument\>](../../examples/virtual-instrument-element/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/),
[Tutorial: Chord Symbols](../../examples/tutorial-chord-symbols/),
[Tutorial: Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
