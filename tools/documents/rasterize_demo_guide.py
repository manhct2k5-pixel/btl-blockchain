from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[2]/'artifacts/huong_dan_demo/qa'
for path in sorted(root.glob('page-*.emf'),key=lambda p:int(p.stem.split('-')[-1])):
    im=Image.open(path)
    im.load(dpi=144)
    im.save(path.with_suffix('.png'))
    print(path.stem,im.size)
