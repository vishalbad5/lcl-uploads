exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); water(arr, 0.3); barreleye(arr, 600, 980, 470, 0.3, .05, glow=.9, nost=0)
finish(arr, [(110, "SEE-THROUGH", 230, WHITE), (360, "HEAD", 260, AMBER), (1430, "FILMED 600 M DOWN", 140, RED)], "EP 052 · BARRELEYE FISH · VISUAL RECREATION", "thumb_ep052_9x16.jpg")
