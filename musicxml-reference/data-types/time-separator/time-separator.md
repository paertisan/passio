[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> time-separator

# time-separator data type

The time-separator type indicates how to display the arrangement between
the beats and beat-type values in a time signature. The default value is
none. The horizontal, diagonal, and vertical values represent
horizontal, diagonal lower-left to upper-right, and vertical lines
respectively. For these values, the beats and beat-type values are
arranged on either side of the separator line. The none value represents
no separator with the beats and beat-type arranged vertically. The
adjacent value represents no separator with the beats and beat-type
arranged horizontally.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  ------------ --------------------------------------------------------------
  adjacent     ![](../../../static/datatypes/time-separator-adjacent.png)
  diagonal     ![](../../../static/datatypes/time-separator-diagonal.png)
  horizontal   ![](../../../static/datatypes/time-separator-horizontal.png)
  none         ![](../../../static/datatypes/time-separator-none.png)
  vertical     ![](../../../static/datatypes/time-separator-vertical.png)
  ------------ --------------------------------------------------------------

## Where is this type used? {#where}

[\<interchangeable\>](../../elements/interchangeable/) --- \"separator\"
attribute

[\<time\>](../../elements/time/) --- \"separator\" attribute
