[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> note

# The \<note\> element

Parent elements: [\<measure\> (partwise)](../measure-partwise/),
[\<part\> (timewise)](../part-timewise/)

Notes are the most common type of MusicXML data. The MusicXML format
distinguishes between elements used for sound information and elements
used for notation information (e.g., \<tie\> is used for sound, \<tied\>
for notation). Thus grace notes do not have a \<duration\> element. Cue
notes have a \<duration\> element, as do \<forward\> elements, but no
\<tie\> elements. Having these two types of information available can
make interchange easier, as some programs handle one type of information
more readily than the other.

## Content

In this order

- Exactly one of the following
  - In this order
    - [\<grace\>](../grace/) (Required)
    - Exactly one of the following
      - In this order
        - In this order
          - [\<chord\>](../chord/) (Optional)
          - Exactly one of the following
            - [\<pitch\>](../pitch/)
            - [\<unpitched\>](../unpitched/)
            - [\<rest\>](../rest/)
        - [\<tie\>](../tie/) (0 to 2 times)
      - In this order
        - [\<cue\>](../cue/) (Required)
        - In this order
          - [\<chord\>](../chord/) (Optional)
          - Exactly one of the following
            - [\<pitch\>](../pitch/)
            - [\<unpitched\>](../unpitched/)
            - [\<rest\>](../rest/)
  - In this order
    - [\<cue\>](../cue/) (Required)
    - In this order
      - [\<chord\>](../chord/) (Optional)
      - Exactly one of the following
        - [\<pitch\>](../pitch/)
        - [\<unpitched\>](../unpitched/)
        - [\<rest\>](../rest/)
    - [\<duration\>](../duration/) (Required)
  - In this order
    - In this order
      - [\<chord\>](../chord/) (Optional)
      - Exactly one of the following
        - [\<pitch\>](../pitch/)
        - [\<unpitched\>](../unpitched/)
        - [\<rest\>](../rest/)
    - [\<duration\>](../duration/) (Required)
    - [\<tie\>](../tie/) (0 to 2 times)
- [\<instrument\>](../instrument/) (Zero or more times)
- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)
  - [\<voice\>](../voice/) (Optional)
- [\<type\>](../type/) (Optional)
- [\<dot\>](../dot/) (Zero or more times)
- [\<accidental\>](../accidental/) (Optional)
- [\<time-modification\>](../time-modification/) (Optional)
- [\<stem\>](../stem/) (Optional)
- [\<notehead\>](../notehead/) (Optional)
- [\<notehead-text\>](../notehead-text/) (Optional)
- [\<staff\>](../staff/) (Optional)
- [\<beam\>](../beam/) (0 to 8 times)
- [\<notations\>](../notations/) (Zero or more times)
- [\<lyric\>](../lyric/) (Zero or more times)
- [\<play\>](../play/) (Optional)
- [\<listen\>](../listen/) (Optional)

## Attributes

  ------------------------------------------------------------------------------------------------------------------------
  Name              Type                                                             Required?         Description
  ----------------- ---------------------------------------------------------------- ----------------- -------------------
  attack            [divisions](../../data-types/divisions/)                         No                Alters the starting
                                                                                                       time of the note
                                                                                                       from when it would
                                                                                                       otherwise occur
                                                                                                       based on the flow
                                                                                                       of durations -
                                                                                                       information that is
                                                                                                       specific to a
                                                                                                       performance. It is
                                                                                                       expressed in terms
                                                                                                       of divisions,
                                                                                                       either positive or
                                                                                                       negative. A
                                                                                                       \<note\> that stops
                                                                                                       a tie should not
                                                                                                       have an attack
                                                                                                       attribute. The
                                                                                                       attack and release
                                                                                                       attributes are
                                                                                                       independent of each
                                                                                                       other. The attack
                                                                                                       attribute only
                                                                                                       changes the
                                                                                                       starting time of a
                                                                                                       note.

  color             [color](../../data-types/color/)                                 No                Indicates the color
                                                                                                       of an element.

  default-x         [tenths](../../data-types/tenths/)                               No                Changes the
                                                                                                       computation of the
                                                                                                       default horizontal
                                                                                                       position. The
                                                                                                       origin is changed
                                                                                                       relative to the
                                                                                                       start of the entire
                                                                                                       current measure, at
                                                                                                       either the left
                                                                                                       barline or the
                                                                                                       start of the
                                                                                                       system. Positive x
                                                                                                       is right and
                                                                                                       negative x is
                                                                                                       left.\
                                                                                                       \
                                                                                                       This attribute
                                                                                                       provides
                                                                                                       higher-resolution
                                                                                                       positioning data
                                                                                                       than the \<offset\>
                                                                                                       element.
                                                                                                       Applications
                                                                                                       reading a MusicXML
                                                                                                       file that can
                                                                                                       understand both
                                                                                                       features should
                                                                                                       generally rely on
                                                                                                       this attribute for
                                                                                                       its greater
                                                                                                       accuracy.

  default-y         [tenths](../../data-types/tenths/)                               No                Changes the
                                                                                                       computation of the
                                                                                                       default vertical
                                                                                                       position. The
                                                                                                       origin is changed
                                                                                                       relative to the top
                                                                                                       line of the staff.
                                                                                                       Positive y is up
                                                                                                       and negative y is
                                                                                                       down.\
                                                                                                       \
                                                                                                       This attribute
                                                                                                       provides
                                                                                                       higher-resolution
                                                                                                       positioning data
                                                                                                       than the placement
                                                                                                       attribute.
                                                                                                       Applications
                                                                                                       reading a MusicXML
                                                                                                       file that can
                                                                                                       understand both
                                                                                                       attributes should
                                                                                                       generally rely on
                                                                                                       this attribute for
                                                                                                       its greater
                                                                                                       accuracy.

  dynamics          [non-negative-decimal](../../data-types/non-negative-decimal/)   No                Corresponds to MIDI
                                                                                                       1.0\'s Note On
                                                                                                       velocity, expressed
                                                                                                       in terms of
                                                                                                       percentage of the
                                                                                                       default forte value
                                                                                                       (90 for MIDI 1.0).

  end-dynamics      [non-negative-decimal](../../data-types/non-negative-decimal/)   No                Corresponds to MIDI
                                                                                                       1.0\'s Note Off
                                                                                                       velocity, expressed
                                                                                                       in terms of
                                                                                                       percentage of the
                                                                                                       default forte value
                                                                                                       (90 for MIDI 1.0).

  font-family       [font-family](../../data-types/font-family/)                     No                A comma-separated
                                                                                                       list of font names.

  font-size         [font-size](../../data-types/font-size/)                         No                One of the CSS
                                                                                                       sizes or a numeric
                                                                                                       point size.

  font-style        [font-style](../../data-types/font-style/)                       No                Normal or italic
                                                                                                       style.

  font-weight       [font-weight](../../data-types/font-weight/)                     No                Normal or bold
                                                                                                       weight.

  id                [ID](../../data-types/xsd-ID/)                                   No                Specifies an ID
                                                                                                       that is unique to
                                                                                                       the entire
                                                                                                       document.

  pizzicato         [yes-no](../../data-types/yes-no/)                               No                Used when just this
                                                                                                       note is sounded
                                                                                                       pizzicato, vs. the
                                                                                                       \<pizzicato\>
                                                                                                       element which
                                                                                                       changes overall
                                                                                                       playback between
                                                                                                       pizzicato and arco.

  print-dot         [yes-no](../../data-types/yes-no/)                               No                Controls the
                                                                                                       printing of an
                                                                                                       augmentation dot
                                                                                                       separately from the
                                                                                                       rest of the note or
                                                                                                       rest. This is
                                                                                                       especially useful
                                                                                                       for notes that
                                                                                                       overlap in
                                                                                                       different voices,
                                                                                                       or for chord sheets
                                                                                                       that contain lyrics
                                                                                                       and chords but no
                                                                                                       melody. If
                                                                                                       print-object is set
                                                                                                       to no, this
                                                                                                       attribute is also
                                                                                                       interpreted as
                                                                                                       being set to no if
                                                                                                       not present.

  print-leger       [yes-no](../../data-types/yes-no/)                               No                Indicates whether
                                                                                                       leger lines are
                                                                                                       printed. Notes
                                                                                                       without leger lines
                                                                                                       are used to
                                                                                                       indicate
                                                                                                       indeterminate high
                                                                                                       and low notes. It
                                                                                                       is yes if not
                                                                                                       present unless
                                                                                                       print-object is set
                                                                                                       to no. This
                                                                                                       attribute is
                                                                                                       ignored for rests.

  print-lyric       [yes-no](../../data-types/yes-no/)                               No                Controls the
                                                                                                       printing of a lyric
                                                                                                       separately from the
                                                                                                       rest of the note or
                                                                                                       rest. This is
                                                                                                       especially useful
                                                                                                       for notes that
                                                                                                       overlap in
                                                                                                       different voices,
                                                                                                       or for chord sheets
                                                                                                       that contain lyrics
                                                                                                       and chords but no
                                                                                                       melody. If
                                                                                                       print-object is set
                                                                                                       to no, this
                                                                                                       attribute is also
                                                                                                       interpreted as
                                                                                                       being set to no if
                                                                                                       not present.

  print-object      [yes-no](../../data-types/yes-no/)                               No                Specifies whether
                                                                                                       or not to print an
                                                                                                       object. It is yes
                                                                                                       if not specified.

  print-spacing     [yes-no](../../data-types/yes-no/)                               No                Controls whether or
                                                                                                       not spacing is left
                                                                                                       for an invisible
                                                                                                       note or object. It
                                                                                                       is used only if no
                                                                                                       note, dot, or lyric
                                                                                                       is being printed.
                                                                                                       The value is yes
                                                                                                       (leave spacing) if
                                                                                                       not specified.

  relative-x        [tenths](../../data-types/tenths/)                               No                Changes the
                                                                                                       horizontal position
                                                                                                       relative to the
                                                                                                       default position,
                                                                                                       either as computed
                                                                                                       by the individual
                                                                                                       program, or as
                                                                                                       overridden by the
                                                                                                       default-x
                                                                                                       attribute. Positive
                                                                                                       x is right and
                                                                                                       negative x is left.
                                                                                                       It should be
                                                                                                       interpreted in the
                                                                                                       context of the
                                                                                                       \<offset\> element
                                                                                                       or directive
                                                                                                       attribute if those
                                                                                                       are present.

  relative-y        [tenths](../../data-types/tenths/)                               No                Changes the
                                                                                                       vertical position
                                                                                                       relative to the
                                                                                                       default position,
                                                                                                       either as computed
                                                                                                       by the individual
                                                                                                       program, or as
                                                                                                       overridden by the
                                                                                                       default-y
                                                                                                       attribute. Positive
                                                                                                       y is up and
                                                                                                       negative y is down.
                                                                                                       It should be
                                                                                                       interpreted in the
                                                                                                       context of the
                                                                                                       placement attribute
                                                                                                       if that is present.

  release           [divisions](../../data-types/divisions/)                         No                Alters the stopping
                                                                                                       time of the note
                                                                                                       from when it would
                                                                                                       otherwise occur
                                                                                                       based on the flow
                                                                                                       of durations -
                                                                                                       information that is
                                                                                                       specific to a
                                                                                                       performance. It is
                                                                                                       expressed in terms
                                                                                                       of divisions,
                                                                                                       either positive or
                                                                                                       negative. A
                                                                                                       \<note\> that
                                                                                                       starts a tie should
                                                                                                       not have a release
                                                                                                       attribute. The
                                                                                                       attack and release
                                                                                                       attributes are
                                                                                                       independent of each
                                                                                                       other. The release
                                                                                                       attribute only
                                                                                                       changes the
                                                                                                       stopping time of a
                                                                                                       note.

  time-only         [time-only](../../data-types/time-only/)                         No                Shows which times
                                                                                                       to play the note
                                                                                                       during a repeated
                                                                                                       section.
  ------------------------------------------------------------------------------------------------------------------------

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
[\<grace\>](../../examples/grace-element/), [\<grace\>
(Appoggiatura)](../../examples/grace-element-appoggiatura/),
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
