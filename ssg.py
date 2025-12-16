import json
import os
import shutil

# Configuration
BUILD_DIR = 'build'
DATA_FILE = 'mugs.json'
CSS_FILE = 'template.css'

# HTML Templates
INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MAVTAAS</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <div class="header-left">
            <h1>$ MAVTAAS</h1>
            <div class="subtitle">// Mugs And Various Topological Artifact Appreciation Society</div>
            <div class="mug-count">> {count} artifact{plural} in collection</div>
        </div>
    </header>
    
    <div class="mug-grid">
        {grid_items}
    </div>
</body>
</html>
"""

GRID_ITEM_TEMPLATE = """
<a href="mug_{id}.html" class="mug-card">
    <img src="{thumbnail}" alt="{name}" class="mug-thumbnail">
    <div class="mug-name">{name}</div>
    <div class="mug-description">{description}</div>
    <div class="mug-id">[ID: {id}]</div>
</a>
"""

DETAIL_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} - MAVTAAS</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <a href="index.html" class="back-link">< BACK TO COLLECTION</a>
    
    <div class="detail-container">
        <div class="detail-header">
            <div class="detail-title">{name}</div>
            <div class="detail-description">{description}</div>
            <div class="mug-id">[ID: {id}]</div>
        </div>
        
        <div class="image-list">
            {images}
        </div>
    </div>
</body>
</html>
"""

IMAGE_TEMPLATE = """<img src="{url}" alt="{name} detail" class="detail-img">"""

def generate_site():
    print("Starting generation...")
    
    # 1. Setup Build Directory
    if not os.path.exists(BUILD_DIR):
        print(f"Creating {BUILD_DIR} directory...")
        os.makedirs(BUILD_DIR)
    
    # 2. Load Data
    print(f"Loading data from {DATA_FILE}...")
    with open(DATA_FILE, 'r') as f:
        mugs = json.load(f)
    
    # 3. Handle CSS
    print(f"Copying CSS from {CSS_FILE}...")
    if os.path.exists(CSS_FILE):
        shutil.copy(CSS_FILE, os.path.join(BUILD_DIR, 'style.css'))
    else:
        print(f"Warning: {CSS_FILE} not found!")
    
    # 4. Generate Index Page
    print("Generating index.html...")
    grid_items = []
    for mug in mugs:
        item = GRID_ITEM_TEMPLATE.format(
            id=mug['id'],
            name=mug['name'],
            description=mug['description'],
            thumbnail=mug.get('thumbnail', '')
        )
        grid_items.append(item)
    
    plural = 's' if len(mugs) != 1 else ''
    index_html = INDEX_TEMPLATE.format(
        count=len(mugs),
        plural=plural,
        grid_items='\n'.join(grid_items)
    )
    
    with open(os.path.join(BUILD_DIR, 'index.html'), 'w') as f:
        f.write(index_html)
    
    # 5. Generate Detail Pages
    print("Generating detail pages...")
    for mug in mugs:
        images_html = []
        for url in mug['images']:
             images_html.append(IMAGE_TEMPLATE.format(url=url, name=mug['name']))
             
        detail_html = DETAIL_TEMPLATE.format(
            id=mug['id'],
            name=mug['name'],
            description=mug['description'],
            images='\n'.join(images_html)
        )
        
        filename = f"mug_{mug['id']}.html"
        with open(os.path.join(BUILD_DIR, filename), 'w') as f:
            f.write(detail_html)
            
    print(f"Build complete! Site generated in '{BUILD_DIR}/'")

if __name__ == "__main__":
    generate_site()
