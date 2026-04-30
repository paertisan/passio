[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> beam

# The \<beam\> element

Parent element: [\<note\>](../note/)

![](../../../static/elements/beam.png)\
Beam values include begin, continue, end, forward hook, and backward
hook. Each beam in a note is represented with a separate \<beam\>
element with a different number attribute, starting with the eighth note
beam using a value of 1.

## Content

[beam-value](../../data-types/beam-value/)

## Attributes

  --------------------------------------------------------------------------------------------------
  Name              Type                                         Required?         Description
  ----------------- -------------------------------------------- ----------------- -----------------
  color             [color](../../data-types/color/)             No                Indicates the
                                                                                   color of an
                                                                                   element.

  fan               [fan](../../data-types/fan/)                 No                Beams that have a
                                                                                   begin value may
                                                                                   also have a fan
                                                                                   attribute to
                                                                                   indicate
                                                                                   accelerandos and
                                                                                   ritardandos using
                                                                                   fanned beams. The
                                                                                   fan attribute may
                                                                                   also be used with
                                                                                   a continue value
                                                                                   if the fanning
                                                                                   direction changes
                                                                                   on that note. The
                                                                                   value is none if
                                                                                   not specified.

  id                [ID](../../data-types/xsd-ID/)               No                Specifies an ID
                                                                                   that is unique to
                                                                                   the entire
                                                                                   document.

  number            [beam-level](../../data-types/beam-level/)   No                Indicates eighth
                                                                                   note through
                                                                                   1024th note beams
                                                                                   using number
                                                                                   values 1 thru 8
                                                                                   respectively. The
                                                                                   default value is
                                                                                   1.\
                                                                                   \
                                                                                   Note that this
                                                                                   attribute does
                                                                                   not distinguish
                                                                                   sets of beams
                                                                                   that overlap, as
                                                                                   it does for
                                                                                   \<slur\> and
                                                                                   other elements.
                                                                                   Beaming groups
                                                                                   are distinguished
                                                                                   by being in
                                                                                   different voices,
                                                                                   and/or the
                                                                                   presence or
                                                                                   absence of
                                                                                   \<grace\> and
                                                                                   \<cue\> elements.

  repeater          [yes-no](../../data-types/yes-no/)           No                Deprecated as of
                                                                                   Version 3.0.
                                                                                   Formerly used for
                                                                                   tremolos, it
                                                                                   needs to be
                                                                                   specified with a
                                                                                   \"yes\" value for
                                                                                   each \<beam\>
                                                                                   using it.
  --------------------------------------------------------------------------------------------------

## Examples

This element is used in the following examples:

[\<alter\> (Semitones)](../../examples/alter-element-semitones/),
[\<barline\>](../../examples/barline-element/),
[\<beam\>](../../examples/beam-element/),
[\<bracket\>](../../examples/bracket-element/), [\<chord\> (Multiple
Stop)](../../examples/chord-element-multiple-stop/),
[\<cue\>](../../examples/cue-element/), [\<extend\>
(Lyric)](../../examples/extend-element-lyric/),
[\<forward\>](../../examples/forward-element/),
[\<grouping\>](../../examples/grouping-element/),
[\<ipa\>](../../examples/ipa-element/),
[\<lyric\>](../../examples/lyric-element/),
[\<measure-distance\>](../../examples/measure-distance-element/),
[\<normal-dot\>](../../examples/normal-dot-element/), [\<pedal\>
(Lines)](../../examples/pedal-element-lines/),
[\<slur\>](../../examples/slur-element/),
[\<staff\>](../../examples/staff-element/),
[\<syllabic\>](../../examples/syllabic-element/), [\<tremolo\>
(Double)](../../examples/tremolo-element-double/),
[\<tuplet-dot\>](../../examples/tuplet-dot-element/), [\<tuplet\>
(Nested)](../../examples/tuplet-element-nested/), [\<tuplet\>
(Regular)](../../examples/tuplet-element-regular/),
[\<unpitched\>](../../examples/unpitched-element/),
[\<voice\>](../../examples/voice-element/),
[\<wedge\>](../../examples/wedge-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
