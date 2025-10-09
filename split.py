import xml.etree.ElementTree as ET
import os

def indent(elem, level=0):
    i = "\n" + level*"  "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "  "
        for child in elem:
            indent(child, level+1)
        if not child.tail or not child.tail.strip():
            child.tail = i
    if level and (not elem.tail or not elem.tail.strip()):
        elem.tail = i

input_file = "Documents/delforoutput.xml" 
tree = ET.parse(input_file)
root = tree.getroot()

schedule_el = root.find(".//SCHEDULE")
if schedule_el is None:
    raise ValueError("SCHEDULE bulunamadı!")

common_tags = ["SUPP_SCHED_TYPE", "MESSAGE_ID", "VALID_FROM", "VALID_UNTIL", "SHIP_FROM", "VENDOR_NO"]

common_data = {}
for tag in common_tags:
    el = schedule_el.find(tag)
    if el is not None:
        common_data[tag] = el.text

article_lines = schedule_el.findall(".//ARTICLE_LINE")
demand_lines = schedule_el.findall(".//SCHEDULE_LINE")

output_dir = "split_xmls"
os.makedirs(output_dir, exist_ok=True)

for article in article_lines:
    schedule_no = article.find("SCHEDULE_NO").text
    new_root = ET.Element("SCHEDULES")
    new_schedules = ET.SubElement(new_root, "SCHEDULES")
    new_schedule = ET.SubElement(new_schedules, "SCHEDULE")
    
    for tag, text in common_data.items():
        ET.SubElement(new_schedule, tag).text = text
    
    new_article_lines = ET.SubElement(new_schedule, "ARTICLE_LINES")
    new_article_lines.append(article)
    
    new_demand_lines = ET.SubElement(new_schedule, "DEMAND_LINES")
    for demand in demand_lines:
        if demand.find("SCHEDULE_NO").text == schedule_no:
            new_demand_lines.append(demand)

    indent(new_root)
    
    output_file = os.path.join(output_dir, f"schedule_{schedule_no}.xml")
    tree_to_write = ET.ElementTree(new_root)
    tree_to_write.write(output_file, encoding="utf-8", xml_declaration=True)
    print(f"XML oluşturuldu: {output_file}")
