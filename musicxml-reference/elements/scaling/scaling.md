[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> scaling

# The \<scaling\> element

Parent element: [\<defaults\>](../defaults/)

Margins, page sizes, and distances are all measured in tenths to keep
MusicXML data in a consistent coordinate system as much as possible. The
translation to absolute units is done with the \<scaling\> element,
which specifies how many millimeters are equal to how many tenths. For a
staff height of 7 mm, \<millimeters\> would be set to 7 while \<tenths\>
is set to 40. The ability to set a formula rather than a single scaling
factor helps avoid roundoff errors.

## Content

In this order

- [\<millimeters\>](../millimeters/) (Required)
- [\<tenths\>](../tenths/) (Required)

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
