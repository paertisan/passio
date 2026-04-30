[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> defaults

# The \<defaults\> element

Parent elements: [\<score-partwise\>](../score-partwise/),
[\<score-timewise\>](../score-timewise/)

The \<defaults\> element specifies score-wide defaults for scaling;
whether or not the file is a concert score; layout; and default values
for the music font, word font, lyric font, and lyric language. Except
for the \<concert-score\> element, if any defaults are missing, the
choice of what to use is determined by the application.

## Content

In this order

- [\<scaling\>](../scaling/) (Optional)
- [\<concert-score\>](../concert-score/) (Optional)
- In this order
  - [\<page-layout\>](../page-layout/) (Optional)
  - [\<system-layout\>](../system-layout/) (Optional)
  - [\<staff-layout\>](../staff-layout/) (Zero or more times)
- [\<appearance\>](../appearance/) (Optional)
- [\<music-font\>](../music-font/) (Optional)
- [\<word-font\>](../word-font/) (Optional)
- [\<lyric-font\>](../lyric-font/) (Zero or more times)
- [\<lyric-language\>](../lyric-language/) (Zero or more times)

## Attributes

None.

## Examples

This element is used in the following examples:

[\<concert-score\> and
\<for-part\>](../../examples/concert-score-and-for-part-elements/),
[\<defaults\>](../../examples/defaults-element/),
[\<instrument-change\>](../../examples/instrument-change-element/),
[Tutorial: Après un rêve](../../examples/tutorial-apres-un-reve/),
[Tutorial: Chopin Prelude](../../examples/tutorial-chopin-prelude/),
[Tutorial: Chord Symbols](../../examples/tutorial-chord-symbols/),
[Tutorial: Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
