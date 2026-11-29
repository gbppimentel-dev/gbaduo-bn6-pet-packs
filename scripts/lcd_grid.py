"""Original procedural LCD mask for the native companion renderer.

Black alpha lines multiply the composed UI by 0.9 (Classic) or 0.95 (Soft),
matching the built-in LCD Grid's seam-brightness model. No game pixels,
shader source, or screenshot are copied into this asset.
"""
from PIL import Image
TILE_SIZE=192
CELL_SIZE=3
MODES={'classic':26,'soft':13}
def build_lcd_assets(target):
    for name,alpha in MODES.items():
        im=Image.new('RGBA',(TILE_SIZE,TILE_SIZE),(0,0,0,0))
        im.putdata([(0,0,0,alpha if x % CELL_SIZE == 0 or y % CELL_SIZE == 0 else 0)
                    for y in range(TILE_SIZE) for x in range(TILE_SIZE)])
        im.save(target/f'lcd-grid-{name}.png',optimize=True)
