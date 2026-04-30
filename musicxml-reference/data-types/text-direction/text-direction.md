[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> text-direction

# text-direction data type

The text-direction type is used to adjust and override the Unicode
bidirectional text algorithm, similar to the Directionality data
category in the [W3C Internationalization Tag Set
recommendation](https://www.w3.org/TR/2007/REC-its-20070403/#directionality).

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  ----- ------------------------------
  ltr   Left-to-right embed.
  rtl   Right-to-left embed.
  lro   Left-to-right bidi-override.
  rlo   RIght-to-left bidi-override.
  ----- ------------------------------

## Where is this type used? {#where}

[\<accidental-text\>](../../elements/accidental-text/) --- \"dir\"
attribute

[\<credit-symbol\>](../../elements/credit-symbol/) --- \"dir\" attribute

[\<credit-words\>](../../elements/credit-words/) --- \"dir\" attribute

[\<display-text\>](../../elements/display-text/) --- \"dir\" attribute

[\<footnote\>](../../elements/footnote/) --- \"dir\" attribute

[\<rehearsal\>](../../elements/rehearsal/) --- \"dir\" attribute

[\<symbol\>](../../elements/symbol/) --- \"dir\" attribute

[\<text\>](../../elements/text/) --- \"dir\" attribute

[\<words\>](../../elements/words/) --- \"dir\" attribute
