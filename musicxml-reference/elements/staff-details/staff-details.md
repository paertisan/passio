[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> staff-details

# The \<staff-details\> element

Parent element: [\<attributes\>](../attributes/)

The \<staff-details\> element is used to indicate different types of
staves.

## Content

In this order

- [\<staff-type\>](../staff-type/) (Optional)
- In this order (Optional)
  - [\<staff-lines\>](../staff-lines/) (Required)
  - [\<line-detail\>](../line-detail/) (Zero or more times)
- [\<staff-tuning\>](../staff-tuning/) (Zero or more times)
- [\<capo\>](../capo/) (Optional)
- [\<staff-size\>](../staff-size/) (Optional)

## Attributes

  Name            Type                                             Required?   Description
  --------------- ------------------------------------------------ ----------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  number          [staff-number](../../data-types/staff-number/)   No          Specifies the staff number from top to bottom within the part. The value is 1 if not present.
  print-object    [yes-no](../../data-types/yes-no/)               No          Specifies whether or not to print an object. It is yes if not specified.
  print-spacing   [yes-no](../../data-types/yes-no/)               No          Controls whether or not spacing is left for an invisible note or object. It is used only if no note, dot, or lyric is being printed. The value is yes (leave spacing) if not specified.
  show-frets      [show-frets](../../data-types/show-frets/)       No          Indicates whether to show tablature frets as numbers (0, 1, 2) or letters (a, b, c). It is numbers if not specified.

## Examples

This element is used in the following examples:

[\<capo\>](../../examples/capo-element/),
[\<line-detail\>](../../examples/line-detail-element/),
[\<staff-lines\>](../../examples/staff-lines-element/),
[\<staff-size\>](../../examples/staff-size-element/),
[\<staff-tuning\>](../../examples/staff-tuning-element/),
[\<staff-type\>](../../examples/staff-type-element/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
