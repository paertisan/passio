[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> offset

# The \<offset\> element

Parent elements: [\<direction\>](../direction/),
[\<harmony\>](../harmony/), [\<listening\>](../listening/),
[\<sound\>](../sound/)

An \<offset\> is represented in terms of divisions, and indicates where
the direction will appear relative to the current musical location. The
current musical location is always within the current measure, even at
the end of a measure. If an element within a \<direction\> includes a
default-x attribute, the \<offset\> value will be ignored when
determining the appearance of that element.

## Content

[divisions](../../data-types/divisions/)

## Attributes

  Name    Type                                 Required?   Description
  ------- ------------------------------------ ----------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  sound   [yes-no](../../data-types/yes-no/)   No          The offset affects the visual appearance of the direction. If the sound attribute is yes, then the offset affects playback and listening too. If it is no, then any \<sound\> or \<listening\> associated with the \<direction\> takes effect at the current location. It is no if not specified for compatibility with earlier MusicXML versions.

## Examples

This element is used in the following examples:

[\<bracket\>](../../examples/bracket-element/),
[\<damp-all\>](../../examples/damp-all-element/),
[\<damp\>](../../examples/damp-element/),
[\<forward\>](../../examples/forward-element/),
[\<n\>](../../examples/n-element/),
[\<octave-shift\>](../../examples/octave-shift-element/), [\<pedal\>
(Symbols)](../../examples/pedal-element-symbols/),
[\<wedge\>](../../examples/wedge-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/)
