import base64, csv, json, os
os.makedirs('nft', exist_ok=True)
os.makedirs('metadata', exist_ok=True)
rows = {}
with open('pit-pack-opensea-metadata.csv', newline='') as f:
    for row in csv.DictReader(f):
        rows[row['tokenID']] = row
for name in sorted(os.listdir('b64')):
    if not name.endswith('.png.b64'):
        continue
    token_id = name[:-8]
    with open(f'b64/{name}') as f:
        data = base64.b64decode(f.read().strip())
    with open(f'nft/{token_id}.png', 'wb') as f:
        f.write(data)
    row = rows.get(token_id, {})
    meta = {
        'name': row.get('name') or f'PIT PACK #{token_id}',
        'description': row.get('description') or '3,333 pixel pitbulls. ONE PACK. ONE CHAIN.',
        'image': f'nft/{token_id}.png',
        'attributes': [
            {'trait_type': k.replace('attributes[', '').rstrip(']'), 'value': v}
            for k, v in row.items() if k.startswith('attributes[') and v
        ],
    }
    with open(f'metadata/{token_id}.json', 'w') as f:
        json.dump(meta, f, indent=2)
print('done')
