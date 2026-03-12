from PIL import Image
import os

def blend_black_bg(input_path, output_path):
    print(f"Processing {input_path}...")
    img = Image.open(input_path).convert("RGBA")
    width, height = img.size
    pixels = img.load()

    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            
            # Use the max color channel as the alpha value (luminosity approximation).
            # This makes pure black fully transparent and bright colors fully opaque.
            # We also boost the color slightly to avoid gray banding when alpha is low.
            luminance = max(r, g, b)
            
            if luminance == 0:
                pixels[x, y] = (0, 0, 0, 0)
            else:
                # Un-multiply the RGB values based on luminance so they glow brightly
                r = min(255, int(r * 255 / luminance))
                g = min(255, int(g * 255 / luminance))
                b = min(255, int(b * 255 / luminance))
                pixels[x, y] = (r, g, b, luminance)

    img.save(output_path, "PNG")
    print(f"Saved to {output_path}.")

blend_black_bg("public/hero_glass.png", "public/hero_glass.png")
blend_black_bg("public/accent_glass.png", "public/accent_glass.png")
print("Done!")
