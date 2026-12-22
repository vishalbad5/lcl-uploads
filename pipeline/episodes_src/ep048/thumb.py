exec(open('render.py').read().split('def frame')[0]); exec(open('../thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); water(arr, 0, (30, 124, 156), (1, 12, 22), 1.3); whale(arr, 0, V3(0, 0, 0), -52, ((.28, -.60, -.10), (.035, 0, .01), 1500, 16), roll=8, fog=.35, sun=2.0, phase=.6); front(arr, 0)
finish(arr, [(90, "NEVER SEEN", 330, AMBER), (1470, "HEARD FOR 12 YEARS", 200, WHITE)], "EP 048 · 52 HERTZ · VISUAL RECREATION", "thumb_ep048_9x16.jpg")
