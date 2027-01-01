# XML(DELFOR) Splitter (Python)

> Written as a task during my internship. It was never used in production, and the repository contains no customer data.

This Python script efficiently parses a single, potentially large, DELFOR (Delivery Forecast) XML file and splits it into multiple distinct XML files based on the unique **Schedule Number (`SCHEDULE_NO`)** found in the article lines.

Unlike manual string manipulation, this script uses the standard `xml.etree.ElementTree` library for reliable and structured XML processing.

-----

## Features

  * **Robust Parsing:** Uses `ElementTree` for reliable parsing, safely handling complex XML structures and escaping.
  * **Intelligent Splitting:** Iterates over each `<ARTICLE_LINE>` and collects only the corresponding `<SCHEDULE_LINE>` (Demand Lines) based on a matching `SCHEDULE_NO`.
  * **Header Preservation:** Automatically extracts and duplicates common header data (like `VENDOR_NO`, `MESSAGE_ID`, etc.) into every generated output file.
  * **Formatted Output:** Includes an `indent` function to ensure the generated XML files are clean, human-readable, and properly formatted with indentation.
  * **Directory Management:** Automatically creates an output directory (`split_xmls`) to keep the resulting files organized.

-----

## Prerequisites

  * **Python 3:** The script requires Python 3.
  * **Input File:** An XML file following the expected DELFOR structure.

## How to Run the Script

### 1\. File Setup

1.  Save the Python code as a file named `split.py`.

2.  Ensure your input file (`delforoutput.xml`) is correctly referenced in the `input_file` variable's path:

    ```python
    input_file = "Documents/delforoutput.xml"
    ```

    *(Note: This path is relative to where you execute the script.)*

### 2\. Execution

Run the script from your terminal:

```bash
python3 split.py
```

### 3\. Output

The script will create a new folder named **`split_xmls`** in the same directory where you ran the script. Inside this folder, you will find the generated files named after their schedule number:

```
split_xmls/
├── schedule_123456.xml
├── schedule_789012.xml
└── ...
```

-----

## Script Logic Breakdown

1.  **Read and Parse:** The script reads the entire XML file into an `ElementTree` object.
2.  **Extract Common Data:** It searches for and stores common header tags (e.g., `SUPP_SCHED_TYPE`, `VENDOR_NO`) from the main schedule block.
3.  **Identify All Demand Lines:** All `<SCHEDULE_LINE>` elements (Demand Lines) from the source file are collected once.
4.  **Iterate and Filter:**
      * The script loops through every `<ARTICLE_LINE>`.
      * For each article's `SCHEDULE_NO`, it creates a brand new XML structure.
      * It then iterates through the *entire* collected list of Demand Lines, filtering and appending only those where the `SCHEDULE_NO` matches the current Article Line's `SCHEDULE_NO`.
5.  **Write Output:** The newly constructed, self-contained XML tree is written to a unique file, properly encoded and indented.
