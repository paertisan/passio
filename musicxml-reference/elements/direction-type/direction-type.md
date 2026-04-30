[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> direction-type

# The \<direction-type\> element

Parent element: [\<direction\>](../direction/)

Textual direction types may have more than 1 component due to multiple
fonts. The \<dynamics\> element may also be used in the \<notations\>
element. Child element attributes related to print suggestions apply to
the individual \<direction-type\>, not to the overall \<direction\>.

## Content

Exactly one of the following

- [\<rehearsal\>](../rehearsal/) (One or more times)
- [\<segno\>](../segno/) (One or more times)
- [\<coda\>](../coda/) (One or more times)
- One or more of the following
  - [\<words\>](../words/)
  - [\<symbol\>](../symbol/)
- [\<wedge\>](../wedge/)
- [\<dynamics\>](../dynamics/) (One or more times)
- [\<dashes\>](../dashes/)
- [\<bracket\>](../bracket/)
- [\<pedal\>](../pedal/)
- [\<metronome\>](../metronome/)
- [\<octave-shift\>](../octave-shift/)
- [\<harp-pedals\>](../harp-pedals/)
- [\<damp\>](../damp/)
- [\<damp-all\>](../damp-all/)
- [\<eyeglasses\>](../eyeglasses/)
- [\<string-mute\>](../string-mute/)
- [\<scordatura\>](../scordatura/)
- [\<image\>](../image/)
- [\<principal-voice\>](../principal-voice/)
- [\<percussion\>](../percussion/) (One or more times)
- [\<accordion-registration\>](../accordion-registration/)
- [\<staff-divide\>](../staff-divide/)
- [\<other-direction\>](../other-direction/)

## Attributes

  Name   Type                             Required?   Description
  ------ -------------------------------- ----------- --------------------------------------------------------
  id     [ID](../../data-types/xsd-ID/)   No          Specifies an ID that is unique to the entire document.

## Examples

This element is used in the following examples:

[\<accordion-registration\>](../../examples/accordion-registration-element/),
[\<attributes\>](../../examples/attributes-element/),
[\<beat-unit-dot\>](../../examples/beat-unit-dot-element/),
[\<beat-unit\>](../../examples/beat-unit-element/),
[\<beater\>](../../examples/beater-element/),
[\<bookmark\>](../../examples/bookmark-element/),
[\<bracket\>](../../examples/bracket-element/),
[\<coda\>](../../examples/coda-element/),
[\<damp-all\>](../../examples/damp-all-element/),
[\<damp\>](../../examples/damp-element/),
[\<dashes\>](../../examples/dashes-element/),
[\<double\>](../../examples/double-element/),
[\<effect\>](../../examples/effect-element/),
[\<eyeglasses\>](../../examples/eyeglasses-element/),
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
[\<harp-pedals\>](../../examples/harp-pedals-element/),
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
[\<stick\>](../../examples/stick-element/),
[\<straight\>](../../examples/straight-element/), [\<string-mute\>
(Off)](../../examples/string-mute-element-off/), [\<string-mute\>
(On)](../../examples/string-mute-element-on/),
[\<swing\>](../../examples/swing-element/),
[\<symbol\>](../../examples/symbol-element/),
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
