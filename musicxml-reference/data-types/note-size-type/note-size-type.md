[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> note-size-type

# note-size-type data type

The note-size-type type indicates the type of note size being defined by
a \<note-size\> element.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  ----------- -----------------------------------------------------------------------------------------------------------------------------------------------------
  cue         The cue type is used for notes of cue size that do not include a \<grace\> element, whether defined explicitly or implicitly via a \<cue\> element.
  grace       The grace type is used for notes of cue size that include a \<grace\> element.
  grace-cue   The grace-cue type is used for notes of grace-cue size.
  large       The large type is used for notes of large size.
  ----------- -----------------------------------------------------------------------------------------------------------------------------------------------------

## Where is this type used? {#where}

[\<note-size\>](../../elements/note-size/) --- \"type\" attribute
