exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); deep(arr, 0.3); siph(arr, 540, 1000, 500, 0.5, tilt=.5)
finish(arr, [(110, "45 METRES", 250, AMBER), (390, "NOT ONE ANIMAL", 160, WHITE), (1460, "FILMED IN THE DEEP SEA", 110, CYAN)], "EP 054 · GIANT SIPHONOPHORE · VISUAL RECREATION", "thumb_ep054_9x16.jpg")
