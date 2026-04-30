[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \> [Data
types](../) \> tenths

# tenths data type

The tenths type is a number representing tenths of interline staff space
(positive or negative). Both integer and decimal values are allowed,
such as 5 for a half space and 2.5 for a quarter space. Interline space
is measured from the middle of a staff line.\
\
Distances in a MusicXML file are measured in tenths of staff space.
Tenths are then scaled to millimeters within the scaling element, used
in the defaults element at the start of a score. Individual staves can
apply a scaling factor to adjust staff size.\
\
When a MusicXML element or attribute refers to tenths, it means the
global tenths defined by the \<scaling\> element, not the local tenths
as adjusted by the \<staff-size\> element.

Base type: [decimal](../xsd-decimal/)

## Where is this type used? {#where}

[\<bottom-margin\>](../../elements/bottom-margin/)

[\<distance\>](../../elements/distance/)

[\<left-margin\>](../../elements/left-margin/)

[\<line-width\>](../../elements/line-width/)

[\<measure-distance\>](../../elements/measure-distance/)

[\<page-height\>](../../elements/page-height/)

[\<page-width\>](../../elements/page-width/)

[\<right-margin\>](../../elements/right-margin/)

[\<staff-distance\>](../../elements/staff-distance/)

[\<system-distance\>](../../elements/system-distance/)

[\<tenths\>](../../elements/tenths/)

[\<top-margin\>](../../elements/top-margin/)

[\<top-system-distance\>](../../elements/top-system-distance/)

[\<accent\>](../../elements/accent/) --- \"default-x\" attribute

[\<accent\>](../../elements/accent/) --- \"default-y\" attribute

[\<accent\>](../../elements/accent/) --- \"relative-x\" attribute

[\<accent\>](../../elements/accent/) --- \"relative-y\" attribute

[\<accidental\>](../../elements/accidental/) --- \"default-x\" attribute

[\<accidental\>](../../elements/accidental/) --- \"default-y\" attribute

[\<accidental\>](../../elements/accidental/) --- \"relative-x\"
attribute

[\<accidental\>](../../elements/accidental/) --- \"relative-y\"
attribute

[\<accidental-mark\>](../../elements/accidental-mark/) --- \"default-x\"
attribute

[\<accidental-mark\>](../../elements/accidental-mark/) --- \"default-y\"
attribute

[\<accidental-mark\>](../../elements/accidental-mark/)
--- \"relative-x\" attribute

[\<accidental-mark\>](../../elements/accidental-mark/)
--- \"relative-y\" attribute

[\<accidental-text\>](../../elements/accidental-text/) --- \"default-x\"
attribute

[\<accidental-text\>](../../elements/accidental-text/) --- \"default-y\"
attribute

[\<accidental-text\>](../../elements/accidental-text/)
--- \"relative-x\" attribute

[\<accidental-text\>](../../elements/accidental-text/)
--- \"relative-y\" attribute

[\<accordion-registration\>](../../elements/accordion-registration/)
--- \"default-x\" attribute

[\<accordion-registration\>](../../elements/accordion-registration/)
--- \"default-y\" attribute

[\<accordion-registration\>](../../elements/accordion-registration/)
--- \"relative-x\" attribute

[\<accordion-registration\>](../../elements/accordion-registration/)
--- \"relative-y\" attribute

[\<arpeggiate\>](../../elements/arpeggiate/) --- \"default-x\" attribute

[\<arpeggiate\>](../../elements/arpeggiate/) --- \"default-y\" attribute

[\<arpeggiate\>](../../elements/arpeggiate/) --- \"relative-x\"
attribute

[\<arpeggiate\>](../../elements/arpeggiate/) --- \"relative-y\"
attribute

[\<arrow\>](../../elements/arrow/) --- \"default-x\" attribute

[\<arrow\>](../../elements/arrow/) --- \"default-y\" attribute

[\<arrow\>](../../elements/arrow/) --- \"relative-x\" attribute

[\<arrow\>](../../elements/arrow/) --- \"relative-y\" attribute

[\<bass-alter\>](../../elements/bass-alter/) --- \"default-x\" attribute

[\<bass-alter\>](../../elements/bass-alter/) --- \"default-y\" attribute

[\<bass-alter\>](../../elements/bass-alter/) --- \"relative-x\"
attribute

[\<bass-alter\>](../../elements/bass-alter/) --- \"relative-y\"
attribute

[\<bass-separator\>](../../elements/bass-separator/) --- \"default-x\"
attribute

[\<bass-separator\>](../../elements/bass-separator/) --- \"default-y\"
attribute

[\<bass-separator\>](../../elements/bass-separator/) --- \"relative-x\"
attribute

[\<bass-separator\>](../../elements/bass-separator/) --- \"relative-y\"
attribute

[\<bass-step\>](../../elements/bass-step/) --- \"default-x\" attribute

[\<bass-step\>](../../elements/bass-step/) --- \"default-y\" attribute

[\<bass-step\>](../../elements/bass-step/) --- \"relative-x\" attribute

[\<bass-step\>](../../elements/bass-step/) --- \"relative-y\" attribute

[\<bend\>](../../elements/bend/) --- \"default-x\" attribute

[\<bend\>](../../elements/bend/) --- \"default-y\" attribute

[\<bend\>](../../elements/bend/) --- \"relative-x\" attribute

[\<bend\>](../../elements/bend/) --- \"relative-y\" attribute

[\<bracket\>](../../elements/bracket/) --- \"dash-length\" attribute

[\<bracket\>](../../elements/bracket/) --- \"space-length\" attribute

[\<bracket\>](../../elements/bracket/) --- \"default-x\" attribute

[\<bracket\>](../../elements/bracket/) --- \"default-y\" attribute

[\<bracket\>](../../elements/bracket/) --- \"relative-x\" attribute

[\<bracket\>](../../elements/bracket/) --- \"relative-y\" attribute

[\<bracket\>](../../elements/bracket/) --- \"end-length\" attribute

[\<brass-bend\>](../../elements/brass-bend/) --- \"default-x\" attribute

[\<brass-bend\>](../../elements/brass-bend/) --- \"default-y\" attribute

[\<brass-bend\>](../../elements/brass-bend/) --- \"relative-x\"
attribute

[\<brass-bend\>](../../elements/brass-bend/) --- \"relative-y\"
attribute

[\<breath-mark\>](../../elements/breath-mark/) --- \"default-x\"
attribute

[\<breath-mark\>](../../elements/breath-mark/) --- \"default-y\"
attribute

[\<breath-mark\>](../../elements/breath-mark/) --- \"relative-x\"
attribute

[\<breath-mark\>](../../elements/breath-mark/) --- \"relative-y\"
attribute

[\<caesura\>](../../elements/caesura/) --- \"default-x\" attribute

[\<caesura\>](../../elements/caesura/) --- \"default-y\" attribute

[\<caesura\>](../../elements/caesura/) --- \"relative-x\" attribute

[\<caesura\>](../../elements/caesura/) --- \"relative-y\" attribute

[\<clef\>](../../elements/clef/) --- \"default-x\" attribute

[\<clef\>](../../elements/clef/) --- \"default-y\" attribute

[\<clef\>](../../elements/clef/) --- \"relative-x\" attribute

[\<clef\>](../../elements/clef/) --- \"relative-y\" attribute

[\<coda\>](../../elements/coda/) --- \"default-x\" attribute

[\<coda\>](../../elements/coda/) --- \"default-y\" attribute

[\<coda\>](../../elements/coda/) --- \"relative-x\" attribute

[\<coda\>](../../elements/coda/) --- \"relative-y\" attribute

[\<credit-image\>](../../elements/credit-image/) --- \"default-x\"
attribute

[\<credit-image\>](../../elements/credit-image/) --- \"default-y\"
attribute

[\<credit-image\>](../../elements/credit-image/) --- \"relative-x\"
attribute

[\<credit-image\>](../../elements/credit-image/) --- \"relative-y\"
attribute

[\<credit-image\>](../../elements/credit-image/) --- \"height\"
attribute

[\<credit-image\>](../../elements/credit-image/) --- \"width\" attribute

[\<credit-symbol\>](../../elements/credit-symbol/) --- \"default-x\"
attribute

[\<credit-symbol\>](../../elements/credit-symbol/) --- \"default-y\"
attribute

[\<credit-symbol\>](../../elements/credit-symbol/) --- \"relative-x\"
attribute

[\<credit-symbol\>](../../elements/credit-symbol/) --- \"relative-y\"
attribute

[\<credit-words\>](../../elements/credit-words/) --- \"default-x\"
attribute

[\<credit-words\>](../../elements/credit-words/) --- \"default-y\"
attribute

[\<credit-words\>](../../elements/credit-words/) --- \"relative-x\"
attribute

[\<credit-words\>](../../elements/credit-words/) --- \"relative-y\"
attribute

[\<damp\>](../../elements/damp/) --- \"default-x\" attribute

[\<damp\>](../../elements/damp/) --- \"default-y\" attribute

[\<damp\>](../../elements/damp/) --- \"relative-x\" attribute

[\<damp\>](../../elements/damp/) --- \"relative-y\" attribute

[\<damp-all\>](../../elements/damp-all/) --- \"default-x\" attribute

[\<damp-all\>](../../elements/damp-all/) --- \"default-y\" attribute

[\<damp-all\>](../../elements/damp-all/) --- \"relative-x\" attribute

[\<damp-all\>](../../elements/damp-all/) --- \"relative-y\" attribute

[\<dashes\>](../../elements/dashes/) --- \"default-x\" attribute

[\<dashes\>](../../elements/dashes/) --- \"default-y\" attribute

[\<dashes\>](../../elements/dashes/) --- \"relative-x\" attribute

[\<dashes\>](../../elements/dashes/) --- \"relative-y\" attribute

[\<dashes\>](../../elements/dashes/) --- \"dash-length\" attribute

[\<dashes\>](../../elements/dashes/) --- \"space-length\" attribute

[\<degree-alter\>](../../elements/degree-alter/) --- \"default-x\"
attribute

[\<degree-alter\>](../../elements/degree-alter/) --- \"default-y\"
attribute

[\<degree-alter\>](../../elements/degree-alter/) --- \"relative-x\"
attribute

[\<degree-alter\>](../../elements/degree-alter/) --- \"relative-y\"
attribute

[\<degree-type\>](../../elements/degree-type/) --- \"default-x\"
attribute

[\<degree-type\>](../../elements/degree-type/) --- \"default-y\"
attribute

[\<degree-type\>](../../elements/degree-type/) --- \"relative-x\"
attribute

[\<degree-type\>](../../elements/degree-type/) --- \"relative-y\"
attribute

[\<degree-value\>](../../elements/degree-value/) --- \"default-x\"
attribute

[\<degree-value\>](../../elements/degree-value/) --- \"default-y\"
attribute

[\<degree-value\>](../../elements/degree-value/) --- \"relative-x\"
attribute

[\<degree-value\>](../../elements/degree-value/) --- \"relative-y\"
attribute

[\<delayed-inverted-turn\>](../../elements/delayed-inverted-turn/)
--- \"default-x\" attribute

[\<delayed-inverted-turn\>](../../elements/delayed-inverted-turn/)
--- \"default-y\" attribute

[\<delayed-inverted-turn\>](../../elements/delayed-inverted-turn/)
--- \"relative-x\" attribute

[\<delayed-inverted-turn\>](../../elements/delayed-inverted-turn/)
--- \"relative-y\" attribute

[\<delayed-turn\>](../../elements/delayed-turn/) --- \"default-x\"
attribute

[\<delayed-turn\>](../../elements/delayed-turn/) --- \"default-y\"
attribute

[\<delayed-turn\>](../../elements/delayed-turn/) --- \"relative-x\"
attribute

[\<delayed-turn\>](../../elements/delayed-turn/) --- \"relative-y\"
attribute

[\<detached-legato\>](../../elements/detached-legato/) --- \"default-x\"
attribute

[\<detached-legato\>](../../elements/detached-legato/) --- \"default-y\"
attribute

[\<detached-legato\>](../../elements/detached-legato/)
--- \"relative-x\" attribute

[\<detached-legato\>](../../elements/detached-legato/)
--- \"relative-y\" attribute

[\<directive\>](../../elements/directive/) --- \"default-x\" attribute

[\<directive\>](../../elements/directive/) --- \"default-y\" attribute

[\<directive\>](../../elements/directive/) --- \"relative-x\" attribute

[\<directive\>](../../elements/directive/) --- \"relative-y\" attribute

[\<display-text\>](../../elements/display-text/) --- \"default-x\"
attribute

[\<display-text\>](../../elements/display-text/) --- \"default-y\"
attribute

[\<display-text\>](../../elements/display-text/) --- \"relative-x\"
attribute

[\<display-text\>](../../elements/display-text/) --- \"relative-y\"
attribute

[\<doit\>](../../elements/doit/) --- \"default-x\" attribute

[\<doit\>](../../elements/doit/) --- \"default-y\" attribute

[\<doit\>](../../elements/doit/) --- \"relative-x\" attribute

[\<doit\>](../../elements/doit/) --- \"relative-y\" attribute

[\<doit\>](../../elements/doit/) --- \"dash-length\" attribute

[\<doit\>](../../elements/doit/) --- \"space-length\" attribute

[\<dot\>](../../elements/dot/) --- \"default-x\" attribute

[\<dot\>](../../elements/dot/) --- \"default-y\" attribute

[\<dot\>](../../elements/dot/) --- \"relative-x\" attribute

[\<dot\>](../../elements/dot/) --- \"relative-y\" attribute

[\<double-tongue\>](../../elements/double-tongue/) --- \"default-x\"
attribute

[\<double-tongue\>](../../elements/double-tongue/) --- \"default-y\"
attribute

[\<double-tongue\>](../../elements/double-tongue/) --- \"relative-x\"
attribute

[\<double-tongue\>](../../elements/double-tongue/) --- \"relative-y\"
attribute

[\<down-bow\>](../../elements/down-bow/) --- \"default-x\" attribute

[\<down-bow\>](../../elements/down-bow/) --- \"default-y\" attribute

[\<down-bow\>](../../elements/down-bow/) --- \"relative-x\" attribute

[\<down-bow\>](../../elements/down-bow/) --- \"relative-y\" attribute

[\<dynamics\>](../../elements/dynamics/) --- \"default-x\" attribute

[\<dynamics\>](../../elements/dynamics/) --- \"default-y\" attribute

[\<dynamics\>](../../elements/dynamics/) --- \"relative-x\" attribute

[\<dynamics\>](../../elements/dynamics/) --- \"relative-y\" attribute

[\<ending\>](../../elements/ending/) --- \"default-x\" attribute

[\<ending\>](../../elements/ending/) --- \"default-y\" attribute

[\<ending\>](../../elements/ending/) --- \"relative-x\" attribute

[\<ending\>](../../elements/ending/) --- \"relative-y\" attribute

[\<ending\>](../../elements/ending/) --- \"end-length\" attribute

[\<ending\>](../../elements/ending/) --- \"text-x\" attribute

[\<ending\>](../../elements/ending/) --- \"text-y\" attribute

[\<extend\>](../../elements/extend/) --- \"default-x\" attribute

[\<extend\>](../../elements/extend/) --- \"default-y\" attribute

[\<extend\>](../../elements/extend/) --- \"relative-x\" attribute

[\<extend\>](../../elements/extend/) --- \"relative-y\" attribute

[\<eyeglasses\>](../../elements/eyeglasses/) --- \"default-x\" attribute

[\<eyeglasses\>](../../elements/eyeglasses/) --- \"default-y\" attribute

[\<eyeglasses\>](../../elements/eyeglasses/) --- \"relative-x\"
attribute

[\<eyeglasses\>](../../elements/eyeglasses/) --- \"relative-y\"
attribute

[\<falloff\>](../../elements/falloff/) --- \"default-x\" attribute

[\<falloff\>](../../elements/falloff/) --- \"default-y\" attribute

[\<falloff\>](../../elements/falloff/) --- \"relative-x\" attribute

[\<falloff\>](../../elements/falloff/) --- \"relative-y\" attribute

[\<falloff\>](../../elements/falloff/) --- \"dash-length\" attribute

[\<falloff\>](../../elements/falloff/) --- \"space-length\" attribute

[\<fermata\>](../../elements/fermata/) --- \"default-x\" attribute

[\<fermata\>](../../elements/fermata/) --- \"default-y\" attribute

[\<fermata\>](../../elements/fermata/) --- \"relative-x\" attribute

[\<fermata\>](../../elements/fermata/) --- \"relative-y\" attribute

[\<figure-number\>](../../elements/figure-number/) --- \"default-x\"
attribute

[\<figure-number\>](../../elements/figure-number/) --- \"default-y\"
attribute

[\<figure-number\>](../../elements/figure-number/) --- \"relative-x\"
attribute

[\<figure-number\>](../../elements/figure-number/) --- \"relative-y\"
attribute

[\<figured-bass\>](../../elements/figured-bass/) --- \"default-x\"
attribute

[\<figured-bass\>](../../elements/figured-bass/) --- \"default-y\"
attribute

[\<figured-bass\>](../../elements/figured-bass/) --- \"relative-x\"
attribute

[\<figured-bass\>](../../elements/figured-bass/) --- \"relative-y\"
attribute

[\<fingering\>](../../elements/fingering/) --- \"default-x\" attribute

[\<fingering\>](../../elements/fingering/) --- \"default-y\" attribute

[\<fingering\>](../../elements/fingering/) --- \"relative-x\" attribute

[\<fingering\>](../../elements/fingering/) --- \"relative-y\" attribute

[\<fingernails\>](../../elements/fingernails/) --- \"default-x\"
attribute

[\<fingernails\>](../../elements/fingernails/) --- \"default-y\"
attribute

[\<fingernails\>](../../elements/fingernails/) --- \"relative-x\"
attribute

[\<fingernails\>](../../elements/fingernails/) --- \"relative-y\"
attribute

[\<flip\>](../../elements/flip/) --- \"default-x\" attribute

[\<flip\>](../../elements/flip/) --- \"default-y\" attribute

[\<flip\>](../../elements/flip/) --- \"relative-x\" attribute

[\<flip\>](../../elements/flip/) --- \"relative-y\" attribute

[\<footnote\>](../../elements/footnote/) --- \"default-x\" attribute

[\<footnote\>](../../elements/footnote/) --- \"default-y\" attribute

[\<footnote\>](../../elements/footnote/) --- \"relative-x\" attribute

[\<footnote\>](../../elements/footnote/) --- \"relative-y\" attribute

[\<frame\>](../../elements/frame/) --- \"default-x\" attribute

[\<frame\>](../../elements/frame/) --- \"default-y\" attribute

[\<frame\>](../../elements/frame/) --- \"relative-x\" attribute

[\<frame\>](../../elements/frame/) --- \"relative-y\" attribute

[\<frame\>](../../elements/frame/) --- \"height\" attribute

[\<frame\>](../../elements/frame/) --- \"width\" attribute

[\<function\>](../../elements/function/) --- \"default-x\" attribute

[\<function\>](../../elements/function/) --- \"default-y\" attribute

[\<function\>](../../elements/function/) --- \"relative-x\" attribute

[\<function\>](../../elements/function/) --- \"relative-y\" attribute

[\<glissando\>](../../elements/glissando/) --- \"default-x\" attribute

[\<glissando\>](../../elements/glissando/) --- \"default-y\" attribute

[\<glissando\>](../../elements/glissando/) --- \"relative-x\" attribute

[\<glissando\>](../../elements/glissando/) --- \"relative-y\" attribute

[\<glissando\>](../../elements/glissando/) --- \"dash-length\" attribute

[\<glissando\>](../../elements/glissando/) --- \"space-length\"
attribute

[\<golpe\>](../../elements/golpe/) --- \"default-x\" attribute

[\<golpe\>](../../elements/golpe/) --- \"default-y\" attribute

[\<golpe\>](../../elements/golpe/) --- \"relative-x\" attribute

[\<golpe\>](../../elements/golpe/) --- \"relative-y\" attribute

[\<group-abbreviation\>](../../elements/group-abbreviation/)
--- \"default-x\" attribute

[\<group-abbreviation\>](../../elements/group-abbreviation/)
--- \"default-y\" attribute

[\<group-abbreviation\>](../../elements/group-abbreviation/)
--- \"relative-x\" attribute

[\<group-abbreviation\>](../../elements/group-abbreviation/)
--- \"relative-y\" attribute

[\<group-name\>](../../elements/group-name/) --- \"default-x\" attribute

[\<group-name\>](../../elements/group-name/) --- \"default-y\" attribute

[\<group-name\>](../../elements/group-name/) --- \"relative-x\"
attribute

[\<group-name\>](../../elements/group-name/) --- \"relative-y\"
attribute

[\<group-symbol\>](../../elements/group-symbol/) --- \"default-x\"
attribute

[\<group-symbol\>](../../elements/group-symbol/) --- \"default-y\"
attribute

[\<group-symbol\>](../../elements/group-symbol/) --- \"relative-x\"
attribute

[\<group-symbol\>](../../elements/group-symbol/) --- \"relative-y\"
attribute

[\<half-muted\>](../../elements/half-muted/) --- \"default-x\" attribute

[\<half-muted\>](../../elements/half-muted/) --- \"default-y\" attribute

[\<half-muted\>](../../elements/half-muted/) --- \"relative-x\"
attribute

[\<half-muted\>](../../elements/half-muted/) --- \"relative-y\"
attribute

[\<hammer-on\>](../../elements/hammer-on/) --- \"default-x\" attribute

[\<hammer-on\>](../../elements/hammer-on/) --- \"default-y\" attribute

[\<hammer-on\>](../../elements/hammer-on/) --- \"relative-x\" attribute

[\<hammer-on\>](../../elements/hammer-on/) --- \"relative-y\" attribute

[\<handbell\>](../../elements/handbell/) --- \"default-x\" attribute

[\<handbell\>](../../elements/handbell/) --- \"default-y\" attribute

[\<handbell\>](../../elements/handbell/) --- \"relative-x\" attribute

[\<handbell\>](../../elements/handbell/) --- \"relative-y\" attribute

[\<harmon-mute\>](../../elements/harmon-mute/) --- \"default-x\"
attribute

[\<harmon-mute\>](../../elements/harmon-mute/) --- \"default-y\"
attribute

[\<harmon-mute\>](../../elements/harmon-mute/) --- \"relative-x\"
attribute

[\<harmon-mute\>](../../elements/harmon-mute/) --- \"relative-y\"
attribute

[\<harmonic\>](../../elements/harmonic/) --- \"default-x\" attribute

[\<harmonic\>](../../elements/harmonic/) --- \"default-y\" attribute

[\<harmonic\>](../../elements/harmonic/) --- \"relative-x\" attribute

[\<harmonic\>](../../elements/harmonic/) --- \"relative-y\" attribute

[\<harmony\>](../../elements/harmony/) --- \"default-x\" attribute

[\<harmony\>](../../elements/harmony/) --- \"default-y\" attribute

[\<harmony\>](../../elements/harmony/) --- \"relative-x\" attribute

[\<harmony\>](../../elements/harmony/) --- \"relative-y\" attribute

[\<harp-pedals\>](../../elements/harp-pedals/) --- \"default-x\"
attribute

[\<harp-pedals\>](../../elements/harp-pedals/) --- \"default-y\"
attribute

[\<harp-pedals\>](../../elements/harp-pedals/) --- \"relative-x\"
attribute

[\<harp-pedals\>](../../elements/harp-pedals/) --- \"relative-y\"
attribute

[\<haydn\>](../../elements/haydn/) --- \"default-x\" attribute

[\<haydn\>](../../elements/haydn/) --- \"default-y\" attribute

[\<haydn\>](../../elements/haydn/) --- \"relative-x\" attribute

[\<haydn\>](../../elements/haydn/) --- \"relative-y\" attribute

[\<heel\>](../../elements/heel/) --- \"default-x\" attribute

[\<heel\>](../../elements/heel/) --- \"default-y\" attribute

[\<heel\>](../../elements/heel/) --- \"relative-x\" attribute

[\<heel\>](../../elements/heel/) --- \"relative-y\" attribute

[\<hole\>](../../elements/hole/) --- \"default-x\" attribute

[\<hole\>](../../elements/hole/) --- \"default-y\" attribute

[\<hole\>](../../elements/hole/) --- \"relative-x\" attribute

[\<hole\>](../../elements/hole/) --- \"relative-y\" attribute

[\<image\>](../../elements/image/) --- \"default-x\" attribute

[\<image\>](../../elements/image/) --- \"default-y\" attribute

[\<image\>](../../elements/image/) --- \"relative-x\" attribute

[\<image\>](../../elements/image/) --- \"relative-y\" attribute

[\<image\>](../../elements/image/) --- \"height\" attribute

[\<image\>](../../elements/image/) --- \"width\" attribute

[\<inversion\>](../../elements/inversion/) --- \"default-x\" attribute

[\<inversion\>](../../elements/inversion/) --- \"default-y\" attribute

[\<inversion\>](../../elements/inversion/) --- \"relative-x\" attribute

[\<inversion\>](../../elements/inversion/) --- \"relative-y\" attribute

[\<inverted-mordent\>](../../elements/inverted-mordent/)
--- \"default-x\" attribute

[\<inverted-mordent\>](../../elements/inverted-mordent/)
--- \"default-y\" attribute

[\<inverted-mordent\>](../../elements/inverted-mordent/)
--- \"relative-x\" attribute

[\<inverted-mordent\>](../../elements/inverted-mordent/)
--- \"relative-y\" attribute

[\<inverted-turn\>](../../elements/inverted-turn/) --- \"default-x\"
attribute

[\<inverted-turn\>](../../elements/inverted-turn/) --- \"default-y\"
attribute

[\<inverted-turn\>](../../elements/inverted-turn/) --- \"relative-x\"
attribute

[\<inverted-turn\>](../../elements/inverted-turn/) --- \"relative-y\"
attribute

[\<inverted-vertical-turn\>](../../elements/inverted-vertical-turn/)
--- \"default-x\" attribute

[\<inverted-vertical-turn\>](../../elements/inverted-vertical-turn/)
--- \"default-y\" attribute

[\<inverted-vertical-turn\>](../../elements/inverted-vertical-turn/)
--- \"relative-x\" attribute

[\<inverted-vertical-turn\>](../../elements/inverted-vertical-turn/)
--- \"relative-y\" attribute

[\<key\>](../../elements/key/) --- \"default-x\" attribute

[\<key\>](../../elements/key/) --- \"default-y\" attribute

[\<key\>](../../elements/key/) --- \"relative-x\" attribute

[\<key\>](../../elements/key/) --- \"relative-y\" attribute

[\<kind\>](../../elements/kind/) --- \"default-x\" attribute

[\<kind\>](../../elements/kind/) --- \"default-y\" attribute

[\<kind\>](../../elements/kind/) --- \"relative-x\" attribute

[\<kind\>](../../elements/kind/) --- \"relative-y\" attribute

[\<left-divider\>](../../elements/left-divider/) --- \"default-x\"
attribute

[\<left-divider\>](../../elements/left-divider/) --- \"default-y\"
attribute

[\<left-divider\>](../../elements/left-divider/) --- \"relative-x\"
attribute

[\<left-divider\>](../../elements/left-divider/) --- \"relative-y\"
attribute

[\<line-detail\>](../../elements/line-detail/) --- \"width\" attribute

[\<link\>](../../elements/link/) --- \"default-x\" attribute

[\<link\>](../../elements/link/) --- \"default-y\" attribute

[\<link\>](../../elements/link/) --- \"relative-x\" attribute

[\<link\>](../../elements/link/) --- \"relative-y\" attribute

[\<lyric\>](../../elements/lyric/) --- \"default-x\" attribute

[\<lyric\>](../../elements/lyric/) --- \"default-y\" attribute

[\<lyric\>](../../elements/lyric/) --- \"relative-x\" attribute

[\<lyric\>](../../elements/lyric/) --- \"relative-y\" attribute

[\<measure\>](../../elements/measure-partwise/) --- \"width\" attribute

[\<measure\>](../../elements/measure-timewise/) --- \"width\" attribute

[\<measure-numbering\>](../../elements/measure-numbering/)
--- \"default-x\" attribute

[\<measure-numbering\>](../../elements/measure-numbering/)
--- \"default-y\" attribute

[\<measure-numbering\>](../../elements/measure-numbering/)
--- \"relative-x\" attribute

[\<measure-numbering\>](../../elements/measure-numbering/)
--- \"relative-y\" attribute

[\<metronome\>](../../elements/metronome/) --- \"default-x\" attribute

[\<metronome\>](../../elements/metronome/) --- \"default-y\" attribute

[\<metronome\>](../../elements/metronome/) --- \"relative-x\" attribute

[\<metronome\>](../../elements/metronome/) --- \"relative-y\" attribute

[\<mordent\>](../../elements/mordent/) --- \"default-x\" attribute

[\<mordent\>](../../elements/mordent/) --- \"default-y\" attribute

[\<mordent\>](../../elements/mordent/) --- \"relative-x\" attribute

[\<mordent\>](../../elements/mordent/) --- \"relative-y\" attribute

[\<non-arpeggiate\>](../../elements/non-arpeggiate/) --- \"default-x\"
attribute

[\<non-arpeggiate\>](../../elements/non-arpeggiate/) --- \"default-y\"
attribute

[\<non-arpeggiate\>](../../elements/non-arpeggiate/) --- \"relative-x\"
attribute

[\<non-arpeggiate\>](../../elements/non-arpeggiate/) --- \"relative-y\"
attribute

[\<note\>](../../elements/note/) --- \"default-x\" attribute

[\<note\>](../../elements/note/) --- \"default-y\" attribute

[\<note\>](../../elements/note/) --- \"relative-x\" attribute

[\<note\>](../../elements/note/) --- \"relative-y\" attribute

[\<numeral-alter\>](../../elements/numeral-alter/) --- \"default-x\"
attribute

[\<numeral-alter\>](../../elements/numeral-alter/) --- \"default-y\"
attribute

[\<numeral-alter\>](../../elements/numeral-alter/) --- \"relative-x\"
attribute

[\<numeral-alter\>](../../elements/numeral-alter/) --- \"relative-y\"
attribute

[\<numeral-root\>](../../elements/numeral-root/) --- \"default-x\"
attribute

[\<numeral-root\>](../../elements/numeral-root/) --- \"default-y\"
attribute

[\<numeral-root\>](../../elements/numeral-root/) --- \"relative-x\"
attribute

[\<numeral-root\>](../../elements/numeral-root/) --- \"relative-y\"
attribute

[\<octave-shift\>](../../elements/octave-shift/) --- \"dash-length\"
attribute

[\<octave-shift\>](../../elements/octave-shift/) --- \"space-length\"
attribute

[\<octave-shift\>](../../elements/octave-shift/) --- \"default-x\"
attribute

[\<octave-shift\>](../../elements/octave-shift/) --- \"default-y\"
attribute

[\<octave-shift\>](../../elements/octave-shift/) --- \"relative-x\"
attribute

[\<octave-shift\>](../../elements/octave-shift/) --- \"relative-y\"
attribute

[\<open\>](../../elements/open/) --- \"default-x\" attribute

[\<open\>](../../elements/open/) --- \"default-y\" attribute

[\<open\>](../../elements/open/) --- \"relative-x\" attribute

[\<open\>](../../elements/open/) --- \"relative-y\" attribute

[\<open-string\>](../../elements/open-string/) --- \"default-x\"
attribute

[\<open-string\>](../../elements/open-string/) --- \"default-y\"
attribute

[\<open-string\>](../../elements/open-string/) --- \"relative-x\"
attribute

[\<open-string\>](../../elements/open-string/) --- \"relative-y\"
attribute

[\<other-articulation\>](../../elements/other-articulation/)
--- \"default-x\" attribute

[\<other-articulation\>](../../elements/other-articulation/)
--- \"default-y\" attribute

[\<other-articulation\>](../../elements/other-articulation/)
--- \"relative-x\" attribute

[\<other-articulation\>](../../elements/other-articulation/)
--- \"relative-y\" attribute

[\<other-direction\>](../../elements/other-direction/) --- \"default-x\"
attribute

[\<other-direction\>](../../elements/other-direction/) --- \"default-y\"
attribute

[\<other-direction\>](../../elements/other-direction/)
--- \"relative-x\" attribute

[\<other-direction\>](../../elements/other-direction/)
--- \"relative-y\" attribute

[\<other-notation\>](../../elements/other-notation/) --- \"default-x\"
attribute

[\<other-notation\>](../../elements/other-notation/) --- \"default-y\"
attribute

[\<other-notation\>](../../elements/other-notation/) --- \"relative-x\"
attribute

[\<other-notation\>](../../elements/other-notation/) --- \"relative-y\"
attribute

[\<other-ornament\>](../../elements/other-ornament/) --- \"default-x\"
attribute

[\<other-ornament\>](../../elements/other-ornament/) --- \"default-y\"
attribute

[\<other-ornament\>](../../elements/other-ornament/) --- \"relative-x\"
attribute

[\<other-ornament\>](../../elements/other-ornament/) --- \"relative-y\"
attribute

[\<other-technical\>](../../elements/other-technical/) --- \"default-x\"
attribute

[\<other-technical\>](../../elements/other-technical/) --- \"default-y\"
attribute

[\<other-technical\>](../../elements/other-technical/)
--- \"relative-x\" attribute

[\<other-technical\>](../../elements/other-technical/)
--- \"relative-y\" attribute

[\<part-abbreviation\>](../../elements/part-abbreviation/)
--- \"default-x\" attribute

[\<part-abbreviation\>](../../elements/part-abbreviation/)
--- \"default-y\" attribute

[\<part-abbreviation\>](../../elements/part-abbreviation/)
--- \"relative-x\" attribute

[\<part-abbreviation\>](../../elements/part-abbreviation/)
--- \"relative-y\" attribute

[\<part-name\>](../../elements/part-name/) --- \"default-x\" attribute

[\<part-name\>](../../elements/part-name/) --- \"default-y\" attribute

[\<part-name\>](../../elements/part-name/) --- \"relative-x\" attribute

[\<part-name\>](../../elements/part-name/) --- \"relative-y\" attribute

[\<part-symbol\>](../../elements/part-symbol/) --- \"default-x\"
attribute

[\<part-symbol\>](../../elements/part-symbol/) --- \"default-y\"
attribute

[\<part-symbol\>](../../elements/part-symbol/) --- \"relative-x\"
attribute

[\<part-symbol\>](../../elements/part-symbol/) --- \"relative-y\"
attribute

[\<pedal\>](../../elements/pedal/) --- \"default-x\" attribute

[\<pedal\>](../../elements/pedal/) --- \"default-y\" attribute

[\<pedal\>](../../elements/pedal/) --- \"relative-x\" attribute

[\<pedal\>](../../elements/pedal/) --- \"relative-y\" attribute

[\<percussion\>](../../elements/percussion/) --- \"default-x\" attribute

[\<percussion\>](../../elements/percussion/) --- \"default-y\" attribute

[\<percussion\>](../../elements/percussion/) --- \"relative-x\"
attribute

[\<percussion\>](../../elements/percussion/) --- \"relative-y\"
attribute

[\<plop\>](../../elements/plop/) --- \"default-x\" attribute

[\<plop\>](../../elements/plop/) --- \"default-y\" attribute

[\<plop\>](../../elements/plop/) --- \"relative-x\" attribute

[\<plop\>](../../elements/plop/) --- \"relative-y\" attribute

[\<plop\>](../../elements/plop/) --- \"dash-length\" attribute

[\<plop\>](../../elements/plop/) --- \"space-length\" attribute

[\<pluck\>](../../elements/pluck/) --- \"default-x\" attribute

[\<pluck\>](../../elements/pluck/) --- \"default-y\" attribute

[\<pluck\>](../../elements/pluck/) --- \"relative-x\" attribute

[\<pluck\>](../../elements/pluck/) --- \"relative-y\" attribute

[\<prefix\>](../../elements/prefix/) --- \"default-x\" attribute

[\<prefix\>](../../elements/prefix/) --- \"default-y\" attribute

[\<prefix\>](../../elements/prefix/) --- \"relative-x\" attribute

[\<prefix\>](../../elements/prefix/) --- \"relative-y\" attribute

[\<principal-voice\>](../../elements/principal-voice/) --- \"default-x\"
attribute

[\<principal-voice\>](../../elements/principal-voice/) --- \"default-y\"
attribute

[\<principal-voice\>](../../elements/principal-voice/)
--- \"relative-x\" attribute

[\<principal-voice\>](../../elements/principal-voice/)
--- \"relative-y\" attribute

[\<print\>](../../elements/print/) --- \"staff-spacing\" attribute

[\<pull-off\>](../../elements/pull-off/) --- \"default-x\" attribute

[\<pull-off\>](../../elements/pull-off/) --- \"default-y\" attribute

[\<pull-off\>](../../elements/pull-off/) --- \"relative-x\" attribute

[\<pull-off\>](../../elements/pull-off/) --- \"relative-y\" attribute

[\<rehearsal\>](../../elements/rehearsal/) --- \"default-x\" attribute

[\<rehearsal\>](../../elements/rehearsal/) --- \"default-y\" attribute

[\<rehearsal\>](../../elements/rehearsal/) --- \"relative-x\" attribute

[\<rehearsal\>](../../elements/rehearsal/) --- \"relative-y\" attribute

[\<right-divider\>](../../elements/right-divider/) --- \"default-x\"
attribute

[\<right-divider\>](../../elements/right-divider/) --- \"default-y\"
attribute

[\<right-divider\>](../../elements/right-divider/) --- \"relative-x\"
attribute

[\<right-divider\>](../../elements/right-divider/) --- \"relative-y\"
attribute

[\<root-alter\>](../../elements/root-alter/) --- \"default-x\" attribute

[\<root-alter\>](../../elements/root-alter/) --- \"default-y\" attribute

[\<root-alter\>](../../elements/root-alter/) --- \"relative-x\"
attribute

[\<root-alter\>](../../elements/root-alter/) --- \"relative-y\"
attribute

[\<root-step\>](../../elements/root-step/) --- \"default-x\" attribute

[\<root-step\>](../../elements/root-step/) --- \"default-y\" attribute

[\<root-step\>](../../elements/root-step/) --- \"relative-x\" attribute

[\<root-step\>](../../elements/root-step/) --- \"relative-y\" attribute

[\<schleifer\>](../../elements/schleifer/) --- \"default-x\" attribute

[\<schleifer\>](../../elements/schleifer/) --- \"default-y\" attribute

[\<schleifer\>](../../elements/schleifer/) --- \"relative-x\" attribute

[\<schleifer\>](../../elements/schleifer/) --- \"relative-y\" attribute

[\<scoop\>](../../elements/scoop/) --- \"default-x\" attribute

[\<scoop\>](../../elements/scoop/) --- \"default-y\" attribute

[\<scoop\>](../../elements/scoop/) --- \"relative-x\" attribute

[\<scoop\>](../../elements/scoop/) --- \"relative-y\" attribute

[\<scoop\>](../../elements/scoop/) --- \"dash-length\" attribute

[\<scoop\>](../../elements/scoop/) --- \"space-length\" attribute

[\<segno\>](../../elements/segno/) --- \"default-x\" attribute

[\<segno\>](../../elements/segno/) --- \"default-y\" attribute

[\<segno\>](../../elements/segno/) --- \"relative-x\" attribute

[\<segno\>](../../elements/segno/) --- \"relative-y\" attribute

[\<shake\>](../../elements/shake/) --- \"default-x\" attribute

[\<shake\>](../../elements/shake/) --- \"default-y\" attribute

[\<shake\>](../../elements/shake/) --- \"relative-x\" attribute

[\<shake\>](../../elements/shake/) --- \"relative-y\" attribute

[\<slide\>](../../elements/slide/) --- \"default-x\" attribute

[\<slide\>](../../elements/slide/) --- \"default-y\" attribute

[\<slide\>](../../elements/slide/) --- \"relative-x\" attribute

[\<slide\>](../../elements/slide/) --- \"relative-y\" attribute

[\<slide\>](../../elements/slide/) --- \"dash-length\" attribute

[\<slide\>](../../elements/slide/) --- \"space-length\" attribute

[\<slur\>](../../elements/slur/) --- \"default-x\" attribute

[\<slur\>](../../elements/slur/) --- \"default-y\" attribute

[\<slur\>](../../elements/slur/) --- \"relative-x\" attribute

[\<slur\>](../../elements/slur/) --- \"relative-y\" attribute

[\<slur\>](../../elements/slur/) --- \"dash-length\" attribute

[\<slur\>](../../elements/slur/) --- \"space-length\" attribute

[\<slur\>](../../elements/slur/) --- \"bezier-x\" attribute

[\<slur\>](../../elements/slur/) --- \"bezier-y\" attribute

[\<slur\>](../../elements/slur/) --- \"bezier-x2\" attribute

[\<slur\>](../../elements/slur/) --- \"bezier-y2\" attribute

[\<smear\>](../../elements/smear/) --- \"default-x\" attribute

[\<smear\>](../../elements/smear/) --- \"default-y\" attribute

[\<smear\>](../../elements/smear/) --- \"relative-x\" attribute

[\<smear\>](../../elements/smear/) --- \"relative-y\" attribute

[\<snap-pizzicato\>](../../elements/snap-pizzicato/) --- \"default-x\"
attribute

[\<snap-pizzicato\>](../../elements/snap-pizzicato/) --- \"default-y\"
attribute

[\<snap-pizzicato\>](../../elements/snap-pizzicato/) --- \"relative-x\"
attribute

[\<snap-pizzicato\>](../../elements/snap-pizzicato/) --- \"relative-y\"
attribute

[\<soft-accent\>](../../elements/soft-accent/) --- \"default-x\"
attribute

[\<soft-accent\>](../../elements/soft-accent/) --- \"default-y\"
attribute

[\<soft-accent\>](../../elements/soft-accent/) --- \"relative-x\"
attribute

[\<soft-accent\>](../../elements/soft-accent/) --- \"relative-y\"
attribute

[\<spiccato\>](../../elements/spiccato/) --- \"default-x\" attribute

[\<spiccato\>](../../elements/spiccato/) --- \"default-y\" attribute

[\<spiccato\>](../../elements/spiccato/) --- \"relative-x\" attribute

[\<spiccato\>](../../elements/spiccato/) --- \"relative-y\" attribute

[\<staccatissimo\>](../../elements/staccatissimo/) --- \"default-x\"
attribute

[\<staccatissimo\>](../../elements/staccatissimo/) --- \"default-y\"
attribute

[\<staccatissimo\>](../../elements/staccatissimo/) --- \"relative-x\"
attribute

[\<staccatissimo\>](../../elements/staccatissimo/) --- \"relative-y\"
attribute

[\<staccato\>](../../elements/staccato/) --- \"default-x\" attribute

[\<staccato\>](../../elements/staccato/) --- \"default-y\" attribute

[\<staccato\>](../../elements/staccato/) --- \"relative-x\" attribute

[\<staccato\>](../../elements/staccato/) --- \"relative-y\" attribute

[\<staff-divide\>](../../elements/staff-divide/) --- \"default-x\"
attribute

[\<staff-divide\>](../../elements/staff-divide/) --- \"default-y\"
attribute

[\<staff-divide\>](../../elements/staff-divide/) --- \"relative-x\"
attribute

[\<staff-divide\>](../../elements/staff-divide/) --- \"relative-y\"
attribute

[\<stem\>](../../elements/stem/) --- \"default-x\" attribute

[\<stem\>](../../elements/stem/) --- \"default-y\" attribute

[\<stem\>](../../elements/stem/) --- \"relative-x\" attribute

[\<stem\>](../../elements/stem/) --- \"relative-y\" attribute

[\<stopped\>](../../elements/stopped/) --- \"default-x\" attribute

[\<stopped\>](../../elements/stopped/) --- \"default-y\" attribute

[\<stopped\>](../../elements/stopped/) --- \"relative-x\" attribute

[\<stopped\>](../../elements/stopped/) --- \"relative-y\" attribute

[\<stress\>](../../elements/stress/) --- \"default-x\" attribute

[\<stress\>](../../elements/stress/) --- \"default-y\" attribute

[\<stress\>](../../elements/stress/) --- \"relative-x\" attribute

[\<stress\>](../../elements/stress/) --- \"relative-y\" attribute

[\<string\>](../../elements/string/) --- \"default-x\" attribute

[\<string\>](../../elements/string/) --- \"default-y\" attribute

[\<string\>](../../elements/string/) --- \"relative-x\" attribute

[\<string\>](../../elements/string/) --- \"relative-y\" attribute

[\<string-mute\>](../../elements/string-mute/) --- \"default-x\"
attribute

[\<string-mute\>](../../elements/string-mute/) --- \"default-y\"
attribute

[\<string-mute\>](../../elements/string-mute/) --- \"relative-x\"
attribute

[\<string-mute\>](../../elements/string-mute/) --- \"relative-y\"
attribute

[\<strong-accent\>](../../elements/strong-accent/) --- \"default-x\"
attribute

[\<strong-accent\>](../../elements/strong-accent/) --- \"default-y\"
attribute

[\<strong-accent\>](../../elements/strong-accent/) --- \"relative-x\"
attribute

[\<strong-accent\>](../../elements/strong-accent/) --- \"relative-y\"
attribute

[\<suffix\>](../../elements/suffix/) --- \"default-x\" attribute

[\<suffix\>](../../elements/suffix/) --- \"default-y\" attribute

[\<suffix\>](../../elements/suffix/) --- \"relative-x\" attribute

[\<suffix\>](../../elements/suffix/) --- \"relative-y\" attribute

[\<symbol\>](../../elements/symbol/) --- \"default-x\" attribute

[\<symbol\>](../../elements/symbol/) --- \"default-y\" attribute

[\<symbol\>](../../elements/symbol/) --- \"relative-x\" attribute

[\<symbol\>](../../elements/symbol/) --- \"relative-y\" attribute

[\<tap\>](../../elements/tap/) --- \"default-x\" attribute

[\<tap\>](../../elements/tap/) --- \"default-y\" attribute

[\<tap\>](../../elements/tap/) --- \"relative-x\" attribute

[\<tap\>](../../elements/tap/) --- \"relative-y\" attribute

[\<tenuto\>](../../elements/tenuto/) --- \"default-x\" attribute

[\<tenuto\>](../../elements/tenuto/) --- \"default-y\" attribute

[\<tenuto\>](../../elements/tenuto/) --- \"relative-x\" attribute

[\<tenuto\>](../../elements/tenuto/) --- \"relative-y\" attribute

[\<thumb-position\>](../../elements/thumb-position/) --- \"default-x\"
attribute

[\<thumb-position\>](../../elements/thumb-position/) --- \"default-y\"
attribute

[\<thumb-position\>](../../elements/thumb-position/) --- \"relative-x\"
attribute

[\<thumb-position\>](../../elements/thumb-position/) --- \"relative-y\"
attribute

[\<tied\>](../../elements/tied/) --- \"default-x\" attribute

[\<tied\>](../../elements/tied/) --- \"default-y\" attribute

[\<tied\>](../../elements/tied/) --- \"relative-x\" attribute

[\<tied\>](../../elements/tied/) --- \"relative-y\" attribute

[\<tied\>](../../elements/tied/) --- \"dash-length\" attribute

[\<tied\>](../../elements/tied/) --- \"space-length\" attribute

[\<tied\>](../../elements/tied/) --- \"bezier-x\" attribute

[\<tied\>](../../elements/tied/) --- \"bezier-y\" attribute

[\<tied\>](../../elements/tied/) --- \"bezier-x2\" attribute

[\<tied\>](../../elements/tied/) --- \"bezier-y2\" attribute

[\<time\>](../../elements/time/) --- \"default-x\" attribute

[\<time\>](../../elements/time/) --- \"default-y\" attribute

[\<time\>](../../elements/time/) --- \"relative-x\" attribute

[\<time\>](../../elements/time/) --- \"relative-y\" attribute

[\<toe\>](../../elements/toe/) --- \"default-x\" attribute

[\<toe\>](../../elements/toe/) --- \"default-y\" attribute

[\<toe\>](../../elements/toe/) --- \"relative-x\" attribute

[\<toe\>](../../elements/toe/) --- \"relative-y\" attribute

[\<tremolo\>](../../elements/tremolo/) --- \"default-x\" attribute

[\<tremolo\>](../../elements/tremolo/) --- \"default-y\" attribute

[\<tremolo\>](../../elements/tremolo/) --- \"relative-x\" attribute

[\<tremolo\>](../../elements/tremolo/) --- \"relative-y\" attribute

[\<trill-mark\>](../../elements/trill-mark/) --- \"default-x\" attribute

[\<trill-mark\>](../../elements/trill-mark/) --- \"default-y\" attribute

[\<trill-mark\>](../../elements/trill-mark/) --- \"relative-x\"
attribute

[\<trill-mark\>](../../elements/trill-mark/) --- \"relative-y\"
attribute

[\<triple-tongue\>](../../elements/triple-tongue/) --- \"default-x\"
attribute

[\<triple-tongue\>](../../elements/triple-tongue/) --- \"default-y\"
attribute

[\<triple-tongue\>](../../elements/triple-tongue/) --- \"relative-x\"
attribute

[\<triple-tongue\>](../../elements/triple-tongue/) --- \"relative-y\"
attribute

[\<tuplet\>](../../elements/tuplet/) --- \"default-x\" attribute

[\<tuplet\>](../../elements/tuplet/) --- \"default-y\" attribute

[\<tuplet\>](../../elements/tuplet/) --- \"relative-x\" attribute

[\<tuplet\>](../../elements/tuplet/) --- \"relative-y\" attribute

[\<turn\>](../../elements/turn/) --- \"default-x\" attribute

[\<turn\>](../../elements/turn/) --- \"default-y\" attribute

[\<turn\>](../../elements/turn/) --- \"relative-x\" attribute

[\<turn\>](../../elements/turn/) --- \"relative-y\" attribute

[\<unstress\>](../../elements/unstress/) --- \"default-x\" attribute

[\<unstress\>](../../elements/unstress/) --- \"default-y\" attribute

[\<unstress\>](../../elements/unstress/) --- \"relative-x\" attribute

[\<unstress\>](../../elements/unstress/) --- \"relative-y\" attribute

[\<up-bow\>](../../elements/up-bow/) --- \"default-x\" attribute

[\<up-bow\>](../../elements/up-bow/) --- \"default-y\" attribute

[\<up-bow\>](../../elements/up-bow/) --- \"relative-x\" attribute

[\<up-bow\>](../../elements/up-bow/) --- \"relative-y\" attribute

[\<vertical-turn\>](../../elements/vertical-turn/) --- \"default-x\"
attribute

[\<vertical-turn\>](../../elements/vertical-turn/) --- \"default-y\"
attribute

[\<vertical-turn\>](../../elements/vertical-turn/) --- \"relative-x\"
attribute

[\<vertical-turn\>](../../elements/vertical-turn/) --- \"relative-y\"
attribute

[\<wavy-line\>](../../elements/wavy-line/) --- \"default-x\" attribute

[\<wavy-line\>](../../elements/wavy-line/) --- \"default-y\" attribute

[\<wavy-line\>](../../elements/wavy-line/) --- \"relative-x\" attribute

[\<wavy-line\>](../../elements/wavy-line/) --- \"relative-y\" attribute

[\<wedge\>](../../elements/wedge/) --- \"dash-length\" attribute

[\<wedge\>](../../elements/wedge/) --- \"space-length\" attribute

[\<wedge\>](../../elements/wedge/) --- \"default-x\" attribute

[\<wedge\>](../../elements/wedge/) --- \"default-y\" attribute

[\<wedge\>](../../elements/wedge/) --- \"relative-x\" attribute

[\<wedge\>](../../elements/wedge/) --- \"relative-y\" attribute

[\<wedge\>](../../elements/wedge/) --- \"spread\" attribute

[\<with-bar\>](../../elements/with-bar/) --- \"default-x\" attribute

[\<with-bar\>](../../elements/with-bar/) --- \"default-y\" attribute

[\<with-bar\>](../../elements/with-bar/) --- \"relative-x\" attribute

[\<with-bar\>](../../elements/with-bar/) --- \"relative-y\" attribute

[\<words\>](../../elements/words/) --- \"default-x\" attribute

[\<words\>](../../elements/words/) --- \"default-y\" attribute

[\<words\>](../../elements/words/) --- \"relative-x\" attribute

[\<words\>](../../elements/words/) --- \"relative-y\" attribute
