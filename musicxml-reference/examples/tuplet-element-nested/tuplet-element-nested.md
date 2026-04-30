[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Examples](../) \> \<tuplet\> (Nested)

# \<tuplet\> (Nested)

![](../../../static/examples/tuplet-element-nested.png)

::: xmlmarkup
[\<[measure](../../elements/measure-partwise/){.tag}
[number]{.attrname}=\"[23](../../data-types/xsd-token/){.attrval}\"\>
\<[note](../../elements/note/){.tag}\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[C]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[5]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[24]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[quarter]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[time-modification](../../elements/time-modification/){.tag}\>
\<[actual-notes](../../elements/actual-notes/){.tag}\>[3]{.xmltxt}\</[actual-notes](../../elements/actual-notes/){.tag}\>
\<[normal-notes](../../elements/normal-notes/){.tag}\>[2]{.xmltxt}\</[normal-notes](../../elements/normal-notes/){.tag}\>
\</[time-modification](../../elements/time-modification/){.tag}\>
\<[stem](../../elements/stem/){.tag}
[default-y]{.attrname}=\"[-50](../../data-types/tenths/){.attrval}\"\>[down]{.xmltxt}\</[stem](../../elements/stem/){.tag}\>
\<[notations](../../elements/notations/){.tag}\> ]{.nodiff}[
\<[tuplet](../../elements/tuplet/){.tag}
[bracket]{.attrname}=\"[yes](../../data-types/yes-no/){.attrval}\"
[number]{.attrname}=\"[1](../../data-types/number-level/){.attrval}\"
[placement]{.attrname}=\"[above](../../data-types/above-below/){.attrval}\"
[type]{.attrname}=\"[start](../../data-types/start-stop/){.attrval}\"/\>
]{.diff}[ \</[notations](../../elements/notations/){.tag}\>
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[B]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[4]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[24]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[quarter]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[time-modification](../../elements/time-modification/){.tag}\>
\<[actual-notes](../../elements/actual-notes/){.tag}\>[3]{.xmltxt}\</[actual-notes](../../elements/actual-notes/){.tag}\>
\<[normal-notes](../../elements/normal-notes/){.tag}\>[2]{.xmltxt}\</[normal-notes](../../elements/normal-notes/){.tag}\>
\</[time-modification](../../elements/time-modification/){.tag}\>
\<[stem](../../elements/stem/){.tag}
[default-y]{.attrname}=\"[-55](../../data-types/tenths/){.attrval}\"\>[down]{.xmltxt}\</[stem](../../elements/stem/){.tag}\>
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[A]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[4]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[eighth]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[time-modification](../../elements/time-modification/){.tag}\>
\<[actual-notes](../../elements/actual-notes/){.tag}\>[9]{.xmltxt}\</[actual-notes](../../elements/actual-notes/){.tag}\>
\<[normal-notes](../../elements/normal-notes/){.tag}\>[4]{.xmltxt}\</[normal-notes](../../elements/normal-notes/){.tag}\>
\<[normal-type](../../elements/normal-type/){.tag}\>[quarter]{.xmltxt}\</[normal-type](../../elements/normal-type/){.tag}\>
\</[time-modification](../../elements/time-modification/){.tag}\>
\<[stem](../../elements/stem/){.tag}
[default-y]{.attrname}=\"[10](../../data-types/tenths/){.attrval}\"\>[up]{.xmltxt}\</[stem](../../elements/stem/){.tag}\>
\<[beam](../../elements/beam/){.tag}
[number]{.attrname}=\"[1](../../data-types/beam-level/){.attrval}\"\>[begin]{.xmltxt}\</[beam](../../elements/beam/){.tag}\>
\<[notations](../../elements/notations/){.tag}\> ]{.nodiff}[
\<[tuplet](../../elements/tuplet/){.tag}
[number]{.attrname}=\"[2](../../data-types/number-level/){.attrval}\"
[bracket]{.attrname}=\"[no](../../data-types/yes-no/){.attrval}\"
[placement]{.attrname}=\"[above](../../data-types/above-below/){.attrval}\"
[type]{.attrname}=\"[start](../../data-types/start-stop/){.attrval}\"\>
\<[tuplet-actual](../../elements/tuplet-actual/){.tag}\>
\<[tuplet-number](../../elements/tuplet-number/){.tag}\>[3]{.xmltxt}\</[tuplet-number](../../elements/tuplet-number/){.tag}\>
\<[tuplet-type](../../elements/tuplet-type/){.tag}\>[eighth]{.xmltxt}\</[tuplet-type](../../elements/tuplet-type/){.tag}\>
\</[tuplet-actual](../../elements/tuplet-actual/){.tag}\>
\<[tuplet-normal](../../elements/tuplet-normal/){.tag}\>
\<[tuplet-number](../../elements/tuplet-number/){.tag}\>[1]{.xmltxt}\</[tuplet-number](../../elements/tuplet-number/){.tag}\>
\<[tuplet-type](../../elements/tuplet-type/){.tag}\>[quarter]{.xmltxt}\</[tuplet-type](../../elements/tuplet-type/){.tag}\>
\</[tuplet-normal](../../elements/tuplet-normal/){.tag}\>
\</[tuplet](../../elements/tuplet/){.tag}\> ]{.diff}[
\</[notations](../../elements/notations/){.tag}\>
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[G]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[4]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[eighth]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[time-modification](../../elements/time-modification/){.tag}\>
\<[actual-notes](../../elements/actual-notes/){.tag}\>[9]{.xmltxt}\</[actual-notes](../../elements/actual-notes/){.tag}\>
\<[normal-notes](../../elements/normal-notes/){.tag}\>[4]{.xmltxt}\</[normal-notes](../../elements/normal-notes/){.tag}\>
\<[normal-type](../../elements/normal-type/){.tag}\>[quarter]{.xmltxt}\</[normal-type](../../elements/normal-type/){.tag}\>
\</[time-modification](../../elements/time-modification/){.tag}\>
\<[stem](../../elements/stem/){.tag}
[default-y]{.attrname}=\"[8](../../data-types/tenths/){.attrval}\"\>[up]{.xmltxt}\</[stem](../../elements/stem/){.tag}\>
\<[beam](../../elements/beam/){.tag}
[number]{.attrname}=\"[1](../../data-types/beam-level/){.attrval}\"\>[continue]{.xmltxt}\</[beam](../../elements/beam/){.tag}\>
\</[note](../../elements/note/){.tag}\>
\<[note](../../elements/note/){.tag}\>
\<[pitch](../../elements/pitch/){.tag}\>
\<[step](../../elements/step/){.tag}\>[F]{.xmltxt}\</[step](../../elements/step/){.tag}\>
\<[octave](../../elements/octave/){.tag}\>[4]{.xmltxt}\</[octave](../../elements/octave/){.tag}\>
\</[pitch](../../elements/pitch/){.tag}\>
\<[duration](../../elements/duration/){.tag}\>[8]{.xmltxt}\</[duration](../../elements/duration/){.tag}\>
\<[voice](../../elements/voice/){.tag}\>[1]{.xmltxt}\</[voice](../../elements/voice/){.tag}\>
\<[type](../../elements/type/){.tag}\>[eighth]{.xmltxt}\</[type](../../elements/type/){.tag}\>
\<[time-modification](../../elements/time-modification/){.tag}\>
\<[actual-notes](../../elements/actual-notes/){.tag}\>[9]{.xmltxt}\</[actual-notes](../../elements/actual-notes/){.tag}\>
\<[normal-notes](../../elements/normal-notes/){.tag}\>[4]{.xmltxt}\</[normal-notes](../../elements/normal-notes/){.tag}\>
\<[normal-type](../../elements/normal-type/){.tag}\>[quarter]{.xmltxt}\</[normal-type](../../elements/normal-type/){.tag}\>
\</[time-modification](../../elements/time-modification/){.tag}\>
\<[stem](../../elements/stem/){.tag}
[default-y]{.attrname}=\"[5](../../data-types/tenths/){.attrval}\"\>[up]{.xmltxt}\</[stem](../../elements/stem/){.tag}\>
\<[beam](../../elements/beam/){.tag}
[number]{.attrname}=\"[1](../../data-types/beam-level/){.attrval}\"\>[end]{.xmltxt}\</[beam](../../elements/beam/){.tag}\>
\<[notations](../../elements/notations/){.tag}\> ]{.nodiff}[
\<[tuplet](../../elements/tuplet/){.tag}
[number]{.attrname}=\"[1](../../data-types/number-level/){.attrval}\"
[type]{.attrname}=\"[stop](../../data-types/start-stop/){.attrval}\"/\>
\<[tuplet](../../elements/tuplet/){.tag}
[number]{.attrname}=\"[2](../../data-types/number-level/){.attrval}\"
[type]{.attrname}=\"[stop](../../data-types/start-stop/){.attrval}\"/\>
]{.diff}[ \</[notations](../../elements/notations/){.tag}\>
\</[note](../../elements/note/){.tag}\>
\</[measure](../../elements/measure-partwise/){.tag}\>]{.nodiff}
:::
