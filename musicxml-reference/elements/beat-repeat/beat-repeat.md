[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> beat-repeat

# The \<beat-repeat\> element

Parent element: [\<measure-style\>](../measure-style/)

![](../../../static/elements/beat-repeat.png)

The \<beat-repeat\> element is used to indicate that a single beat (but
possibly many notes) is repeated.

The stop type indicates the first beat where the repeats are no longer
displayed. Both the start and stop of the beats being repeated should be
specified unless the repeats are displayed through the end of the part.

The \<beat-repeat\> element specifies a notation style for repetitions.
The actual music being repeated needs to be repeated within the MusicXML
file. This element specifies the notation that indicates the repeat.

## Content

In this order (Optional)

- In this order (Optional)
  - [\<slash-type\>](../slash-type/) (Required)
  - [\<slash-dot\>](../slash-dot/) (Zero or more times)
- [\<except-voice\>](../except-voice/) (Zero or more times)

## Attributes

  Name       Type                                                       Required?   Description
  ---------- ---------------------------------------------------------- ----------- ----------------------------------------------------------------------------------------------------------------------------
  type       [start-stop](../../data-types/start-stop/)                 Yes         Indicates the starting or stopping point of the section displaying the beat repeat symbols.
  slashes    [positiveInteger](../../data-types/xsd-positiveInteger/)   No          Specifies the number of slashes to use in the symbol. The value is 1 if not specified.
  use-dots   [yes-no](../../data-types/yes-no/)                         No          Indicates whether or not to use dots as well (for instance, with mixed rhythm patterns). The value is no if not specified.

## Examples

This element is used in the following examples:

[\<beat-repeat\>](../../examples/beat-repeat-element/)
