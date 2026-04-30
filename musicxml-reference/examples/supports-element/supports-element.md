[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Examples](../) \> \<supports\>

# \<supports\>

In this example, the software is specifying that all system breaks are
present in file, but all page breaks are not. The absence of any
\<print\> elements specifying page breaks should not be interpreted to
mean that all the music must fit together on a single page. Instead,
page breaks can be added by the importing software.

::: xmlmarkup
[\<[identification](../../elements/identification/){.tag}\>
\<[encoding](../../elements/encoding/){.tag}\>
\<[software](../../elements/software/){.tag}\>[My Notation
Software]{.xmltxt}\</[software](../../elements/software/){.tag}\>
\<[encoding-date](../../elements/encoding-date/){.tag}\>[2021-04-26]{.xmltxt}\</[encoding-date](../../elements/encoding-date/){.tag}\>
]{.nodiff}[ \<[supports](../../elements/supports/){.tag}
[type]{.attrname}=\"[yes](../../data-types/yes-no/){.attrval}\"
[element]{.attrname}=\"[print](../../data-types/xsd-NMTOKEN/){.attrval}\"
[attribute]{.attrname}=\"[new-system](../../data-types/xsd-NMTOKEN/){.attrval}\"
[value]{.attrname}=\"[yes](../../data-types/xsd-token/){.attrval}\"/\>
\<[supports](../../elements/supports/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[element]{.attrname}=\"[print](../../data-types/xsd-NMTOKEN/){.attrval}\"
[attribute]{.attrname}=\"[new-page](../../data-types/xsd-NMTOKEN/){.attrval}\"
[value]{.attrname}=\"[yes](../../data-types/xsd-token/){.attrval}\"/\>
]{.diff}[ \</[encoding](../../elements/encoding/){.tag}\>
\</[identification](../../elements/identification/){.tag}\>]{.nodiff}
:::
