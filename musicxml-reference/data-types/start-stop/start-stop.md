[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> start-stop

# start-stop data type

The start-stop type is used for an attribute of musical elements that
can either start or stop, such as tuplets.\
\
The values of start and stop refer to how an element appears in musical
score order, not in MusicXML document order. An element with a stop
attribute may precede the corresponding element with a start attribute
within a MusicXML document. This is particularly common in multi-staff
music. For example, the stopping point for a tuplet may appear in staff
1 before the starting point for the tuplet appears in staff 2 later in
the document.\
\
When multiple elements with the same tag are used within the same note,
their order within the MusicXML document should match the musical score
order.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  ------- -------------------------------
  start   Starting point of an element.
  stop    Stopping point of an element.
  ------- -------------------------------

## Where is this type used? {#where}

[\<barre\>](../../elements/barre/) --- \"type\" attribute

[\<beat-repeat\>](../../elements/beat-repeat/) --- \"type\" attribute

[\<glissando\>](../../elements/glissando/) --- \"type\" attribute

[\<hammer-on\>](../../elements/hammer-on/) --- \"type\" attribute

[\<measure-repeat\>](../../elements/measure-repeat/) --- \"type\"
attribute

[\<metronome-tied\>](../../elements/metronome-tied/) --- \"type\"
attribute

[\<metronome-tuplet\>](../../elements/metronome-tuplet/) --- \"type\"
attribute

[\<part-group\>](../../elements/part-group/) --- \"type\" attribute

[\<principal-voice\>](../../elements/principal-voice/) --- \"type\"
attribute

[\<pull-off\>](../../elements/pull-off/) --- \"type\" attribute

[\<slash\>](../../elements/slash/) --- \"type\" attribute

[\<slide\>](../../elements/slide/) --- \"type\" attribute

[\<tie\>](../../elements/tie/) --- \"type\" attribute

[\<tuplet\>](../../elements/tuplet/) --- \"type\" attribute
