import json
import re
import pandas as pd

CUSTOM_FIELD_MAP = {
    "Contributor": 'dc.contributor.others',
    "Editor": 'dc.contributor.editor',
    "Granting Institution": 'dc.contributor.affiliation',
    "Thesis Advisor": 'dc.contributor.advisor',
    "Language" : 'dc.language.iso'
}

def create_dspace_json_list(source_data_list):
    
    all_dspace_metadata = []
    
    for item in source_data_list:
        
        mapped_data = {}

        files_name, file_size = [], []
        for f in item.get('files', []):
            if f.get('name'):
                files_name.append(f['name'])
                file_size.append(str(f.get('size')))
        mapped_data['filename'] = '; '.join(files_name)
        mapped_data['dc.format.extent'] = '; '.join(file_size)

        mapped_data['dc.title'] = item.get('title', '')
        mapped_data['dc.description.abstract'] = re.sub(r'<p[^>]*>', '', item.get('description', '')).replace('</p>', '').replace('\n', ' ')
        mapped_data['dc.date.created'] = item.get('created_date', '')
        mapped_data['dc.type'] = item.get('defined_type_name', '')
        mapped_data['dc.identifier.doi'] = item.get('doi', '')
        mapped_data['dc.rights'] = item.get('license', {}).get('name', '')
        mapped_data['dc.rights.uri'] = item.get('license', {}).get('url', '')

        authors = [a.get('full_name') for a in item.get('authors', []) if a.get('full_name')]
        mapped_data['dc.contributor.author'] = '; '.join(authors)

        tags = item.get('tags', [])
        mapped_data['dc.subject'] = '; '.join(tags)

        references = item.get('references', [])
        mapped_data['dc.relation.references'] = '; '.join(references)
        
        for cf in item.get("custom_fields", []):
            name = cf.get('name')
            value = cf.get('value')
            
            if name in ["Degree", "Program"]:
                mapped_data[f'dc.description.{name.lower()}'] = value[0] if value and isinstance(value, list) else ''

            if name in ['Language'] and value == 'eng':
                mapped_data['dc.language.iso'] = 'English'

            if name in ['Granting Institution'] and value == 'Ryerson University':
                mapped_data['dc.contributor.affiliation'] = 'Toronto Metropolitian University'
            
            elif name in CUSTOM_FIELD_MAP:
                dspace_key = CUSTOM_FIELD_MAP[name]
                if isinstance(value, list):
                     mapped_data[dspace_key] = '; '.join(value)
                else:
                    mapped_data[dspace_key] = value
        all_dspace_metadata.append(mapped_data)
    
    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(all_dspace_metadata, f, indent=4, ensure_ascii=False)

    return all_dspace_metadata

with open(r"../Data Extraction/article_details.json", "r") as f:
    source_data = json.load(f)

dspace_output = create_dspace_json_list(source_data)
df = pd.DataFrame(dspace_output)

df.to_csv('output.csv', index=False)