exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); space(arr, 0); sun(arr, -40, 380, 60, .7); rock(arr, rot(.45, .5, .3), 540, 1000, 520, light=(-.8, -.35, -.5), gain=1.6)
finish(arr, [(110, "FROM ANOTHER", 230, WHITE), (360, "STAR", 300, AMBER), (1330, "IT SPED UP", 210, RED)], "EP 050 · 'OUMUAMUA · VISUAL RECREATION", "thumb_ep050_9x16.jpg")
