#!/usr/bin/env python3

import cv2
from ultralytics import YOLO
import pandas as pd
import numpy as np
from tqdm import tqdm


def resize_frame(frame, scale_percent):
    width = int(frame.shape[1] * scale_percent / 100)
    height = int(frame.shape[0] * scale_percent / 100)
    dim = (width, height)
    resized = cv2.resize(frame, dim, interpolation=cv2.INTER_AREA)
    return resized


def filter_tracks(centers, patience):
    filter_dict = {}
    for k, i in centers.items():
        d_frames = i.items()
        filter_dict[k] = dict(list(d_frames)[-patience:])
    return filter_dict


def update_tracking(centers_old, obj_center, thr_centers, lastKey, frame, frame_max):
    is_new = 0
    lastpos = [(k, list(center.keys())[-1], list(center.values())[-1]) for k, center in centers_old.items()]
    lastpos = [(i[0], i[2]) for i in lastpos if abs(i[1] - frame) <= frame_max]
    previous_pos = [(k, obj_center) for k, centers in lastpos if (np.linalg.norm(np.array(centers) - np.array(obj_center)) < thr_centers)]
    if previous_pos:
        id_obj = previous_pos[0][0]
        centers_old[id_obj][frame] = obj_center
    else:
        if lastKey:
            last = lastKey.split('D')[1]
            id_obj = 'ID' + str(int(last) + 1)
        else:
            id_obj = 'ID0'
        is_new = 1
        centers_old[id_obj] = {frame: obj_center}
        lastKey = list(centers_old.keys())[-1]
    return centers_old, id_obj, is_new, lastKey


def check_line_crossing(track_history, line_coords, track_id, crossed_objects):
    if track_id in crossed_objects:
        return None
    
    if len(track_history) < 2:
        return None
    
    positions = list(track_history.values())
    prev_pos = positions[-2]
    curr_pos = positions[-1]
    
    (x1, y1), (x2, y2) = line_coords
    
    def side_of_line(point, line_start, line_end):
        return ((line_end[0] - line_start[0]) * (point[1] - line_start[1]) - 
                (line_end[1] - line_start[1]) * (point[0] - line_start[0]))
    
    prev_side = side_of_line(prev_pos, (x1, y1), (x2, y2))
    curr_side = side_of_line(curr_pos, (x1, y1), (x2, y2))
    
    if prev_side * curr_side < 0:
        crossed_objects.add(track_id)
        direction = "ENTRY" if prev_side > 0 else "EXIT"
        return direction
    
    return None


def detect_line_crossing(video_path, output_path, line_coords, progress_callback=None):
    verbose = False
    scale_percent = 100
    conf_level = 0.25
    thr_centers = 30
    frame_max = 10
    patience = 100
    
    video = cv2.VideoCapture(video_path)
    class_IDS = [0]
    centers_old = {}
    obj_id = 0
    end = []
    frames_list = []
    count_p = 0
    lastKey = ''
    
    crossed_objects = set()
    entry_count = 0
    exit_count = 0
    
    print(f'[INFO] - Verbose during Prediction: {verbose}')

    height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
    width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    fps = video.get(cv2.CAP_PROP_FPS)
    print('[INFO] - Original Dim: ', (width, height, fps))

    if scale_percent != 100:
        print('[INFO] - Scaling change may cause errors in pixels lines ')
        width = int(width * scale_percent / 100)
        height = int(height * scale_percent / 100)
        print('[INFO] - Dim Scaled: ', (width, height))

    VIDEO_CODEC = "MP4V"

    output_video = cv2.VideoWriter(output_path,
                                   cv2.VideoWriter_fourcc(*VIDEO_CODEC),
                                   fps, (width, height))
    
    model = YOLO('yolov8x.pt')
    dict_classes = model.model.names
    
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
    
    for i in tqdm(range(total_frames)):
        isFrame, frame = video.read()
        if not isFrame:
            break

        if verbose:
            print('Dimension Scaled(frame): ', (frame.shape[1], frame.shape[0]))

        y_hat = model.predict(frame, conf=conf_level, classes=class_IDS, device='cpu', verbose=False)

        boxes = y_hat[0].boxes.xyxy.cpu().numpy()
        conf = y_hat[0].boxes.conf.cpu().numpy()
        classes = y_hat[0].boxes.cls.cpu().numpy()

        positions_frame = pd.DataFrame(np.concatenate([boxes, conf.reshape(-1, 1), classes.reshape(-1, 1)], axis=1),
                                       columns=['xmin', 'ymin', 'xmax', 'ymax', 'conf', 'class'])

        labels = [dict_classes[i] for i in classes]

        for ix, row in enumerate(positions_frame.iterrows()):
            xmin, ymin, xmax, ymax, confidence, category, = row[1].astype('int')
            center_x, center_y = int(((xmax + xmin)) / 2), int((ymax + ymin) / 2)

            centers_old, id_obj, is_new, lastKey = update_tracking(centers_old, (center_x, center_y), thr_centers,
                                                                   lastKey, i, frame_max)

            direction = check_line_crossing(centers_old[id_obj], line_coords, id_obj, crossed_objects)
            
            if direction == "ENTRY":
                entry_count += 1
                box_color = (0, 255, 0)
            elif direction == "EXIT":
                exit_count += 1
                box_color = (0, 0, 255)
            else:
                box_color = (255, 255, 0)

            cv2.rectangle(frame, (xmin, ymin), (xmax, ymax), box_color, 2)
            
            for center_x, center_y in centers_old[id_obj].values():
                cv2.circle(frame, (center_x, center_y), 5, box_color, -1)

            cv2.putText(img=frame, text=id_obj + ':' + str(np.round(conf[ix], 2)),
                        org=(xmin, ymin - 10), fontFace=cv2.FONT_HERSHEY_TRIPLEX, fontScale=0.8, color=box_color,
                        thickness=1)

        cv2.line(frame, line_coords[0], line_coords[1], (0, 0, 255), 4)
        cv2.arrowedLine(frame, line_coords[0], line_coords[1], (255, 0, 0), 4, tipLength=0.03)
        
        cv2.putText(img=frame, text=f'ENTRIES: {entry_count}',
                    org=(30, 50), fontFace=cv2.FONT_HERSHEY_SIMPLEX,
                    fontScale=1.2, color=(0, 255, 0), thickness=3)
        cv2.putText(img=frame, text=f'EXITS: {exit_count}',
                    org=(30, 100), fontFace=cv2.FONT_HERSHEY_SIMPLEX,
                    fontScale=1.2, color=(0, 0, 255), thickness=3)
        cv2.putText(img=frame, text=f'NET: {entry_count - exit_count}',
                    org=(30, 150), fontFace=cv2.FONT_HERSHEY_SIMPLEX,
                    fontScale=1.2, color=(255, 255, 255), thickness=3)

        centers_old = filter_tracks(centers_old, patience)

        frames_list.append(frame)
        output_video.write(frame)
        
        if progress_callback:
            progress_callback(i + 1, total_frames)

    output_video.release()
    video.release()

    print(f"\nNumber of ENTRIES: {entry_count}")
    print(f"Number of EXITS: {exit_count}")
    print(f"NET COUNT: {entry_count - exit_count}")
    print(f"Annotated video saved at {output_path}")
    
    return {
        'entries': entry_count,
        'exits': exit_count,
        'net': entry_count - exit_count
    }


