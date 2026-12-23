exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); water(arr, 0.3); creature(arr, 560, 960, 470, 0.3, -.12, glow=.35)
finish(arr, [(110, "HEADLESS", 250, WHITE), (390, "CHICKEN MONSTER", 170, AMBER), (1430, "FILMED 3 KM DOWN", 150, RED)], "EP 051 · ANTARCTIC DEEP SEA · VISUAL RECREATION", "thumb_ep051_9x16.jpg")
