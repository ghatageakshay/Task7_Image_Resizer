import os
from PIL import Image

input_folder="before_img"
output_folder="after_img"

new_width=800
new_height=800

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png','.jpg','.jpeg','.webp')):
        img_path=os.path.join(input_folder,filename)
        img=Image.open(img_path)

        img=img.resize((new_width,new_height))

        save_path=os.path.join(output_folder,filename)
        img.save(save_path)

        print(f"processed -> {filename}")
print("All Images resized successfully!")