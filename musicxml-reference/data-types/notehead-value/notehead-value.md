[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> notehead-value

# notehead-value data type

The notehead-value type indicates shapes other than the open and closed
ovals associated with note durations.\
\
The values do, re, mi, fa, fa up, so, la, and ti correspond to Aikin\'s
7-shape system. The fa up shape is typically used with upstems; the fa
shape is typically used with downstems or no stems.\
\
The arrow shapes differ from triangle and inverted triangle by being
centered on the stem. Slashed and back slashed notes include both the
normal notehead and a slash. The triangle shape has the tip of the
triangle pointing up; the inverted triangle shape has the tip of the
triangle pointing down. The left triangle shape is a right triangle with
the hypotenuse facing up and to the left.\
\
The other notehead covers noteheads other than those listed here. It is
usually used in combination with the smufl attribute to specify a
particular SMuFL notehead. The smufl attribute may be used with any
notehead value to help specify the appearance of symbols that share the
same MusicXML semantics. Noteheads in the SMuFL Note name noteheads and
Note name noteheads supplement ranges (U+E150--U+E1AF and
U+EEE0--U+EEFF) should not use the smufl attribute or the \"other\"
value, but instead use the notehead-text element.

Base type: [string](../xsd-string/)

## Allowed values {#allowed}

  ----------------------------------- ---------------------------------------------------------------------
  arrow down                          ![](../../../static/datatypes/notehead-value-arrow-down.png)

  arrow up                            ![](../../../static/datatypes/notehead-value-arrow-up.png)

  back slashed                        ![](../../../static/datatypes/notehead-value-back-slashed.png)

  circle dot                          ![](../../../static/datatypes/notehead-value-circle-dot.png)

  circle-x                            ![](../../../static/datatypes/notehead-value-circle-x.png)

  circled                             ![](../../../static/datatypes/notehead-value-circled.png)

  cluster                             ![](../../../static/datatypes/notehead-value-cluster.png)

  cross                               ![](../../../static/datatypes/notehead-value-cross.png)

  diamond                             ![](../../../static/datatypes/notehead-value-diamond.png)

  do                                  As in Aikin\'s 7-shape system:\
                                      ![](../../../static/datatypes/notehead-value-do.png)

  fa                                  As in Aikin\'s 7-shape system, typically used with downstems or no
                                      stems:\
                                      ![](../../../static/datatypes/notehead-value-fa.png)

  fa up                               As in Aikin\'s 7-shape system, typically used with upstems:\
                                      ![](../../../static/datatypes/notehead-value-fa-up.png)

  inverted triangle                   ![](../../../static/datatypes/notehead-value-inverted-triangle.png)

  la                                  As in Aikin\'s 7-shape system:\
                                      ![](../../../static/datatypes/notehead-value-la.png)

  left triangle                       ![](../../../static/datatypes/notehead-value-left-triangle.png)

  mi                                  As in Aikin\'s 7-shape system:\
                                      ![](../../../static/datatypes/notehead-value-mi.png)

  none                                ![](../../../static/datatypes/notehead-value-none.png)

  normal                              ![](../../../static/datatypes/notehead-value-normal.png)

  re                                  As in Aikin\'s 7-shape system:\
                                      ![](../../../static/datatypes/notehead-value-re.png)

  rectangle                           ![](../../../static/datatypes/notehead-value-rectangle.png)

  slash                               ![](../../../static/datatypes/notehead-value-slash.png)

  slashed                             ![](../../../static/datatypes/notehead-value-slashed.png)

  so                                  As in Aikin\'s 7-shape system:\
                                      ![](../../../static/datatypes/notehead-value-so.png)

  square                              ![](../../../static/datatypes/notehead-value-square.png)

  ti                                  As in Aikin\'s 7-shape system:\
                                      ![](../../../static/datatypes/notehead-value-ti.png)

  triangle                            ![](../../../static/datatypes/notehead-value-triangle.png)

  x                                   ![](../../../static/datatypes/notehead-value-x.png)

  other                               Noteheads other than those listed here. This value is usually used in
                                      combination with the smufl attribute to specify a particular SMuFL
                                      notehead. The smufl attribute may also be used with any notehead
                                      value to help specify the appearance of symbols that share the same
                                      MusicXML semantics. Noteheads in the SMuFL Note name noteheads and
                                      Note name noteheads supplement ranges (U+E150--U+E1AF and
                                      U+EEE0--U+EEFF) should not use the smufl attribute or the other
                                      value, but instead use the \<notehead-text\> element.
  ----------------------------------- ---------------------------------------------------------------------

## Where is this type used? {#where}

[\<notehead\>](../../elements/notehead/)
