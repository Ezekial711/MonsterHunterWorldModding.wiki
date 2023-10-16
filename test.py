import os
import re
import requests
import base64

# Define a function to download and embed images as base64
def download_and_embed_images(markdown_text, output_dir):
    # Create the output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Use regular expressions to find image links in the Markdown
    image_links = re.findall(r'!\[(.*?)\]\((.*?)\)', markdown_text)

    for alt_text, image_url in image_links:
        # Get the image file name from the URL
        image_filename = os.path.basename(image_url)
        # Set the output file path
        output_path = os.path.join(output_dir, image_filename)

        # Download the image from the URL
        response = requests.get(image_url)
        if response.status_code == 200:
            with open(output_path, 'wb') as image_file:
                image_file.write(response.content)

            # Encode the image as base64
            with open(output_path, 'rb') as image_file:
                image_data = base64.b64encode(image_file.read()).decode('utf-8')

            # Replace the image link with base64 data in the Markdown text
            markdown_text = markdown_text.replace(f'![{alt_text}]({image_url})', f'![{alt_text}](data:image/png;base64,{image_data})')

    return markdown_text

# Process Markdown files in a directory
input_dir = 'markdown_files'
output_dir = 'output_images'

if not os.path.exists(input_dir):
    print(f"Directory '{input_dir}' does not exist.")
    exit()

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

for filename in os.listdir(input_dir):
    if filename.endswith('.md'):
        with open(os.path.join(input_dir, filename), 'r', encoding='utf-8') as file:
            markdown_text = file.read()

        file_name_no_ext, _ = os.path.splitext(filename)
        sub_output_dir = os.path.join(output_dir, file_name_no_ext)

        updated_markdown_text = download_and_embed_images(markdown_text, sub_output_dir)

        # Create a subdirectory for the Markdown file if it doesn't exist
        if not os.path.exists(sub_output_dir):
            os.makedirs(sub_output_dir)

        # Write the updated content back to the file
        with open(os.path.join(sub_output_dir, filename), 'w', encoding='utf-8') as file:
            file.write(updated_markdown_text)

        print(f"Images downloaded and embedded in Markdown file '{filename}'.")
