import os
import verovio

# verovio.enableLog(verovio.LOG_OFF)

def test_musicxml_pipeline():
    # 1. Load the minimal, valid MusicXML from file
    with open("minimal_xml_example.xml", "r", encoding="utf-8") as f:
        minimal_xml = f.read()

    # 2. Set up paths based on your project structure
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)  # Ensure directory exists
    xml_path = os.path.join(output_dir, "test.xml")
    svg_path = os.path.join(output_dir, "test.svg")

    # 3. Write the XML to disk
    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(minimal_xml)
    print(f"Generated: {xml_path}")

    # 4. Render to SVG using Verovio
    tk = verovio.toolkit()
    tk.loadFile(xml_path)

    # --- A4 Paper Configuration ---
    tk.setOptions({
        "pageMarginLeft": 500,  # Increase this value to push names left
        "landscape": True,
        "scale": 1000
    })
    # ------------------------------

    # Render the first page (page 1) to an SVG string
    svg_string = tk.renderToSVG(1)

    svg_string = svg_string.replace('<svg ', '<svg style="background-color: white;" ')

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_string)
    print(f"Rendered: {svg_path}")


if __name__ == "__main__":
    test_musicxml_pipeline()