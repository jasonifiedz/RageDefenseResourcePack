"""Select RageMines gear only for Defense's bound wave items."""
from pathlib import Path
import json

assets = Path(__file__).resolve().parent / 'assets/minecraft'

def model(name):
    path = assets / 'models' / (name + '.json')
    texture = json.loads(path.read_bytes())['textures']['layer0'].removeprefix('minecraft:')
    if not (assets / 'textures' / (texture + '.png')).is_file():
        raise ValueError('Missing gear texture ' + texture)
    return {'type': 'minecraft:model', 'model': 'minecraft:' + name}

def bow(name):
    base = 'bows/' + name + '_bow'
    return {
        'type': 'minecraft:condition', 'property': 'minecraft:using_item',
        'on_false': model(base),
        'on_true': {
            'type': 'minecraft:range_dispatch', 'property': 'minecraft:use_duration',
            'fallback': model(base + '_pulling_0'),
            'entries': [
                {'threshold': 12, 'model': model(base + '_pulling_1')},
                {'threshold': 20, 'model': model(base + '_pulling_2')}
            ]
        }
    }

def select(item, variants):
    path = assets / 'items' / (item + '.json')
    fallback = json.loads(path.read_bytes())['model']
    if fallback['type'] == 'minecraft:select':
        fallback = fallback['fallback']
    data = {'model': {
        'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'index': 0,
        'cases': [{'when': key, 'model': value} for key, value in variants.items()],
        'fallback': fallback
    }}
    path.write_text(json.dumps(data, indent=2) + '\n')

def generate():
    select('diamond_sword', {'rd_overworld': model('swords/overworld_sword')})
    select('bow', {'rd_overworld': bow('overworld'), 'rd_cave': bow('cave')})

if __name__ == '__main__':
    generate()
