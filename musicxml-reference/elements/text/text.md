[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> text

# The \<text\> element

Parent element: [\<lyric\>](../lyric/)

The \<text\> element represents a syllable or portion of a syllable for
lyric text underlay. A hyphen in the element content should only be used
for an actual hyphenated word.

## Content

[string](../../data-types/xsd-string/)

## Attributes

  Name             Type                                                     Required?   Description
  ---------------- -------------------------------------------------------- ----------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  color            [color](../../data-types/color/)                         No          Indicates the color of an element.
  dir              [text-direction](../../data-types/text-direction/)       No          The text-direction attribute is used to adjust and override the Unicode bidirectional text algorithm, similar to the Directionality data category in the [W3C Internationalization Tag Set recommendation](https://www.w3.org/TR/2007/REC-its-20070403/#directionality). The default value is ltr. This attribute is typically used by applications that store text in left-to-right visual order rather than logical order. Such applications can use the lro value to better communicate with other applications that more fully support bidirectional text.
  font-family      [font-family](../../data-types/font-family/)             No          A comma-separated list of font names.
  font-size        [font-size](../../data-types/font-size/)                 No          One of the CSS sizes or a numeric point size.
  font-style       [font-style](../../data-types/font-style/)               No          Normal or italic style.
  font-weight      [font-weight](../../data-types/font-weight/)             No          Normal or bold weight.
  letter-spacing   [number-or-normal](../../data-types/number-or-normal/)   No          Specifies text tracking. Values are either normal, which allows flexibility of letter-spacing for purposes of text justification. or a number representing the number of ems to add between each letter. The number may be negative in order to subtract space. The value is normal if not specified.
  line-through     [number-of-lines](../../data-types/number-of-lines/)     No          Number of lines to use when striking through text.
  overline         [number-of-lines](../../data-types/number-of-lines/)     No          Number of lines to use when overlining text.
  rotation         [rotation-degrees](../../data-types/rotation-degrees/)   No          Used to rotate text around the alignment point specified by the halign and valign attributes. Positive values are clockwise rotations, while negative values are counter-clockwise rotations.
  underline        [number-of-lines](../../data-types/number-of-lines/)     No          Number of lines to use when underlining text.
  xml:lang         [xml:lang](../../data-types/xml-lang/)                   No          Specifies the language used in the element content.

## Examples

This element is used in the following examples:

[\<assess\> and \<player\>](../../examples/assess-and-player-elements/),
[\<elision\>](../../examples/elision-element/),
[\<end-line\>](../../examples/end-line-element/),
[\<end-paragraph\>](../../examples/end-paragraph-element/), [\<extend\>
(Lyric)](../../examples/extend-element-lyric/),
[\<ipa\>](../../examples/ipa-element/),
[\<lyric\>](../../examples/lyric-element/),
[\<syllabic\>](../../examples/syllabic-element/), [Tutorial: Après un
rêve](../../examples/tutorial-apres-un-reve/)
