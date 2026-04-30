[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Examples](../) \> \<assess\> and \<player\>

# \<assess\> and \<player\>

![](../../../static/examples/assess-player-elements.png)

A women\'s choral part is set up so that on three-way splits, first
sopranos should sing the top note, second sopranos should sing the
middle note, and all altos should sing the bottom note. A listening
application can then see if the pitch is correct based on which player
is selected.

::: xmlmarkup
[\<[score-partwise](../../elements/score-partwise/){.tag}
[version]{.attrname}=\"[4.1](../../data-types/xsd-token/){.attrval}\"\>
\<[part-list](../../elements/part-list/){.tag}\>
\<[score-part](../../elements/score-part/){.tag}
[id]{.attrname}=\"[P1](../../data-types/xsd-ID/){.attrval}\"\>
\<[part-name](../../elements/part-name/){.tag}\>[Soprano
Alto]{.xmltxt}\</[part-name](../../elements/part-name/){.tag}\>
\<[part-name-display](../../elements/part-name-display/){.tag}\>
\<[display-text](../../elements/display-text/){.tag}
[xml:space]{.attrname}=\"[preserve](../../data-types/xml-space/){.attrval}\"\>[Soprano
Alto]{.xmltxt}\</[display-text](../../elements/display-text/){.tag}\>
\</[part-name-display](../../elements/part-name-display/){.tag}\>
\<[score-instrument](../../elements/score-instrument/){.tag}
[id]{.attrname}=\"[P1-I1](../../data-types/xsd-ID/){.attrval}\"\>
\<[instrument-name](../../elements/instrument-name/){.tag}\>[ARIA
Player]{.xmltxt}\</[instrument-name](../../elements/instrument-name/){.tag}\>
\<[instrument-sound](../../elements/instrument-sound/){.tag}\>[voice.soprano]{.xmltxt}\</[instrument-sound](../../elements/instrument-sound/){.tag}\>
\</[score-instrument](../../elements/score-instrument/){.tag}\>
\<[score-instrument](../../elements/score-instrument/){.tag}
[id]{.attrname}=\"[P1-I2](../../data-types/xsd-ID/){.attrval}\"\>
\<[instrument-name](../../elements/instrument-name/){.tag}\>[ARIA
Player]{.xmltxt}\</[instrument-name](../../elements/instrument-name/){.tag}\>
\<[instrument-sound](../../elements/instrument-sound/){.tag}\>[voice.alto]{.xmltxt}\</[instrument-sound](../../elements/instrument-sound/){.tag}\>
\</[score-instrument](../../elements/score-instrument/){.tag}\>
]{.nodiff}[ \<[player](../../elements/player/){.tag}
[id]{.attrname}=\"[P1-M1](../../data-types/xsd-ID/){.attrval}\"\>
\<[player-name](../../elements/player-name/){.tag}\>[Soprano
1]{.xmltxt}\</[player-name](../../elements/player-name/){.tag}\>
\</[player](../../elements/player/){.tag}\>
\<[player](../../elements/player/){.tag}
[id]{.attrname}=\"[P1-M2](../../data-types/xsd-ID/){.attrval}\"\>
\<[player-name](../../elements/player-name/){.tag}\>[Soprano
2]{.xmltxt}\</[player-name](../../elements/player-name/){.tag}\>
\</[player](../../elements/player/){.tag}\>
\<[player](../../elements/player/){.tag}
[id]{.attrname}=\"[P1-M3](../../data-types/xsd-ID/){.attrval}\"\>
\<[player-name](../../elements/player-name/){.tag}\>[Alto
1]{.xmltxt}\</[player-name](../../elements/player-name/){.tag}\>
\</[player](../../elements/player/){.tag}\>
\<[player](../../elements/player/){.tag}
[id]{.attrname}=\"[P1-M4](../../data-types/xsd-ID/){.attrval}\"\>
\<[player-name](../../elements/player-name/){.tag}\>[Alto
2]{.xmltxt}\</[player-name](../../elements/player-name/){.tag}\>
\</[player](../../elements/player/){.tag}\> ]{.diff}[
\</[score-part](../../elements/score-part/){.tag}\>
\</[part-list](../../elements/part-list/){.tag}\>
\<[part](../../elements/part-partwise/){.tag}
[id]{.attrname}=\"[P1](../../data-types/xsd-IDREF/){.attrval}\"\>
\<[measure](../../elements/measure-partwise/){.tag}
[number]{.attrname}=\"[1](../../data-types/xsd-token/){.attrval}\"
[width]{.attrname}=\"[191](../../data-types/tenths/){.attrval}\"\>
\<[attributes](../../elements/attributes/){.tag}\>
\<[divisions](../../elements/divisions/){.tag}\>[2]{.xmltxt}\</[divisions](../../elements/divisions/){.tag}\>
\<[key](../../elements/key/){.tag}\>
\<[fifths](../../elements/fifths/){.tag}\>[0]{.xmltxt}\</[fifths](../../elements/fifths/){.tag}\>
\<[mode](../../elements/mode/){.tag}\>[minor]{.xmltxt}\</[mode](../../elements/mode/){.tag}\>
\</[key](../../elements/key/){.tag}\>
\<[time](../../elements/time/){.tag}\>
\<[beats](../../elements/beats/){.tag}\>[4]{.xmltxt}\</[beats](../../elements/beats/){.tag}\>
\<[beat-type](../../elements/beat-type/){.tag}\>[4]{.xmltxt}\</[beat-type](../../elements/beat-type/){.tag}\>
\</[time](../../elements/time/){.tag}\>
\<[clef](../../elements/clef/){.tag}\>
\<[sign](../../elements/sign/){.tag}\>[G]{.xmltxt}\</[sign](../../elements/sign/){.tag}\>
\<[line](../../elements/line/){.tag}\>[2]{.xmltxt}\</[line](../../elements/line/){.tag}\>
\</[clef](../../elements/clef/){.tag}\>
\</[attributes](../../elements/attributes/){.tag}\>
\<[note](../../elements/note/){.tag}
[default-x]{.attrname}=\"[83](../../data-types/tenths/){.attrval}\"\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[A]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[4]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[instrument](../../elements/instrument/){.tag}
[id]{.attrname}=\"[P1-I2](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[whole]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[lyric](../../elements/lyric/){.tag}
[default-y]{.attrname}=\"[-62](../../data-types/tenths/){.attrval}\"
[justify]{.attrname}=\"[left](../../data-types/left-center-right/){.attrval}\"
[number]{.attrname}=\"[1](../../data-types/xsd-NMTOKEN/){.attrval}\"\>
\<[syllabic](../../elements/syllabic/){.tag}\>[single]{.xmltxt}\</[syllabic](../../elements/syllabic/){.tag}\>
\<[text](../../elements/text/){.tag}\>[Ah]{.xmltxt}\</[text](../../elements/text/){.tag}\>
\<[extend](../../elements/extend/){.tag}
[type]{.attrname}=\"[start](../../data-types/start-stop-continue/){.attrval}\"/\>
\</[lyric](../../elements/lyric/){.tag}\> ]{.nodiff}[
\<[listen](../../elements/listen/){.tag}\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M1](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M2](../../data-types/xsd-IDREF/){.attrval}\"/\>
\</[listen](../../elements/listen/){.tag}\> ]{.diff}[
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}
[default-x]{.attrname}=\"[83](../../data-types/tenths/){.attrval}\"\>
\<[chord](../../elements/chord/){.tag}/\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[C]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[5]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[instrument](../../elements/instrument/){.tag}
[id]{.attrname}=\"[P1-I1](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[whole]{.xmltxt}\</[type](../../elements/type/){.tag}\>
]{.nodiff}[ \<[listen](../../elements/listen/){.tag}\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M3](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M4](../../data-types/xsd-IDREF/){.attrval}\"/\>
\</[listen](../../elements/listen/){.tag}\> ]{.diff}[
\</[note](../../elements/note/){.tag}\>
\</[measure](../../elements/measure-partwise/){.tag}\>
\<[measure](../../elements/measure-partwise/){.tag}
[number]{.attrname}=\"[2](../../data-types/xsd-token/){.attrval}\"
[width]{.attrname}=\"[120](../../data-types/tenths/){.attrval}\"\>
\<[note](../../elements/note/){.tag}
[default-x]{.attrname}=\"[13](../../data-types/tenths/){.attrval}\"\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[A]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[4]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[instrument](../../elements/instrument/){.tag}
[id]{.attrname}=\"[P1-I2](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[whole]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[lyric](../../elements/lyric/){.tag}
[number]{.attrname}=\"[1](../../data-types/xsd-NMTOKEN/){.attrval}\"\>
\<[extend](../../elements/extend/){.tag}
[type]{.attrname}=\"[stop](../../data-types/start-stop-continue/){.attrval}\"/\>
\</[lyric](../../elements/lyric/){.tag}\> ]{.nodiff}[
\<[listen](../../elements/listen/){.tag}\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M1](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M2](../../data-types/xsd-IDREF/){.attrval}\"/\>
\</[listen](../../elements/listen/){.tag}\> ]{.diff}[
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}
[default-x]{.attrname}=\"[13](../../data-types/tenths/){.attrval}\"\>
\<[chord](../../elements/chord/){.tag}/\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[C]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[5]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[instrument](../../elements/instrument/){.tag}
[id]{.attrname}=\"[P1-I1](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[whole]{.xmltxt}\</[type](../../elements/type/){.tag}\>
]{.nodiff}[ \<[listen](../../elements/listen/){.tag}\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M1](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M3](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M4](../../data-types/xsd-IDREF/){.attrval}\"/\>
\</[listen](../../elements/listen/){.tag}\> ]{.diff}[
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}
[default-x]{.attrname}=\"[13](../../data-types/tenths/){.attrval}\"\>
\<[chord](../../elements/chord/){.tag}/\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[E]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[5]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[instrument](../../elements/instrument/){.tag}
[id]{.attrname}=\"[P1-I1](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[whole]{.xmltxt}\</[type](../../elements/type/){.tag}\>
]{.nodiff}[ \<[listen](../../elements/listen/){.tag}\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M2](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M3](../../data-types/xsd-IDREF/){.attrval}\"/\>
\<[assess](../../elements/assess/){.tag}
[type]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[player]{.attrname}=\"[P1-M4](../../data-types/xsd-IDREF/){.attrval}\"/\>
\</[listen](../../elements/listen/){.tag}\> ]{.diff}[
\</[note](../../elements/note/){.tag}\>
\</[measure](../../elements/measure-partwise/){.tag}\>
\</[part](../../elements/part-partwise/){.tag}\>
\</[score-partwise](../../elements/score-partwise/){.tag}\>]{.nodiff}
:::
