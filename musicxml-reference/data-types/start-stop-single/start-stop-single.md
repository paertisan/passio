[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> start-stop-single

# start-stop-single data type

The start-stop-single type is used for an attribute of musical elements
that can be used for either multi-note or single-note musical elements,
as for groupings.\
\
When multiple elements with the same tag are used within the same note,
their order within the MusicXML document should match the musical score
order.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  -------- -----------------------------------------
  start    Starting point of a multi-note element.
  stop     Stopping point of a multi-note element.
  single   Single-note element.
  -------- -----------------------------------------

## Where is this type used? {#where}

[\<grouping\>](../../elements/grouping/) --- \"type\" attribute

[\<level\>](../../elements/level/) --- \"type\" attribute

[\<other-notation\>](../../elements/other-notation/) --- \"type\"
attribute
