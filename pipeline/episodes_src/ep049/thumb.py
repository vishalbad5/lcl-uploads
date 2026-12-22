exec(open('render.py').read().split('def frame')[0]); exec(open('../thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); cam = camera(.90, 80, 0, (0, 0, .965), 0, cy=1000); saturn(arr, cam, 0, BLUE, gain=1.5); hexline(arr, cam, 0)
finish(arr, [(90, "6 SIDES?", 330, AMBER), (1470, "2 EARTHS WIDE", 200, WHITE)], "EP 049 · SATURN · VISUAL RECREATION", "thumb_ep049_9x16.jpg")
