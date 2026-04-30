[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> system-relation

# system-relation data type

The system-relation type distinguishes elements that are associated with
a system rather than the particular part where the element appears.

Base type: [system-relation-number](../system-relation-number/)

## Allowed values {#allowed}

  ---------- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  only-top   The element should appear only on the top part of the current system.
  also-top   The element should appear on both the current part and the top part of the current system. If this value appears in a score, when parts are created the element should only appear once in this part, not twice.
  none       The element is associated only with the current part, not with the system.
  ---------- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Where is this type used? {#where}

[\<direction\>](../../elements/direction/) --- \"system\" attribute

[\<ending\>](../../elements/ending/) --- \"system\" attribute

[\<harmony\>](../../elements/harmony/) --- \"system\" attribute
