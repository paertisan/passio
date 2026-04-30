[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> time-only

# time-only data type

The time-only type is used to indicate that a particular playback- or
listening-related element only applies particular times through a
repeated section. The value is a comma-separated list of positive
integers arranged in ascending order, indicating which times through the
repeated section that the element applies.

Base type: [token](../xsd-token/)

Regex pattern: **`[1-9][0-9]*(, ?[1-9][0-9]*)*`**

## Where is this type used? {#where}

[\<assess\>](../../elements/assess/) --- \"time-only\" attribute

[\<lyric\>](../../elements/lyric/) --- \"time-only\" attribute

[\<note\>](../../elements/note/) --- \"time-only\" attribute

[\<other-listen\>](../../elements/other-listen/) --- \"time-only\"
attribute

[\<other-listening\>](../../elements/other-listening/) --- \"time-only\"
attribute

[\<sound\>](../../elements/sound/) --- \"time-only\" attribute

[\<sync\>](../../elements/sync/) --- \"time-only\" attribute

[\<tie\>](../../elements/tie/) --- \"time-only\" attribute

[\<wait\>](../../elements/wait/) --- \"time-only\" attribute
