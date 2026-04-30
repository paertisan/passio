[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> measure (partwise)

# The \<measure\> element (partwise)

Parent element: [\<part\> (partwise)](../part-partwise/)

The \<measure\> element includes the basic musical data such as
\<note\>s within a \<score-partwise\> document.

## Content

Zero or more of the following

- [\<note\>](../note/)
- [\<backup\>](../backup/)
- [\<forward\>](../forward/)
- [\<direction\>](../direction/)
- [\<attributes\>](../attributes/)
- [\<harmony\>](../harmony/)
- [\<figured-bass\>](../figured-bass/)
- [\<print\>](../print/)
- [\<sound\>](../sound/)
- [\<listening\>](../listening/)
- [\<barline\>](../barline/)
- [\<grouping\>](../grouping/)
- [\<link\>](../link/)
- [\<bookmark\>](../bookmark/)

## Attributes

  ------------------------------------------------------------------------------------------------------------
  Name              Type                                             Required?         Description
  ----------------- ------------------------------------------------ ----------------- -----------------------
  number            [token](../../data-types/xsd-token/)             Yes               The attribute that
                                                                                       identifies the measure.
                                                                                       Going from partwise to
                                                                                       timewise, measures are
                                                                                       grouped via this
                                                                                       attribute. In partwise
                                                                                       files, it should be the
                                                                                       same for measures in
                                                                                       different parts that
                                                                                       share the same left
                                                                                       barline.\
                                                                                       \
                                                                                       While often numeric, it
                                                                                       does not have to be.
                                                                                       Non-numeric values are
                                                                                       typically used together
                                                                                       with the implicit or
                                                                                       non-controlling
                                                                                       attributes being set to
                                                                                       \"yes\". For a pickup
                                                                                       measure, the number
                                                                                       attribute is typically
                                                                                       set to \"0\" and the
                                                                                       implicit attribute is
                                                                                       typically set to
                                                                                       \"yes\".

  id                [ID](../../data-types/xsd-ID/)                   No                Specifies an ID that is
                                                                                       unique to the entire
                                                                                       document.

  implicit          [yes-no](../../data-types/yes-no/)               No                Set to \"yes\" for
                                                                                       measures where the
                                                                                       measure number should
                                                                                       never appear, such as
                                                                                       pickup measures and the
                                                                                       last half of
                                                                                       mid-measure repeats.
                                                                                       The value is \"no\" if
                                                                                       not specified.

  non-controlling   [yes-no](../../data-types/yes-no/)               No                Intended for use in
                                                                                       multimetric music like
                                                                                       the Don Giovanni
                                                                                       minuet. If set to
                                                                                       \"yes\", the left
                                                                                       barline in this measure
                                                                                       does not coincide with
                                                                                       the left barline of
                                                                                       measures in other
                                                                                       parts. The value is
                                                                                       \"no\" if not
                                                                                       specified.

  text              [measure-text](../../data-types/measure-text/)   No                If measure numbers are
                                                                                       not unique within a
                                                                                       part, this can cause
                                                                                       problems for
                                                                                       conversions between
                                                                                       partwise and timewise
                                                                                       formats. The text
                                                                                       attribute allows
                                                                                       specification of
                                                                                       displayed measure
                                                                                       numbers that are
                                                                                       different than what is
                                                                                       used in the number
                                                                                       attribute. This
                                                                                       attribute is ignored
                                                                                       for measures where the
                                                                                       implicit attribute is
                                                                                       set to \"yes\". Further
                                                                                       details about measure
                                                                                       numbering can be
                                                                                       specified using the
                                                                                       \<measure-numbering\>
                                                                                       element.

  width             [tenths](../../data-types/tenths/)               No                Measure width specified
                                                                                       in tenths. These are
                                                                                       the global tenths
                                                                                       specified in the
                                                                                       \<scaling\> element,
                                                                                       not local tenths as
                                                                                       modified by the
                                                                                       \<staff-size\> element.
                                                                                       The width covers the
                                                                                       entire measure from
                                                                                       barline or system start
                                                                                       to barline or system
                                                                                       end.
  ------------------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<alter\> (Semitones)](../../examples/alter-element-semitones/),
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
[\<double\>](../../examples/double-element/),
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
[\<line-detail\>](../../examples/line-detail-element/),
[\<link\>](../../examples/link-element/),
[\<lyric\>](../../examples/lyric-element/),
[\<measure-distance\>](../../examples/measure-distance-element/),
[\<measure-repeat\>](../../examples/measure-repeat-element/),
[\<n\>](../../examples/n-element/),
[\<non-arpeggiate\>](../../examples/non-arpeggiate-element/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/), [\<pedal\>
(Symbols)](../../examples/pedal-element-symbols/),
[\<pluck\>](../../examples/pluck-element/),
[\<principal-voice\>](../../examples/principal-voice-element/),
[\<schleifer\>](../../examples/schleifer-element/),
[\<slash\>](../../examples/slash-element/),
[\<slide\>](../../examples/slide-element/),
[\<slur\>](../../examples/slur-element/),
[\<staff\>](../../examples/staff-element/),
[\<strong-accent\>](../../examples/strong-accent-element/),
[\<syllabic\>](../../examples/syllabic-element/),
[\<sync\>](../../examples/sync-element/),
[\<tap\>](../../examples/tap-element/),
[\<tied\>](../../examples/tied-element/),
[\<time-modification\>](../../examples/time-modification-element/),
[\<tremolo\> (Double)](../../examples/tremolo-element-double/),
[\<tuplet\> (Nested)](../../examples/tuplet-element-nested/),
[\<tuplet\> (Regular)](../../examples/tuplet-element-regular/),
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
