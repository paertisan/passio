[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> metronome-tuplet

# The \<metronome-tuplet\> element

Parent element: [\<metronome-note\>](../metronome-note/)

![](../../../static/elements/metronome-tuplet.png)\
The \<metronome-tuplet\> element uses the same element structure as the
\<time-modification\> element, along with some attributes from the
\<tuplet\> element.

## Content

In this order

- [\<actual-notes\>](../actual-notes/) (Required)
- [\<normal-notes\>](../normal-notes/) (Required)
- In this order (Optional)
  - [\<normal-type\>](../normal-type/) (Required)
  - [\<normal-dot\>](../normal-dot/) (Zero or more times)

## Attributes

  Name          Type                                           Required?   Description
  ------------- ---------------------------------------------- ----------- -------------
  type          [start-stop](../../data-types/start-stop/)     Yes         
  bracket       [yes-no](../../data-types/yes-no/)             No          
  show-number   [show-tuplet](../../data-types/show-tuplet/)   No          

## Examples

This element is used in the following examples:

[\<metronome-note\>](../../examples/metronome-note-element/)
