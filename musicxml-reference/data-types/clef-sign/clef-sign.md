[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> clef-sign

# clef-sign data type

The clef-sign type represents the different clef symbols.

Base type: [string](../xsd-string/)

## Allowed values {#allowed}

  ----------------------------------- ----------------------------------------------------
  G                                   ![](../../../static/datatypes/clef-G.png)

  F                                   ![](../../../static/datatypes/clef-F.png)

  C                                   ![](../../../static/datatypes/clef-C.png)

  percussion                          ![](../../../static/datatypes/clef-percussion.png)

  TAB                                 ![](../../../static/datatypes/clef-TAB.png)\
                                      The TAB sign indicates that the music that follows
                                      should be in tablature notation.

  jianpu                              The jianpu sign indicates that the music that
                                      follows should be in jianpu numbered notation.
                                      Unlike TAB, a jianpu sign does not correspond to a
                                      visual clef notation.

  none                                Deprecated as of MusicXML 4.0. Use the clef
                                      element\'s print-object attribute instead. When the
                                      none sign is used, notes should be displayed as if
                                      in treble clef.
  ----------------------------------- ----------------------------------------------------

## Where is this type used? {#where}

[\<sign\>](../../elements/sign/)
