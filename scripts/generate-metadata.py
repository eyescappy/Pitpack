import csv, json, os
os.makedirs('metadata', exist_ok=True)
with open('pit-pack-opensea-metadata.csv', newline='') as f:
    for row in csv.DictReader(f):
        i = row['tokenID']
        meta = {
            'name': row['name'],
            'description': row['description'],
            'image': f'https://eyescappy.github.io/Pitpack/nft/{i}.png',
            'attributes': [
                {'trait_type': 'Background', 'value': row['attributes[Background]']},
                {'trait_type': 'Silhouette', 'value': row['attributes[Silhouette]']},
            ],
        }
        with open(f'metadata/{i}.json', 'w') as out:
            json.dump(meta, out, indent=2)
print('metadata done')
