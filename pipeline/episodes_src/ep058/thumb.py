exec(open('render.py').read().split('def frame')[0]); exec(open('../lcl-uploads/pipeline/shared3d/thumb_common.py').read())
arr = np.zeros((H, W, 3), np.float32); deep(arr, 0.3); floor(arr, 0.3, 980, 540, 1080, 700, 0); orb(arr, 540, 820, 300, 0.3)
finish(arr, [(170, "PURPLE ORB", 250, (205, 150, 255)), (1260, "IT UNFOLDED", 160, RED), (1470, "FILMED OFF CALIFORNIA", 100, CYAN)], "EP 058 · THE PURPLE ORB · VISUAL RECREATION", "thumb_ep058_9x16.jpg")
