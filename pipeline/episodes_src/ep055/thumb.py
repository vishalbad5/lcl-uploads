exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); water(arr, 0.3); floor(arr, 1420, 6, lamp=1.3); octo(arr, 540, 1150, 400, 0.3)
finish(arr, [(110, "A GHOST", 260, WHITE), (400, "4 KM DOWN", 170, AMBER), (1500, "FILMED BY NOAA", 110, CYAN)], "EP 055 · GHOST OCTOPUS · VISUAL RECREATION", "thumb_ep055_9x16.jpg")
