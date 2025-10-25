from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os

def resize_image(input_path, output_path, width, height, maintain_aspect=False):
    img = Image.open(input_path)
    
    if maintain_aspect:
        img.thumbnail((width, height), Image.Resampling.LANCZOS)
    else:
        img = img.resize((width, height), Image.Resampling.LANCZOS)
    
    img.save(output_path)
    print(f"✅ Resized to {width}x{height}: {output_path}")
    return output_path

def crop_image(input_path, output_path, left, top, right, bottom):
    img = Image.open(input_path)
    img_cropped = img.crop((left, top, right, bottom))
    img_cropped.save(output_path)
    print(f"✅ Cropped: {output_path}")
    return output_path

def add_text_to_image(
    image_path,
    text,
    output_path,
    position=(50, 50),
    font_size=40,
    color=(255, 255, 255),
    font_path=None,
    outline_color=(0, 0, 0),
    outline_width=2
):
    img = Image.open(image_path)
    draw = ImageDraw.Draw(img)
    
    try:
        if font_path and os.path.exists(font_path):
            font = ImageFont.truetype(font_path, font_size)
        else:
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    if outline_width > 0:
        for adj_x in range(-outline_width, outline_width+1):
            for adj_y in range(-outline_width, outline_width+1):
                draw.text((position[0]+adj_x, position[1]+adj_y), text, 
                         fill=outline_color, font=font)
    
    draw.text(position, text, fill=color, font=font)
    img.save(output_path)
    print(f"✅ Added text: {output_path}")
    return output_path

def create_grid(image_paths, output_path, cols=2, padding=10, bg_color=(255, 255, 255)):
    images = [Image.open(path) for path in image_paths]
    
    w, h = images[0].size
    rows = (len(images) + cols - 1) // cols
    
    grid_w = cols * w + (cols + 1) * padding
    grid_h = rows * h + (rows + 1) * padding
    
    grid = Image.new('RGB', (grid_w, grid_h), color=bg_color)
    
    for idx, img in enumerate(images):
        row = idx // cols
        col = idx % cols
        x = col * w + (col + 1) * padding
        y = row * h + (row + 1) * padding
        grid.paste(img, (x, y))
    
    grid.save(output_path)
    print(f"✅ Created grid ({rows}x{cols}): {output_path}")
    return output_path

def apply_filter(input_path, output_path, filter_type='SHARPEN'):
    img = Image.open(input_path)
    
    filters = {
        'BLUR': ImageFilter.BLUR,
        'SHARPEN': ImageFilter.SHARPEN,
        'SMOOTH': ImageFilter.SMOOTH,
        'EDGE_ENHANCE': ImageFilter.EDGE_ENHANCE,
        'DETAIL': ImageFilter.DETAIL,
        'CONTOUR': ImageFilter.CONTOUR
    }
    
    if filter_type in filters:
        img_filtered = img.filter(filters[filter_type])
        img_filtered.save(output_path)
        print(f"✅ Applied filter {filter_type}: {output_path}")
        return output_path
    else:
        print(f"❌ Unknown filter: {filter_type}")
        return None

def adjust_brightness(input_path, output_path, factor=1.5):
    img = Image.open(input_path)
    enhancer = ImageEnhance.Brightness(img)
    img_enhanced = enhancer.enhance(factor)
    img_enhanced.save(output_path)
    print(f"✅ Adjusted brightness ({factor}x): {output_path}")
    return output_path

def adjust_contrast(input_path, output_path, factor=1.5):
    img = Image.open(input_path)
    enhancer = ImageEnhance.Contrast(img)
    img_enhanced = enhancer.enhance(factor)
    img_enhanced.save(output_path)
    print(f"✅ Adjusted contrast ({factor}x): {output_path}")
    return output_path

def adjust_saturation(input_path, output_path, factor=1.5):
    img = Image.open(input_path)
    enhancer = ImageEnhance.Color(img)
    img_enhanced = enhancer.enhance(factor)
    img_enhanced.save(output_path)
    print(f"✅ Adjusted saturation ({factor}x): {output_path}")
    return output_path

def convert_to_pdf(image_paths, output_pdf):
    images = [Image.open(path).convert('RGB') for path in image_paths]
    images[0].save(output_pdf, save_all=True, append_images=images[1:])
    print(f"✅ Created PDF with {len(images)} pages: {output_pdf}")
    return output_pdf

def create_thumbnail(input_path, output_path, size=(256, 256)):
    img = Image.open(input_path)
    img.thumbnail(size, Image.Resampling.LANCZOS)
    img.save(output_path)
    print(f"✅ Created thumbnail: {output_path}")
    return output_path

def rotate_image(input_path, output_path, degrees):
    img = Image.open(input_path)
    img_rotated = img.rotate(degrees, expand=True)
    img_rotated.save(output_path)
    print(f"✅ Rotated {degrees}°: {output_path}")
    return output_path

def flip_image(input_path, output_path, direction='horizontal'):
    img = Image.open(input_path)
    
    if direction == 'horizontal':
        img_flipped = img.transpose(Image.FLIP_LEFT_RIGHT)
    elif direction == 'vertical':
        img_flipped = img.transpose(Image.FLIP_TOP_BOTTOM)
    else:
        print(f"❌ Unknown direction: {direction}")
        return None
    
    img_flipped.save(output_path)
    print(f"✅ Flipped {direction}: {output_path}")
    return output_path

if __name__ == "__main__":
    print("Image Utilities - Ready to use!")
    print("\nAvailable functions:")
    functions = [
        "resize_image", "crop_image", "add_text_to_image",
        "create_grid", "apply_filter", "adjust_brightness",
        "adjust_contrast", "adjust_saturation", "convert_to_pdf",
        "create_thumbnail", "rotate_image", "flip_image"
    ]
    for func in functions:
        print(f"  - {func}")

