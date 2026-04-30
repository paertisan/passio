[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> degree

# The \<degree\> element

Parent element: [\<harmony\>](../harmony/)

The \<degree\> element is used to add, alter, or subtract individual
notes in the chord. The print-object attribute can be used to keep the
degree from printing separately when it has already taken into account
in the text attribute of the \<kind\> element.

A harmony with a \<kind\> value of other can be spelled explicitly by
using a series of \<degree\> elements together with a \<root\>,
\<numeral\>, or \<function\> element.

## Content

In this order

- [\<degree-value\>](../degree-value/) (Required)
- [\<degree-alter\>](../degree-alter/) (Required)
- [\<degree-type\>](../degree-type/) (Required)

## Attributes

  Name           Type                                 Required?   Description
  -------------- ------------------------------------ ----------- --------------------------------------------------------------------------
  print-object   [yes-no](../../data-types/yes-no/)   No          Specifies whether or not to print an object. It is yes if not specified.

## Examples

This element is used in the following examples:

[\<degree-alter\>](../../examples/degree-alter-element/),
[\<degree-type\>](../../examples/degree-type-element/),
[\<degree-value\>](../../examples/degree-value-element/), [Tutorial:
Chord Symbols](../../examples/tutorial-chord-symbols/)
