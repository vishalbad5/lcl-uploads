exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); deep(arr, 0.3); beam(arr, 540, -200, math.pi / 2, .25); jelly(arr, 540, 640, 1.45, 0.6, 1, 1500)
finish(arr, [(150, "10 METRES", 260, AMBER), (1150, "NOT TENTACLES", 150, RED), (1460, "FILMED 990 M DOWN", 110, CYAN)], "EP 056 · GIANT PHANTOM JELLY · VISUAL RECREATION", "thumb_ep056_9x16.jpg")
