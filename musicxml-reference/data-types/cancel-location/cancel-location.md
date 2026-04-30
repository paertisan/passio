[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> cancel-location

# cancel-location data type

The cancel-location type is used to indicate where a key signature
cancellation appears relative to a new key signature: to the left, to
the right, or before the barline and to the left. It is left if not
specified. For mid-measure key elements, a cancel-location of
before-barline should be treated like a cancel-location of left.

Base type: [string](../xsd-string/)

## Allowed values {#allowed}

  ---------------- -------------------------------------------------------------------
  left             ![](../../../static/datatypes/cancel-location-left.png)
  right            ![](../../../static/datatypes/cancel-location-right.png)
  before-barline   ![](../../../static/datatypes/cancel-location-before-barline.png)
  ---------------- -------------------------------------------------------------------

## Where is this type used? {#where}

[\<cancel\>](../../elements/cancel/) --- \"location\" attribute
