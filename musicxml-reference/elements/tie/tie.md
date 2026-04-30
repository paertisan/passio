[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> tie

# The \<tie\> element

Parent element: [\<note\>](../note/)

The \<tie\> element indicates that a tie begins or ends with this note.
The \<tie\> element indicates sound; the \<tied\> element indicates
notation.

## Content

Always empty.

## Attributes

  Name        Type                                         Required?   Description
  ----------- -------------------------------------------- ----------- -----------------------------------------------------------------------------------------
  type        [start-stop](../../data-types/start-stop/)   Yes         Indicates if this is the start or stop of the tie.
  time-only   [time-only](../../data-types/time-only/)     No          Indicates which particular times to apply a \<tie\> element through a repeated section.

## Examples

This element is used in the following examples:

[\<humming\>](../../examples/humming-element/),
[\<tied\>](../../examples/tied-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/)
