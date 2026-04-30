[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> divisions

# divisions data type

The divisions type is used to express values in terms of the musical
divisions defined by the divisions element. It is preferred that these
be integer values both for MIDI interoperability and to avoid roundoff
errors.

Base type: [decimal](../xsd-decimal/)

## Where is this type used? {#where}

[\<offset\>](../../elements/offset/)

[\<barline\>](../../elements/barline/) --- \"divisions\" attribute

[\<grace\>](../../elements/grace/) --- \"make-time\" attribute

[\<note\>](../../elements/note/) --- \"attack\" attribute

[\<note\>](../../elements/note/) --- \"release\" attribute

[\<release\>](../../elements/release/) --- \"offset\" attribute

[\<slur\>](../../elements/slur/) --- \"bezier-offset\" attribute

[\<slur\>](../../elements/slur/) --- \"bezier-offset2\" attribute

[\<sound\>](../../elements/sound/) --- \"divisions\" attribute

[\<tied\>](../../elements/tied/) --- \"bezier-offset\" attribute

[\<tied\>](../../elements/tied/) --- \"bezier-offset2\" attribute
