exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); deep(arr, 0.3); ground(arr, 0.3, 760, 540, 1.0, "road", (540, 1350, 800))
finish(arr, [(140, "YELLOW BRICK", 220, AMBER), (370, "ROAD", 260, AMBER), (1330, "1 KM UNDER", 170, WHITE), (1530, "THE PACIFIC", 130, CYAN)], "EP 060 · FILMED 2022 · VISUAL RECREATION", "thumb_ep060_9x16.jpg")
