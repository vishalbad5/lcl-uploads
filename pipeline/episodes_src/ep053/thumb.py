exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); water(arr, 0.3); angler(arr, 520, 1020, 420, 0.3, -.05, mouth=.5)
finish(arr, [(110, "IT GLOWS", 250, CYAN), (390, "IN TOTAL DARK", 170, WHITE), (1460, "FOUND AT THE SURFACE", 120, AMBER)], "EP 053 · BLACK SEADEVIL · VISUAL RECREATION", "thumb_ep053_9x16.jpg")
