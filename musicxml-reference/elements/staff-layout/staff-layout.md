[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> staff-layout

# The \<staff-layout\> element

Parent elements: [\<defaults\>](../defaults/), [\<print\>](../print/)

The \<staff-layout\> element includes the vertical distance from the
bottom line of the previous staff in this system to the top line of the
staff specified by the number attribute.

When used in the \<defaults\> element, the values apply to all systems
in all parts. When used in the \<print\> element, the values apply to
the current system only. This value is ignored for the first staff in a
system.

## Content

[\<staff-distance\>](../staff-distance/) (Optional)

## Attributes

  Name     Type                                             Required?   Description
  -------- ------------------------------------------------ ----------- -----------------------------------------------------------------------------------------------------------------
  number   [staff-number](../../data-types/staff-number/)   No          Refers to staff numbers within the part, from top to bottom on the system. A value of 1 is used if not present.

## Examples

This element is used in the following examples:

[\<pedal\> (Lines)](../../examples/pedal-element-lines/),
[\<staff-distance\>](../../examples/staff-distance-element/), [Tutorial:
Après un rêve](../../examples/tutorial-apres-un-reve/), [Tutorial:
Chopin Prelude](../../examples/tutorial-chopin-prelude/), [Tutorial:
Percussion](../../examples/tutorial-percussion/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
