from moviepy import ImageClip
c = ImageClip("static/images/scene_0.jpg")
print("Size is:", c.size)
from moviepy.video.fx import Crop
c2 = c.with_effects([Crop(x1=0, y1=0, x2=c.size[0] - c.size[0]%2, y2=c.size[1] - c.size[1]%2)])
print("New size is:", c2.size)
