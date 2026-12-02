import json

# Load the TopoJSON file
with open('PAK-TopoJSON/PAK_adm3.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Extract all district names
districts = []
for geometry in data['objects']['adm3']['geometries']:
    district_name = geometry['properties']['NAME_3']
    if district_name and district_name not in districts:
        districts.append(district_name)

# Sort and print
districts.sort()
print("Districts in Map Data:")
print("=" * 50)
for i, district in enumerate(districts, 1):
    print(f"{i}. {district}")

print(f"\nTotal: {len(districts)} districts")