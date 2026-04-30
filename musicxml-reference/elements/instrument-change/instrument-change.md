[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> instrument-change

# The \<instrument-change\> element

Parent element: [\<sound\>](../sound/)

The \<instrument-change\> element type represents a change to the
virtual instrument sound for a given \<score-instrument\>. All
\<instrument-change\> child elements can also be initially specified
within the \<score-instrument\> element.

## Content

In this order

- [\<instrument-sound\>](../instrument-sound/) (Optional)
- Zero or one of the following
  - [\<solo\>](../solo/)
  - [\<ensemble\>](../ensemble/)
- [\<virtual-instrument\>](../virtual-instrument/) (Optional)

## Attributes

  Name   Type                                   Required?   Description
  ------ -------------------------------------- ----------- ------------------------------------------------------------
  id     [IDREF](../../data-types/xsd-IDREF/)   Yes         Refers to the \<score-instrument\> affected by the change.

## Examples

This element is used in the following examples:

[\<instrument-change\>](../../examples/instrument-change-element/)
