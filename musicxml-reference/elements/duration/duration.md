[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> duration

# The \<duration\> element

Parent elements: [\<backup\>](../backup/),
[\<figured-bass\>](../figured-bass/), [\<forward\>](../forward/),
[\<note\>](../note/)

Duration is a positive number specified in division units. The
\<duration\> element represents the intended duration vs. the notated
duration (for instance, differences in dotted notes in Baroque-era
music). Differences in duration specific to an interpretation or
performance should be represented using the \<note\> element\'s attack
and release attributes.

The \<duration\> element moves the musical position when used in
\<backup\> elements, \<forward\> elements, and \<note\> elements that do
not contain a \<chord\> child element.

## Content

[positive-divisions](../../data-types/positive-divisions/)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<accent\>](../../examples/accent-element/), [\<accidental-mark\>
(Notation)](../../examples/accidental-mark-element-notation/),
[\<accidental-mark\>
(Ornament)](../../examples/accidental-mark-element-ornament/),
[\<accidental\>](../../examples/accidental-element/), [\<alter\>
(Semitones)](../../examples/alter-element-semitones/),
[\<arpeggiate\>](../../examples/arpeggiate-element/),
[\<artificial\>](../../examples/artificial-element/), [\<assess\> and
\<player\>](../../examples/assess-and-player-elements/),
[\<attributes\>](../../examples/attributes-element/),
[\<backup\>](../../examples/backup-element/),
[\<barline\>](../../examples/barline-element/),
[\<beam\>](../../examples/beam-element/),
[\<beat-repeat\>](../../examples/beat-repeat-element/),
[\<bookmark\>](../../examples/bookmark-element/),
[\<bracket\>](../../examples/bracket-element/),
[\<chord\>](../../examples/chord-element/), [\<chord\> (Multiple
Stop)](../../examples/chord-element-multiple-stop/), [\<concert-score\>
and \<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<cue\>](../../examples/cue-element/),
[\<damp-all\>](../../examples/damp-all-element/),
[\<damp\>](../../examples/damp-element/), [\<divisions\> and
\<duration\>](../../examples/divisions-and-duration-elements/),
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
[\<grace\>](../../examples/grace-element/),
[\<grouping\>](../../examples/grouping-element/),
[\<humming\>](../../examples/humming-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[\<ipa\>](../../examples/ipa-element/),
[\<laughing\>](../../examples/laughing-element/),
[\<level\>](../../examples/level-element/),
[\<line-detail\>](../../examples/line-detail-element/),
[\<link\>](../../examples/link-element/),
[\<lyric\>](../../examples/lyric-element/),
[\<measure-distance\>](../../examples/measure-distance-element/),
[\<measure-repeat\>](../../examples/measure-repeat-element/),
[\<n\>](../../examples/n-element/),
[\<non-arpeggiate\>](../../examples/non-arpeggiate-element/),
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
[\<rest\>](../../examples/rest-element/),
[\<schleifer\>](../../examples/schleifer-element/),
[\<score-timewise\>](../../examples/score-timewise-element/),
[\<slash\>](../../examples/slash-element/),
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
[\<trill-mark\>](../../examples/trill-mark-element/),
[\<tuplet-dot\>](../../examples/tuplet-dot-element/), [\<tuplet\>
(Nested)](../../examples/tuplet-element-nested/), [\<tuplet\>
(Regular)](../../examples/tuplet-element-regular/),
[\<turn\>](../../examples/turn-element/),
[\<unpitched\>](../../examples/unpitched-element/),
[\<voice\>](../../examples/voice-element/),
[\<wait\>](../../examples/wait-element/),
[\<wavy-line\>](../../examples/wavy-line-element/),
[\<wedge\>](../../examples/wedge-element/),
[\<with-bar\>](../../examples/with-bar-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial: Chord
Symbols](../../examples/tutorial-chord-symbols/), [Tutorial: Hello,
World](../../examples/tutorial-hello-world/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
