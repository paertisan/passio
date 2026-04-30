[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> symbol-size

# symbol-size data type

The symbol-size type is used to distinguish between full, cue sized,
grace cue sized, and oversized symbols.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  ----------- --------------------------------------------------------------------------
  cue         Use a cue-sized symbol, generally smaller than a full-sized symbol.
  full        Use a full-sized symbol.
  grace-cue   Use a grace-cue-sized symbol, generally smaller than a cue-sized symbol.
  large       Use an oversized symbol.
  ----------- --------------------------------------------------------------------------

## Where is this type used? {#where}

[\<accidental\>](../../elements/accidental/) --- \"size\" attribute

[\<accidental-mark\>](../../elements/accidental-mark/) --- \"size\"
attribute

[\<clef\>](../../elements/clef/) --- \"size\" attribute

[\<level\>](../../elements/level/) --- \"size\" attribute

[\<type\>](../../elements/type/) --- \"size\" attribute
