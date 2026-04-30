[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> stem

# The \<stem\> element

Parent element: [\<note\>](../note/)

Values for the \<stem\> element can be down, up, none, or double. A
\<stem\> element associated with a \<rest\> refers to a stemlet.

## Content

[stem-value](../../data-types/stem-value/)

## Attributes

  Name         Type                                 Required?   Description
  ------------ ------------------------------------ ----------- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  color        [color](../../data-types/color/)     No          Indicates the color of an element.
  default-x    [tenths](../../data-types/tenths/)   No          For down and up stems, changes the computation of the default horizontal position of the end of the stem. The origin is changed relative to the left-hand side of the note. Positive x is right and negative x is left.
  default-y    [tenths](../../data-types/tenths/)   No          For down and up stems, changes the computation of the default vertical position of the end of the stem. The origin is changed relative to the top line of the staff. Positive y is up and negative y is down.
  relative-x   [tenths](../../data-types/tenths/)   No          For down and up stems, changes the horizontal position of the end of the stem relative to the default position, either as computed by the individual program, or as overridden by the default-x attribute. Positive x is right and negative x is left.
  relative-y   [tenths](../../data-types/tenths/)   No          For down and up stems, changes the vertical position of the end of the stem relative to the default position, either as computed by the individual program, or as overridden by the default-y attribute. Positive y lengthens a stem while negative y shortens it. Negative values of relative-y that would flip a stem instead of shortening it are ignored.

## Examples

This element is used in the following examples:

[\<accent\>](../../examples/accent-element/), [\<accidental-mark\>
(Notation)](../../examples/accidental-mark-element-notation/),
[\<accidental-mark\>
(Ornament)](../../examples/accidental-mark-element-ornament/),
[\<accidental\>](../../examples/accidental-element/), [\<alter\>
(Semitones)](../../examples/alter-element-semitones/),
[\<artificial\>](../../examples/artificial-element/),
[\<backup\>](../../examples/backup-element/),
[\<barline\>](../../examples/barline-element/),
[\<beam\>](../../examples/beam-element/),
[\<beat-repeat\>](../../examples/beat-repeat-element/),
[\<bracket\>](../../examples/bracket-element/), [\<chord\> (Multiple
Stop)](../../examples/chord-element-multiple-stop/),
[\<cue\>](../../examples/cue-element/),
[\<damp-all\>](../../examples/damp-all-element/),
[\<damp\>](../../examples/damp-element/),
[\<dot\>](../../examples/dot-element/),
[\<double\>](../../examples/double-element/),
[\<end-line\>](../../examples/end-line-element/),
[\<end-paragraph\>](../../examples/end-paragraph-element/),
[\<ending\>](../../examples/ending-element/),
[\<except-voice\>](../../examples/except-voice-element/), [\<extend\>
(Figured Bass)](../../examples/extend-element-figure/), [\<extend\>
(Lyric)](../../examples/extend-element-lyric/),
[\<forward\>](../../examples/forward-element/), [\<glissando\>
(Multiple)](../../examples/glissando-element-multiple/), [\<glissando\>
(Single)](../../examples/glissando-element-single/),
[\<grace\>](../../examples/grace-element/), [\<grace\>
(Appoggiatura)](../../examples/grace-element-appoggiatura/),
[\<grouping\>](../../examples/grouping-element/),
[\<ipa\>](../../examples/ipa-element/),
[\<level\>](../../examples/level-element/),
[\<lyric\>](../../examples/lyric-element/),
[\<measure-distance\>](../../examples/measure-distance-element/),
[\<normal-dot\>](../../examples/normal-dot-element/),
[\<octave\>](../../examples/octave-element/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/), [\<pedal\>
(Symbols)](../../examples/pedal-element-symbols/),
[\<pitch\>](../../examples/pitch-element/),
[\<plop\>](../../examples/plop-element/),
[\<pluck\>](../../examples/pluck-element/),
[\<pre-bend\>](../../examples/pre-bend-element/),
[\<principal-voice\>](../../examples/principal-voice-element/),
[\<release\>](../../examples/release-element/),
[\<schleifer\>](../../examples/schleifer-element/),
[\<slide\>](../../examples/slide-element/),
[\<slur\>](../../examples/slur-element/),
[\<staff\>](../../examples/staff-element/),
[\<step\>](../../examples/step-element/),
[\<stopped\>](../../examples/stopped-element/),
[\<strong-accent\>](../../examples/strong-accent-element/),
[\<syllabic\>](../../examples/syllabic-element/),
[\<sync\>](../../examples/sync-element/),
[\<tap\>](../../examples/tap-element/), [\<technical\>
(Tablature)](../../examples/technical-element-tablature/),
[\<tied\>](../../examples/tied-element/),
[\<time-modification\>](../../examples/time-modification-element/),
[\<tremolo\> (Double)](../../examples/tremolo-element-double/),
[\<tremolo\> (Single)](../../examples/tremolo-element-single/),
[\<tuplet-dot\>](../../examples/tuplet-dot-element/), [\<tuplet\>
(Nested)](../../examples/tuplet-element-nested/), [\<tuplet\>
(Regular)](../../examples/tuplet-element-regular/),
[\<turn\>](../../examples/turn-element/),
[\<unpitched\>](../../examples/unpitched-element/),
[\<voice\>](../../examples/voice-element/),
[\<wavy-line\>](../../examples/wavy-line-element/),
[\<wedge\>](../../examples/wedge-element/),
[\<with-bar\>](../../examples/with-bar-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial: Chord
Symbols](../../examples/tutorial-chord-symbols/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
