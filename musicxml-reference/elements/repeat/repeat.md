[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> repeat

# The \<repeat\> element

Parent element: [\<barline\>](../barline/)

![](../../../static/elements/repeat.png)

The \<repeat\> element represents repeat marks.

## Content

Always empty.

## Attributes

  Name         Type                                                             Required?   Description
  ------------ ---------------------------------------------------------------- ----------- -------------------------------------------------------------------------------------------------------------------------------------------------------
  direction    [backward-forward](../../data-types/backward-forward/)           Yes         The start of the repeat has a forward direction while the end of the repeat has a backward direction.
  after-jump   [yes-no](../../data-types/yes-no/)                               No          Indicates if the repeats are played after a jump due to a da capo or dal segno. It is only used with backward repeats that are not part of an ending.
  times        [nonNegativeInteger](../../data-types/xsd-nonNegativeInteger/)   No          Indicates the number of times the repeated section is played. It is only used with backward repeats that are not part of an ending.
  winged       [winged](../../data-types/winged/)                               No          Indicates whether the repeat has winged extensions that appear above and below the barline.

## Examples

This element is used in the following examples:

[\<beat-repeat\>](../../examples/beat-repeat-element/),
[\<ending\>](../../examples/ending-element/),
[\<repeat\>](../../examples/repeat-element/)
