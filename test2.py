import os
import re
import base64
from PIL import Image
from io import BytesIO

# Define a function to extract and replace base64 images with links
def extract_and_replace_base64_images(markdown_text, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Use regular expressions to find base64-encoded images in the Markdown
    base64_images = re.findall(r'!\[\]\(data:image/([a-zA-Z]+);base64,([^)]+)\)', markdown_text)

    for i, (image_type, image_data) in enumerate(base64_images, start=1):
        # Create a PIL Image from base64 data
        image = Image.open(BytesIO(base64.b64decode(image_data)))

        # Save the image to the output directory with a unique name
        image_filename = f"image_{i}.{image_type}"
        image_path = os.path.join(output_dir, image_filename)
        image.save(image_path)

        print(f"Image {i} saved as '{image_filename}' in '{output_dir}'.")

        # Replace the base64-encoded image with a link to the extracted image
        new_image_link = f'![Image {i}]({image_filename})'
        markdown_text = re.sub(r'!\[\]\(data:image/([a-zA-Z]+);base64,([^)]+)\)', new_image_link, markdown_text, count=1)

    return markdown_text

# Iterate through Markdown files in a directory
input_dir = 'markdown_files'

if not os.path.exists(input_dir):
    print(f"Directory '{input_dir}' does not exist.")
    exit()

for filename in os.listdir(input_dir):
    if filename.endswith('.md'):
        with open(os.path.join(input_dir, filename), 'r', encoding='utf-8') as file:
            markdown_text = file.read()

        file_name_no_ext, _ = os.path.splitext(filename)
        output_dir = os.path.join('extracted_images', file_name_no_ext)

        updated_markdown_text = extract_and_replace_base64_images(markdown_text, output_dir)

        # Write the updated content back to the original file
        with open(os.path.join(input_dir, filename), 'w', encoding='utf-8') as file:
            file.write(updated_markdown_text)

        print(f"Base64 images replaced with links in '{filename}'.")
