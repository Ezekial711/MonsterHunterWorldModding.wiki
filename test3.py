import os
import re

# Define a function to update image links
def update_image_links(markdown_text, github_repository_url, markdown_filename):
    # Use regular expressions to find image references in the Markdown
    image_links = re.finditer(r'!\[Image (\d+)\]\(image_\1\.png\)', markdown_text)

    for match in image_links:
        image_number = match.group(1)
        original_link = match.group(0)
        updated_link = f'[![Image {image_number}]({github_repository_url}/{markdown_filename}/image_{image_number}.png?raw=true)]'
        markdown_text = markdown_text.replace(original_link, updated_link)

    return markdown_text

# Specify the GitHub repository URL and directory containing Markdown files
github_repository_url = 'https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master'
markdown_directory = 'markdown_files'

if not os.path.exists(markdown_directory):
    print(f"Directory '{markdown_directory}' does not exist.")
    exit()

# Iterate through Markdown files
for filename in os.listdir(markdown_directory):
    if filename.endswith('.md'):
        with open(os.path.join(markdown_directory, filename), 'r', encoding='utf-8') as file:
            markdown_text = file.read()

        # Get the name of the Markdown file (without the extension)
        markdown_filename = os.path.splitext(filename)[0]

        updated_markdown_text = update_image_links(markdown_text, github_repository_url, markdown_filename)

        # Write the updated content back to the original file
        with open(os.path.join(markdown_directory, filename), 'w', encoding='utf-8') as file:
            file.write(updated_markdown_text)

        print(f"Image links updated in '{filename}'.")
