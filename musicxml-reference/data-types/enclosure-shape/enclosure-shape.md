[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> enclosure-shape

# enclosure-shape data type

The enclosure-shape type describes the shape and presence / absence of
an enclosure around text or symbols. A bracket enclosure is similar to a
rectangle with the bottom line missing, as is common in jazz notation.
An inverted-bracket enclosure is similar to a rectangle with the top
line missing.

Base type: [token](../xsd-token/)

## Allowed values {#allowed}

  ------------------ ---------------------------------------------------------------------
  rectangle          ![](../../../static/datatypes/enclosure-shape-rectangle.png)
  square             ![](../../../static/datatypes/enclosure-shape-square.png)
  oval               ![](../../../static/datatypes/enclosure-shape-oval.png)
  circle             ![](../../../static/datatypes/enclosure-shape-circle.png)
  bracket            ![](../../../static/datatypes/enclosure-shape-bracket.png)
  inverted-bracket   ![](../../../static/datatypes/enclosure-shape-inverted-bracket.png)
  triangle           ![](../../../static/datatypes/enclosure-shape-triangle.png)
  diamond            ![](../../../static/datatypes/enclosure-shape-diamond.png)
  pentagon           ![](../../../static/datatypes/enclosure-shape-pentagon.png)
  hexagon            ![](../../../static/datatypes/enclosure-shape-hexagon.png)
  heptagon           ![](../../../static/datatypes/enclosure-shape-heptagon.png)
  octagon            ![](../../../static/datatypes/enclosure-shape-octagon.png)
  nonagon            ![](../../../static/datatypes/enclosure-shape-nonagon.png)
  decagon            ![](../../../static/datatypes/enclosure-shape-decagon.png)
  none               No enclosure is displayed.
  ------------------ ---------------------------------------------------------------------

## Where is this type used? {#where}

[\<accidental-text\>](../../elements/accidental-text/) --- \"enclosure\"
attribute

[\<credit-symbol\>](../../elements/credit-symbol/) --- \"enclosure\"
attribute

[\<credit-words\>](../../elements/credit-words/) --- \"enclosure\"
attribute

[\<display-text\>](../../elements/display-text/) --- \"enclosure\"
attribute

[\<dynamics\>](../../elements/dynamics/) --- \"enclosure\" attribute

[\<footnote\>](../../elements/footnote/) --- \"enclosure\" attribute

[\<percussion\>](../../elements/percussion/) --- \"enclosure\" attribute

[\<rehearsal\>](../../elements/rehearsal/) --- \"enclosure\" attribute

[\<symbol\>](../../elements/symbol/) --- \"enclosure\" attribute

[\<words\>](../../elements/words/) --- \"enclosure\" attribute
