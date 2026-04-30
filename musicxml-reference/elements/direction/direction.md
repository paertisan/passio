[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> direction

# The \<direction\> element

Parent elements: [\<measure\> (partwise)](../measure-partwise/),
[\<part\> (timewise)](../part-timewise/)

A direction is a musical indication that is not necessarily attached to
a specific note. Two or more may be combined to indicate words followed
by the start of a dashed line, the end of a wedge followed by dynamics,
etc. For applications where a specific direction is indeed attached to a
specific note, the \<direction\> element can be associated with the
first \<note\> element that follows it in score order that is not in a
different voice.

By default, a series of \<direction-type\> elements and a series of
child elements of a \<direction-type\> within a single \<direction\>
element follow one another in sequence visually. For a series of
\<direction-type\> children, non-positional formatting attributes are
carried over from the previous element by default.

## Content

In this order

- [\<direction-type\>](../direction-type/) (One or more times)
- [\<offset\>](../offset/) (Optional)
- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)
  - [\<voice\>](../voice/) (Optional)
- [\<staff\>](../staff/) (Optional)
- [\<sound\>](../sound/) (Optional)
- [\<listening\>](../listening/) (Optional)

## Attributes

  Name        Type                                                   Required?   Description
  ----------- ------------------------------------------------------ ----------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  directive   [yes-no](../../data-types/yes-no/)                     No          Changes the default-x position of a direction. It indicates that the left-hand side of the direction is aligned with the left-hand side of the time signature. If no time signature is present, the direction is aligned with the left-hand side of the first music notational element in the measure. If a default-x, justify, or halign attribute is present, it overrides this attribute.
  id          [ID](../../data-types/xsd-ID/)                         No          Specifies an ID that is unique to the entire document.
  placement   [above-below](../../data-types/above-below/)           No          Indicates whether something is above or below another element, such as a note or a notation.
  system      [system-relation](../../data-types/system-relation/)   No          Distinguishes elements that are associated with a system rather than the particular part where the element appears.

## Examples

This element is used in the following examples:

[\<accordion-registration\>](../../examples/accordion-registration-element/),
[\<attributes\>](../../examples/attributes-element/),
[\<bookmark\>](../../examples/bookmark-element/),
[\<bracket\>](../../examples/bracket-element/),
[\<coda\>](../../examples/coda-element/),
[\<damp-all\>](../../examples/damp-all-element/),
[\<damp\>](../../examples/damp-element/),
[\<dashes\>](../../examples/dashes-element/),
[\<double\>](../../examples/double-element/),
[\<effect\>](../../examples/effect-element/),
[\<f\>](../../examples/f-element/),
[\<ff\>](../../examples/ff-element/),
[\<fff\>](../../examples/fff-element/),
[\<ffff\>](../../examples/ffff-element/),
[\<fffff\>](../../examples/fffff-element/),
[\<ffffff\>](../../examples/ffffff-element/),
[\<footnote\>](../../examples/footnote-element/),
[\<forward\>](../../examples/forward-element/),
[\<glass\>](../../examples/glass-element/),
[\<grouping\>](../../examples/grouping-element/),
[\<humming\>](../../examples/humming-element/),
[\<image\>](../../examples/image-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<link\>](../../examples/link-element/),
[\<measure-distance\>](../../examples/measure-distance-element/),
[\<membrane\>](../../examples/membrane-element/),
[\<metal\>](../../examples/metal-element/),
[\<metronome-note\>](../../examples/metronome-note-element/),
[\<metronome\>](../../examples/metronome-element/),
[\<mf\>](../../examples/mf-element/),
[\<mp\>](../../examples/mp-element/),
[\<n\>](../../examples/n-element/),
[\<octave-shift\>](../../examples/octave-shift-element/),
[\<p\>](../../examples/p-element/), [\<pan\> and
\<elevation\>](../../examples/pan-and-elevation-elements/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/), [\<pedal\>
(Symbols)](../../examples/pedal-element-symbols/),
[\<per-minute\>](../../examples/per-minute-element/),
[\<pf\>](../../examples/pf-element/),
[\<pitched\>](../../examples/pitched-element/),
[\<pp\>](../../examples/pp-element/),
[\<ppp\>](../../examples/ppp-element/),
[\<pppp\>](../../examples/pppp-element/),
[\<ppppp\>](../../examples/ppppp-element/),
[\<pppppp\>](../../examples/pppppp-element/),
[\<principal-voice\>](../../examples/principal-voice-element/),
[\<rehearsal\>](../../examples/rehearsal-element/),
[\<segno\>](../../examples/segno-element/),
[\<sfzp\>](../../examples/sfzp-element/),
[\<staff-divide\>](../../examples/staff-divide-element/),
[\<stick-location\>](../../examples/stick-location-element/),
[\<straight\>](../../examples/straight-element/), [\<string-mute\>
(Off)](../../examples/string-mute-element-off/), [\<string-mute\>
(On)](../../examples/string-mute-element-on/),
[\<swing\>](../../examples/swing-element/),
[\<sync\>](../../examples/sync-element/),
[\<timpani\>](../../examples/timpani-element/),
[\<wait\>](../../examples/wait-element/),
[\<wedge\>](../../examples/wedge-element/),
[\<with-bar\>](../../examples/with-bar-element/),
[\<wood\>](../../examples/wood-element/), [system attribute
(also-top)](../../examples/system-attribute-also-top/), [system
attribute (only-top)](../../examples/system-attribute-only-top/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/)
