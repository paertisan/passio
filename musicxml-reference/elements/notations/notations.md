[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> notations

# The \<notations\> element

Parent element: [\<note\>](../note/)

The \<notations\> element collects musical notations that apply to a
specific note or chord.\
Multiple \<notations\> elements are allowed in order to represent
multiple editorial levels. The print-object attribute allows
\<notations\> to represent details of performance technique, such as
fingerings, without having them appear in the score. This element is not
related to the concept of XML notations.

## Content

In this order

- In this order
  - [\<footnote\>](../footnote/) (Optional)
  - [\<level\>](../level/) (Optional)
- Zero or more of the following
  - [\<tied\>](../tied/)
  - [\<slur\>](../slur/)
  - [\<tuplet\>](../tuplet/)
  - [\<glissando\>](../glissando/)
  - [\<slide\>](../slide/)
  - [\<ornaments\>](../ornaments/)
  - [\<technical\>](../technical/)
  - [\<articulations\>](../articulations/)
  - [\<dynamics\>](../dynamics/)
  - [\<fermata\>](../fermata/)
  - [\<arpeggiate\>](../arpeggiate/)
  - [\<non-arpeggiate\>](../non-arpeggiate/)
  - [\<accidental-mark\>](../accidental-mark/)
  - [\<other-notation\>](../other-notation/)

## Attributes

  Name           Type                                 Required?   Description
  -------------- ------------------------------------ ----------- --------------------------------------------------------------------------
  id             [ID](../../data-types/xsd-ID/)       No          Specifies an ID that is unique to the entire document.
  print-object   [yes-no](../../data-types/yes-no/)   No          Specifies whether or not to print an object. It is yes if not specified.

## Examples

This element is used in the following examples:

[\<accent\>](../../examples/accent-element/), [\<accidental-mark\>
(Notation)](../../examples/accidental-mark-element-notation/),
[\<accidental-mark\>
(Ornament)](../../examples/accidental-mark-element-ornament/),
[\<arpeggiate\>](../../examples/arpeggiate-element/),
[\<arrow\>](../../examples/arrow-element/),
[\<arrowhead\>](../../examples/arrowhead-element/),
[\<articulations\>](../../examples/articulations-element/),
[\<artificial\>](../../examples/artificial-element/),
[\<beam\>](../../examples/beam-element/),
[\<brass-bend\>](../../examples/brass-bend-element/),
[\<breath-mark\>](../../examples/breath-mark-element/),
[\<caesura\>](../../examples/caesura-element/), [\<chord\> (Multiple
Stop)](../../examples/chord-element-multiple-stop/),
[\<circular-arrow\>](../../examples/circular-arrow-element/),
[\<delayed-inverted-turn\>](../../examples/delayed-inverted-turn-element/),
[\<delayed-turn\>](../../examples/delayed-turn-element/),
[\<detached-legato\>](../../examples/detached-legato-element/),
[\<doit\>](../../examples/doit-element/),
[\<double-tongue\>](../../examples/double-tongue-element/),
[\<down-bow\>](../../examples/down-bow-element/), [\<extend\>
(Lyric)](../../examples/extend-element-lyric/),
[\<falloff\>](../../examples/falloff-element/), [\<fingering\>
(Notation)](../../examples/fingering-element-notation/),
[\<fingernails\>](../../examples/fingernails-element/),
[\<flip\>](../../examples/flip-element/),
[\<forward\>](../../examples/forward-element/), [\<glissando\>
(Multiple)](../../examples/glissando-element-multiple/), [\<glissando\>
(Single)](../../examples/glissando-element-single/),
[\<golpe\>](../../examples/golpe-element/),
[\<grace\>](../../examples/grace-element/), [\<grace\>
(Appoggiatura)](../../examples/grace-element-appoggiatura/),
[\<grouping\>](../../examples/grouping-element/),
[\<half-muted\>](../../examples/half-muted-element/),
[\<handbell\>](../../examples/handbell-element/),
[\<harmon-mute\>](../../examples/harmon-mute-element/),
[\<haydn\>](../../examples/haydn-element/),
[\<heel\>](../../examples/heel-element/), [\<heel\> and \<toe\>
substitution](../../examples/heel-toe-substitution/),
[\<humming\>](../../examples/humming-element/),
[\<inverted-mordent\>](../../examples/inverted-mordent-element/),
[\<inverted-turn\>](../../examples/inverted-turn-element/),
[\<inverted-vertical-turn\>](../../examples/inverted-vertical-turn-element/),
[\<level\>](../../examples/level-element/),
[\<mordent\>](../../examples/mordent-element/),
[\<natural\>](../../examples/natural-element/),
[\<non-arpeggiate\>](../../examples/non-arpeggiate-element/),
[\<normal-dot\>](../../examples/normal-dot-element/),
[\<open-string\>](../../examples/open-string-element/),
[\<open\>](../../examples/open-element/),
[\<plop\>](../../examples/plop-element/),
[\<pluck\>](../../examples/pluck-element/),
[\<pre-bend\>](../../examples/pre-bend-element/),
[\<release\>](../../examples/release-element/),
[\<schleifer\>](../../examples/schleifer-element/),
[\<scoop\>](../../examples/scoop-element/),
[\<shake\>](../../examples/shake-element/),
[\<slide\>](../../examples/slide-element/),
[\<slur\>](../../examples/slur-element/),
[\<smear\>](../../examples/smear-element/),
[\<snap-pizzicato\>](../../examples/snap-pizzicato-element/),
[\<soft-accent\>](../../examples/soft-accent-element/),
[\<spiccato\>](../../examples/spiccato-element/),
[\<staccatissimo\>](../../examples/staccatissimo-element/),
[\<staccato\>](../../examples/staccato-element/),
[\<stopped\>](../../examples/stopped-element/),
[\<stress\>](../../examples/stress-element/),
[\<strong-accent\>](../../examples/strong-accent-element/),
[\<tap\>](../../examples/tap-element/), [\<technical\>
(Tablature)](../../examples/technical-element-tablature/),
[\<tenuto\>](../../examples/tenuto-element/),
[\<thumb-position\>](../../examples/thumb-position-element/),
[\<tied\>](../../examples/tied-element/),
[\<time-modification\>](../../examples/time-modification-element/),
[\<toe\>](../../examples/toe-element/), [\<tremolo\>
(Double)](../../examples/tremolo-element-double/), [\<tremolo\>
(Single)](../../examples/tremolo-element-single/),
[\<trill-mark\>](../../examples/trill-mark-element/),
[\<triple-tongue\>](../../examples/triple-tongue-element/),
[\<tuplet-dot\>](../../examples/tuplet-dot-element/), [\<tuplet\>
(Nested)](../../examples/tuplet-element-nested/), [\<tuplet\>
(Regular)](../../examples/tuplet-element-regular/),
[\<turn\>](../../examples/turn-element/),
[\<unstress\>](../../examples/unstress-element/),
[\<up-bow\>](../../examples/up-bow-element/),
[\<vertical-turn\>](../../examples/vertical-turn-element/),
[\<voice\>](../../examples/voice-element/),
[\<wavy-line\>](../../examples/wavy-line-element/),
[\<with-bar\>](../../examples/with-bar-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/), [Tutorial: Chopin
Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
