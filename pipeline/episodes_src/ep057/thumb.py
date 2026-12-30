exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); space(arr, 0.3); limb(arr, 0.3, 2350, 1400); obj(arr, 540, 930, 2.3, 1.2, (170, 25, 25), .9)
finish(arr, [(140, "NASA PHOTO", 230, AMBER), (1180, "13,000 YEARS?", 160, RED), (1470, "BLACK KNIGHT", 140, WHITE)], "EP 057 · BLACK KNIGHT SATELLITE · VISUAL RECREATION", "thumb_ep057_9x16.jpg")
