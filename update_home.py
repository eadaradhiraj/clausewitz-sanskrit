import os
import re

def natural_sort_key(s):
    """Sorts strings containing numbers in human order (1, 2, 10 instead of 1, 10, 2)"""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def generate_home():
    chapter_dir = "on-war"
    home_file = "home.html"
    
    # 1. Find all HTML files in on-war/
    if not os.path.exists(chapter_dir):
        print(f"Error: Directory '{chapter_dir}' not found.")
        return

    files = [f for f in os.listdir(chapter_dir) if f.endswith('.html')]
    files.sort(key=natural_sort_key)

    chapter_links = []

    # 2. Extract Titles from <h1> tags
    for filename in files:
        path = os.path.join(chapter_dir, filename)
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Find content between <h1> and </h1>
            match = re.search(r'<h1>(.*?)</h1>', content, re.IGNORECASE | re.DOTALL)
            title = match.group(1).strip() if match else filename
            
            # Create the list item
            link = f'            <li><a href="{chapter_dir}/{filename}">{title}</a></li>'
            chapter_links.append(link)

    # 3. Prepare the new home.html content
    links_html = "\n".join(chapter_links)
    
    new_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>On War - Clausewitz (Sanskrit-English)</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div style="max-width: 800px; margin: 50px auto; padding: 20px; background: white; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
        <h1>On War <br><small>Clausewitz (संस्कृत-आङ्ग्लभाषा)</small></h1>
        <hr>
        <h3>Table of Contents</h3>
        <ul class="chapter-list">
{links_html}
        </ul>
    </div>
</body>
</html>"""

    # 4. Write to home.html
    with open(home_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"Successfully updated {home_file} with {len(chapter_links)} chapters.")

if __name__ == "__main__":
    generate_home()