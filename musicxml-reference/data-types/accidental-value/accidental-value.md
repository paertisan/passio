[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> accidental-value

# accidental-value data type

The accidental-value type represents notated accidentals supported by
MusicXML. In the MusicXML 2.0 DTD this was a string with values that
could be included. The XSD strengthens the data typing to an enumerated
list. The quarter- and three-quarters- accidentals are Tartini-style
quarter-tone accidentals. The -down and -up accidentals are quarter-tone
accidentals that include arrows pointing down or up. The slash-
accidentals are used in Turkish classical music. The numbered sharp and
flat accidentals are superscripted versions of the accidental signs,
used in Turkish folk music. The sori and koron accidentals are
microtonal sharp and flat accidentals used in Iranian and Persian music.
The other accidental covers accidentals other than those listed here. It
is usually used in combination with the smufl attribute to specify a
particular Standard Music Font Layout (SMuFL) accidental. The smufl
attribute may be used with any accidental value to help specify the
appearance of symbols that share the same MusicXML semantics.

Base type: [string](../xsd-string/)

## Allowed values {#allowed}

  ---------------------- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  sharp                  []{.smufl}
  natural                []{.smufl}
  flat                   []{.smufl}
  double-sharp           []{.smufl}
  sharp-sharp            []{.smufl}
  flat-flat              []{.smufl}
  natural-sharp          []{.smufl}
  natural-flat           []{.smufl}
  quarter-flat           []{.smufl}
  quarter-sharp          []{.smufl}
  three-quarters-flat    []{.smufl}
  three-quarters-sharp   []{.smufl}
  sharp-down             []{.smufl}
  sharp-up               []{.smufl}
  natural-down           []{.smufl}
  natural-up             []{.smufl}
  flat-down              []{.smufl}
  flat-up                []{.smufl}
  double-sharp-down      []{.smufl}
  double-sharp-up        []{.smufl}
  flat-flat-down         []{.smufl}
  flat-flat-up           []{.smufl}
  arrow-down             []{.smufl}
  arrow-up               []{.smufl}
  triple-sharp           []{.smufl}
  triple-flat            []{.smufl}
  slash-quarter-sharp    []{.smufl}
  slash-sharp            []{.smufl}
  slash-flat             []{.smufl}
  double-slash-flat      []{.smufl}
  sharp-1                []{.smufl}
  sharp-2                []{.smufl}
  sharp-3                []{.smufl}
  sharp-5                []{.smufl}
  flat-1                 []{.smufl}
  flat-2                 []{.smufl}
  flat-3                 []{.smufl}
  flat-4                 []{.smufl}
  sori                   []{.smufl}
  koron                  []{.smufl}
  other                  Covers accidentals other than those listed here. It is usually used in combination with the smufl attribute to specify a particular Standard Music Font Layout (SMuFL) accidental.
  ---------------------- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Where is this type used? {#where}

[\<accidental\>](../../elements/accidental/)

[\<accidental-mark\>](../../elements/accidental-mark/)

[\<accidental-text\>](../../elements/accidental-text/)

[\<key-accidental\>](../../elements/key-accidental/)
