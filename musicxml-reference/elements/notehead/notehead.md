[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> notehead

# The \<notehead\> element

Parent element: [\<note\>](../note/)

The \<notehead\> element indicates shapes other than the open and closed
ovals associated with note durations.

The smufl attribute can be used to specify a particular notehead,
allowing application interoperability without requiring every Standard
Music Font Layout (SMuFL) glyph to have a MusicXML element equivalent.
This attribute can be used either with the other value, or to refine a
specific notehead value such as cluster.

Noteheads in the SMuFL [Note name
noteheads](https://www.w3.org/2021/03/smufl14/tables/note-name-noteheads.html)
and [Note name noteheads
supplement](https://www.w3.org/2021/03/smufl14/tables/note-name-noteheads-supplement.html)
ranges (U+E150--U+E1AF and U+EEE0--U+EEFF) should not use the smufl
attribute or the other value, but instead use the \<notehead-text\>
element.

## Content

[notehead-value](../../data-types/notehead-value/)

## Attributes

  Name          Type                                                     Required?   Description
  ------------- -------------------------------------------------------- ----------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  color         [color](../../data-types/color/)                         No          Indicates the color of an element.
  filled        [yes-no](../../data-types/yes-no/)                       No          Changes the appearance of enclosed shapes from the default of hollow for half notes and longer, and filled otherwise.
  font-family   [font-family](../../data-types/font-family/)             No          A comma-separated list of font names.
  font-size     [font-size](../../data-types/font-size/)                 No          One of the CSS sizes or a numeric point size.
  font-style    [font-style](../../data-types/font-style/)               No          Normal or italic style.
  font-weight   [font-weight](../../data-types/font-weight/)             No          Normal or bold weight.
  parentheses   [yes-no](../../data-types/yes-no/)                       No          If yes, the notehead is parenthesized. It is no if not specified.
  smufl         [smufl-glyph-name](../../data-types/smufl-glyph-name/)   No          Indicates a particular Standard Music Font Layout (SMuFL) character using its canonical glyph name. Sometimes this is a formatting choice, and sometimes this is a refinement of the semantic meaning of an element.

## Examples

This element is used in the following examples:

[\<artificial\>](../../examples/artificial-element/),
[\<with-bar\>](../../examples/with-bar-element/), [Tutorial:
Percussion](../../examples/tutorial-percussion/)
