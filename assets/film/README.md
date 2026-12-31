# The film

`film.html` holds the scenes and words. `render(t)` draws the frame at `t` seconds.

To rebuild after an edit (needs Playwright, NumPy and ffmpeg), run from this folder:

```bash
node render.js && python3 beat.py && ffmpeg -y -framerate 30 -i frames/%04d.jpg -i beat.wav -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -shortest ../skills.mp4
```

All names and numbers in the film are made up.
