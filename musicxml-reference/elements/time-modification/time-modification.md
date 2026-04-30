[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> time-modification

# The \<time-modification\> element

Parent element: [\<note\>](../note/)

Time modification indicates tuplets, double-note tremolos, and other
durational changes. A \<time-modification\> element shows how the
cumulative, sounding effect of tuplets and double-note tremolos compare
to the written note type represented by the \<type\> and \<dot\>
elements. Nested tuplets and other notations that use more detailed
information need both the \<time-modification\> and \<tuplet\> elements
to be represented accurately.

## Content

In this order

- [\<actual-notes\>](../actual-notes/) (Required)
- [\<normal-notes\>](../normal-notes/) (Required)
- In this order (Optional)
  - [\<normal-type\>](../normal-type/) (Required)
  - [\<normal-dot\>](../normal-dot/) (Zero or more times)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<beam\>](../../examples/beam-element/),
[\<normal-dot\>](../../examples/normal-dot-element/),
[\<time-modification\>](../../examples/time-modification-element/),
[\<tremolo\> (Double)](../../examples/tremolo-element-double/),
[\<tuplet-dot\>](../../examples/tuplet-dot-element/), [\<tuplet\>
(Nested)](../../examples/tuplet-element-nested/), [\<tuplet\>
(Regular)](../../examples/tuplet-element-regular/),
[\<voice\>](../../examples/voice-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/)
