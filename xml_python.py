import xml.etree.ElementTree as ET

xml_data = """
<user>
    <id>1</id>
    <first_name>John</first_name>
    <last_name>Seena</last_name>
    <email>John_Seena@gmail.com</email>
</user>
"""
root = ET.fromstring(xml_data)
print(root.find('id').text)
print(root.find('first_name').text)
print(root.find('last_name').text)