[MusicXML 4.1 Draft](../../../) \> [MusicXML reference](../../) \>
[Elements](../) \> right-divider

# The \<right-divider\> element

Parent element: [\<system-dividers\>](../system-dividers/)

The \<right-divider\> element indicates the presence or absence of a
system divider (also known as a system separation mark) displayed on the
right side of the page.

The default vertical position is half the \<system-distance\> value from
the top of the system that is below the divider. The default horizontal
position is the right system margin.

## Content

Always empty.

## Attributes

+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| Name            | Type                                                     | Required?       | Description               |
+=================+==========================================================+=================+===========================+
| color           | [color](../../data-types/color/)                         | No              | Indicates the color of an |
|                 |                                                          |                 | element.                  |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| default-x       | [tenths](../../data-types/tenths/)                       | No              | Changes the computation   |
|                 |                                                          |                 | of the default horizontal |
|                 |                                                          |                 | position. The origin is   |
|                 |                                                          |                 | changed relative to the   |
|                 |                                                          |                 | left-hand side of the     |
|                 |                                                          |                 | note or the musical       |
|                 |                                                          |                 | position within the bar.  |
|                 |                                                          |                 | Positive x is right and   |
|                 |                                                          |                 | negative x is left.\      |
|                 |                                                          |                 | \                         |
|                 |                                                          |                 | This attribute provides   |
|                 |                                                          |                 | higher-resolution         |
|                 |                                                          |                 | positioning data than the |
|                 |                                                          |                 | \<offset\> element.       |
|                 |                                                          |                 | Applications reading a    |
|                 |                                                          |                 | MusicXML file that can    |
|                 |                                                          |                 | understand both features  |
|                 |                                                          |                 | should generally rely on  |
|                 |                                                          |                 | this attribute for its    |
|                 |                                                          |                 | greater accuracy.         |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| default-y       | [tenths](../../data-types/tenths/)                       | No              | Changes the computation   |
|                 |                                                          |                 | of the default vertical   |
|                 |                                                          |                 | position. The origin is   |
|                 |                                                          |                 | changed relative to the   |
|                 |                                                          |                 | top line of the staff.    |
|                 |                                                          |                 | Positive y is up and      |
|                 |                                                          |                 | negative y is down.\      |
|                 |                                                          |                 | \                         |
|                 |                                                          |                 | This attribute provides   |
|                 |                                                          |                 | higher-resolution         |
|                 |                                                          |                 | positioning data than the |
|                 |                                                          |                 | placement attribute.      |
|                 |                                                          |                 | Applications reading a    |
|                 |                                                          |                 | MusicXML file that can    |
|                 |                                                          |                 | understand both           |
|                 |                                                          |                 | attributes should         |
|                 |                                                          |                 | generally rely on this    |
|                 |                                                          |                 | attribute for its greater |
|                 |                                                          |                 | accuracy.                 |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| font-family     | [font-family](../../data-types/font-family/)             | No              | A comma-separated list of |
|                 |                                                          |                 | font names.               |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| font-size       | [font-size](../../data-types/font-size/)                 | No              | One of the CSS sizes or a |
|                 |                                                          |                 | numeric point size.       |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| font-style      | [font-style](../../data-types/font-style/)               | No              | Normal or italic style.   |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| font-weight     | [font-weight](../../data-types/font-weight/)             | No              | Normal or bold weight.    |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| halign          | [left-center-right](../../data-types/left-center-right/) | No              | In cases where text       |
|                 |                                                          |                 | extends over more than    |
|                 |                                                          |                 | one line, horizontal      |
|                 |                                                          |                 | alignment and justify     |
|                 |                                                          |                 | values can be different.  |
|                 |                                                          |                 | The most typical case is  |
|                 |                                                          |                 | for credits, such as:\    |
|                 |                                                          |                 | \                         |
|                 |                                                          |                 |                           |
|                 |                                                          |                 |     Words and music by    |
|                 |                                                          |                 |       Pat Songwriter      |
|                 |                                                          |                 |                           |
|                 |                                                          |                 | \                         |
|                 |                                                          |                 | Typically this type of    |
|                 |                                                          |                 | credit is aligned to the  |
|                 |                                                          |                 | right, so that the        |
|                 |                                                          |                 | position information      |
|                 |                                                          |                 | refers to the right-most  |
|                 |                                                          |                 | part of the text. But in  |
|                 |                                                          |                 | this example, the text is |
|                 |                                                          |                 | center-justified, not     |
|                 |                                                          |                 | right-justified.\         |
|                 |                                                          |                 | \                         |
|                 |                                                          |                 | The halign attribute is   |
|                 |                                                          |                 | used in these situations. |
|                 |                                                          |                 | If it is not present, its |
|                 |                                                          |                 | value is the same as for  |
|                 |                                                          |                 | the justify attribute.    |
|                 |                                                          |                 | For elements where a      |
|                 |                                                          |                 | justify attribute is not  |
|                 |                                                          |                 | allowed, the default is   |
|                 |                                                          |                 | implementation-dependent. |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| print-object    | [yes-no](../../data-types/yes-no/)                       | No              | Specifies whether or not  |
|                 |                                                          |                 | to print an object. It is |
|                 |                                                          |                 | yes if not specified.     |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| relative-x      | [tenths](../../data-types/tenths/)                       | No              | Changes the horizontal    |
|                 |                                                          |                 | position relative to the  |
|                 |                                                          |                 | default position, either  |
|                 |                                                          |                 | as computed by the        |
|                 |                                                          |                 | individual program, or as |
|                 |                                                          |                 | overridden by the         |
|                 |                                                          |                 | default-x attribute.      |
|                 |                                                          |                 | Positive x is right and   |
|                 |                                                          |                 | negative x is left. It    |
|                 |                                                          |                 | should be interpreted in  |
|                 |                                                          |                 | the context of the        |
|                 |                                                          |                 | \<offset\> element or     |
|                 |                                                          |                 | directive attribute if    |
|                 |                                                          |                 | those are present.        |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| relative-y      | [tenths](../../data-types/tenths/)                       | No              | Changes the vertical      |
|                 |                                                          |                 | position relative to the  |
|                 |                                                          |                 | default position, either  |
|                 |                                                          |                 | as computed by the        |
|                 |                                                          |                 | individual program, or as |
|                 |                                                          |                 | overridden by the         |
|                 |                                                          |                 | default-y attribute.      |
|                 |                                                          |                 | Positive y is up and      |
|                 |                                                          |                 | negative y is down. It    |
|                 |                                                          |                 | should be interpreted in  |
|                 |                                                          |                 | the context of the        |
|                 |                                                          |                 | placement attribute if    |
|                 |                                                          |                 | that is present.          |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+
| valign          | [valign](../../data-types/valign/)                       | No              | Indicates vertical        |
|                 |                                                          |                 | alignment to the top,     |
|                 |                                                          |                 | middle, bottom, or        |
|                 |                                                          |                 | baseline of the text. The |
|                 |                                                          |                 | default is                |
|                 |                                                          |                 | implementation-dependent. |
+-----------------+----------------------------------------------------------+-----------------+---------------------------+

## Examples

This element is used in the following examples:

[\<system-dividers\>](../../examples/system-dividers-element/)
