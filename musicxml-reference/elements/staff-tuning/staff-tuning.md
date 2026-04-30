[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> staff-tuning

# The \<staff-tuning\> element

Parent element: [\<staff-details\>](../staff-details/)

![](../../../static/elements/staff-tuning.png)

The \<staff-tuning\> element specifies the open, non-capo tuning of the
lines on a tablature staff.

## Content

In this order

- [\<tuning-step\>](../tuning-step/) (Required)
- [\<tuning-alter\>](../tuning-alter/) (Optional)
- [\<tuning-octave\>](../tuning-octave/) (Required)

## Attributes

  Name   Type                                         Required?   Description
  ------ -------------------------------------------- ----------- ------------------------------------------------------------------------
  line   [staff-line](../../data-types/staff-line/)   Yes         Indicates the staff line for this tuning, numbered from bottom to top.

## Examples

This element is used in the following examples:

[\<capo\>](../../examples/capo-element/),
[\<staff-tuning\>](../../examples/staff-tuning-element/),
[\<staff-type\>](../../examples/staff-type-element/), [Tutorial:
Tablature](../../examples/tutorial-tablature/)
