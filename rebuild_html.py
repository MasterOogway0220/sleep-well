
import os
import re

source_path = r'e:\claude\source_code.html'
index_path = r'e:\claude\index.html'
style_path = r'e:\claude\style.css'

with open(source_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Extract Preloader CSS and append to style.css
preloader_style_match = re.search(r'\.preloader-master\s*\{[^}]+\}', content)
if preloader_style_match:
    preloader_css = preloader_style_match.group(0)
    
    # Check if already in style.css to avoid duplication (simple check)
    with open(style_path, 'r', encoding='utf-8') as f:
        style_content = f.read()
    
    if '.preloader-master' not in style_content:
        with open(style_path, 'a', encoding='utf-8') as f:
            f.write('\n' + preloader_css + '\n')
            print("Appended preloader CSS to style.css")

# 2. Process HTML
# Add link to style.css in head
head_end = content.find('</head>')
if head_end != -1:
    new_content = content[:head_end] + '<link rel="stylesheet" href="style.css">\n' + content[head_end:]
else:
    new_content = content # Should not happen

# Remove the big style block
# It starts with <div class="style w-embed"><style> and ends with </style></div>
# We need to match the specific block.
# We'll regex it to be safe, searching for the w-embed class.
new_content = re.sub(r'<div class="style w-embed"><style>.*?</style></div>', '', new_content, flags=re.DOTALL)

# Remove the preloader style block
# <div class="preloader-master__code w-embed"><style> ... </style></div>
new_content = re.sub(r'<div class="preloader-master__code w-embed"><style>.*?</style></div>', '<div class="preloader-master__code w-embed"></div>', new_content, flags=re.DOTALL)

# Remove inline scripts that were moved to script.js
# 1. document.querySelector('.preloader-master').remove() ...
new_content = re.sub(r'<script>\s*document\.querySelector\(\'\.preloader-master\'\)\.remove\(\).*?</script>', '', new_content, flags=re.DOTALL)

# 2. function initBunnyPlayer() ...
new_content = re.sub(r'<script>\s*function initBunnyPlayer\(\).*?</script>', '', new_content, flags=re.DOTALL)

# Add script.js link before body end
body_end = new_content.rfind('</body>')
if body_end != -1:
    new_content = new_content[:body_end] + '<script src="script.js"></script>\n' + new_content[body_end:]

with open(index_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Successfully reconstructed index.html")
