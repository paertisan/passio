[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> time-symbol

# time-symbol data type

The time-symbol type indicates how to display a time signature. The
normal value is the usual fractional display, and is the implied symbol
type if none is specified. Other options are the common and cut time
symbols, as well as a single number with an implied denominator. The
note symbol indicates that the \<beat-type\> should be represented with
the corresponding downstem note rather than a number. The dotted-note
symbol indicates that the \<beat-type\> should be represented with a
dotted downstem note that corresponds to three times the \<beat-type\>
value, and a numerator that is one third the \<beats\> value.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  --------------- --------------------------------------------------------------
  common          ![](../../../static/datatypes/time-symbol-common.png)
  cut             ![](../../../static/datatypes/time-symbol-cut.png)
  dotted-note     ![](../../../static/datatypes/time-symbol-dotted-note.png)
  normal          ![](../../../static/datatypes/time-symbol-normal.png)
  note            ![](../../../static/datatypes/time-symbol-note.png)
  single-number   ![](../../../static/datatypes/time-symbol-single-number.png)
  --------------- --------------------------------------------------------------

## Where is this type used? {#where}

[\<interchangeable\>](../../elements/interchangeable/) --- \"symbol\"
attribute

[\<time\>](../../elements/time/) --- \"symbol\" attribute
