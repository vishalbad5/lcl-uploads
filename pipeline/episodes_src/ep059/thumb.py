exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); space(arr, 0.3); sun(arr, 960, 200, 10, .8); rock(arr, face(0.3), 540, 880, 520, gain=1.4)
finish(arr, [(120, "RED SNOWMAN", 230, AMBER), (1330, "6.5 BILLION KM", 170, WHITE), (1530, "PHOTOGRAPHED", 120, CYAN)], "EP 059 · ARROKOTH · VISUAL RECREATION", "thumb_ep059_9x16.jpg")
