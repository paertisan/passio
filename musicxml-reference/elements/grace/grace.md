[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> grace

# The \<grace\> element

Parent element: [\<note\>](../note/)

![](../../../static/elements/grace.png)\
The \<grace\> element indicates the presence of a grace note.

## Content

Always empty.

## Attributes

  Name                   Type                                       Required?   Description
  ---------------------- ------------------------------------------ ----------- ---------------------------------------------------------------------------------------------------------------------------------
  make-time              [divisions](../../data-types/divisions/)   No          Indicates to make time, not steal time, for grace note playback. The units are in real-time divisions for the grace note.
  slash                  [yes-no](../../data-types/yes-no/)         No          The value is yes for slashed grace notes and no if no slash is present.
  steal-time-following   [percent](../../data-types/percent/)       No          Indicates the percentage of time to steal from the following note for the grace note playback, as for appoggiaturas.
  steal-time-previous    [percent](../../data-types/percent/)       No          The steal-time-previous attribute indicates the percentage of time to steal from the previous note for the grace note playback.

## Examples

This element is used in the following examples:

[\<grace\>](../../examples/grace-element/), [\<grace\>
(Appoggiatura)](../../examples/grace-element-appoggiatura/)
