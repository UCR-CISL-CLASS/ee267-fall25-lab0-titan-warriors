# import carla
# import math
# import random
# import time
# import queue
# import numpy as np
# import cv2

# client = carla.Client('localhost', 2000)
# world  = client.get_world()
# bp_lib = world.get_blueprint_library()

# # Get the map spawn points
# spawn_points = world.get_map().get_spawn_points()

# # spawn vehicle
# vehicle_bp =bp_lib.find('vehicle.lincoln.mkz_2020')
# vehicle = world.try_spawn_actor(vehicle_bp, random.choice(spawn_points))

# # spawn camera
# camera_bp = bp_lib.find('sensor.camera.rgb')
# camera_init_trans = carla.Transform(carla.Location(z=2))
# camera = world.spawn_actor(camera_bp, camera_init_trans, attach_to=vehicle)
# vehicle.set_autopilot(True)

# # Set up the simulator in synchronous mode
# settings = world.get_settings()
# settings.synchronous_mode = True # Enables synchronous mode
# settings.fixed_delta_seconds = 0.05
# world.apply_settings(settings)

# # Create a queue to store and retrieve the sensor data
# image_queue = queue.Queue()
# camera.listen(image_queue.put)


# def build_projection_matrix(w, h, fov, is_behind_camera=False):
#     focal = w / (2.0 * np.tan(fov * np.pi / 360.0))
#     K = np.identity(3)

#     if is_behind_camera:
#         K[0, 0] = K[1, 1] = -focal
#     else:
#         K[0, 0] = K[1, 1] = focal

#     K[0, 2] = w / 2.0
#     K[1, 2] = h / 2.0
#     return K

# def get_image_point(loc, K, w2c):
#         # Calculate 2D projection of 3D coordinate

#         # Format the input coordinate (loc is a carla.Position object)
#         point = np.array([loc.x, loc.y, loc.z, 1])
#         # transform to camera coordinates
#         point_camera = np.dot(w2c, point)

#         # New we must change from UE4's coordinate system to an "standard"
#         # (x, y ,z) -> (y, -z, x)
#         # and we remove the fourth componebonent also
#         point_camera = [point_camera[1], -point_camera[2], point_camera[0]]

#         # now project 3D->2D using the camera matrix
#         point_img = np.dot(K, point_camera)
#         # normalize
#         point_img[0] /= point_img[2]
#         point_img[1] /= point_img[2]

#         return point_img[0:2]

# # Get the world to camera matrix
# world_2_camera = np.array(camera.get_transform().get_inverse_matrix())

# # Get the attributes from the camera
# image_w = camera_bp.get_attribute("image_size_x").as_int()
# image_h = camera_bp.get_attribute("image_size_y").as_int()
# fov = camera_bp.get_attribute("fov").as_float()

# # Calculate the camera projection matrix to project from 3D -> 2D
# K = build_projection_matrix(image_w, image_h, fov)
# K_b = build_projection_matrix(image_w, image_h, fov, is_behind_camera=True)


# bb = vehicle.bounding_box
# verts = bb.get_world_vertices(vehicle.get_transform())


# # Retrieve all bounding boxes for traffic lights within the level
# bounding_box_set = world.get_level_bbs(carla.CityObjectLabel.TrafficLight)

# # Filter the list to extract bounding boxes within a 50m radius
# nearby_bboxes = []
# for bbox in bounding_box_set:
#     if bbox.location.distance(vehicle.get_transform().location) < 50:
#         nearby_bboxes.append(bbox)


# # Set up the set of bounding boxes from the level
# # We filter for traffic lights and traffic signs
# bounding_box_set = world.get_level_bbs(carla.CityObjectLabel.TrafficLight)
# bounding_box_set.extend(world.get_level_bbs(carla.CityObjectLabel.TrafficSigns))

# # Remember the edge pairs
# edges = [[0,1], [1,3], [3,2], [2,0], [0,4], [4,5], [5,1], [5,7], [7,6], [6,4], [6,2], [7,3]]


# # Retrieve the first image
# world.tick()
# image = image_queue.get()

# # Reshape the raw data into an RGB array
# img = np.reshape(np.copy(image.raw_data), (image.height, image.width, 4)) 

# # Display the image in an OpenCV display window
# cv2.namedWindow('ImageWindowName', cv2.WINDOW_AUTOSIZE)
# cv2.imshow('ImageWindowName',img)
# cv2.waitKey(1)

# while True:
#     # Retrieve and reshape the image
#     world.tick()
#     image = image_queue.get()

#     img = np.reshape(np.copy(image.raw_data), (image.height, image.width, 4))

#     # Get the camera matrix 
#     world_2_camera = np.array(camera.get_transform().get_inverse_matrix())

#     for bb in bounding_box_set:

#         # Filter for distance from ego vehicle
#         if bb.location.distance(vehicle.get_transform().location) < 50:

#             # Calculate the dot product between the forward vector
#             # of the vehicle and the vector between the vehicle
#             # and the bounding box. We threshold this dot product
#             # to limit to drawing bounding boxes IN FRONT OF THE CAMERA
#             forward_vec = vehicle.get_transform().get_forward_vector()
#             ray = bb.location - vehicle.get_transform().location

#             if forward_vec.dot(ray) > 0:
#                 # Cycle through the vertices
#                 verts = [v for v in bb.get_world_vertices(carla.Transform())]
#                 for edge in edges:
#                     # Join the vertices into edges
#                     p1 = get_image_point(verts[edge[0]], K, world_2_camera)
#                     p2 = get_image_point(verts[edge[1]],  K, world_2_camera)
#                     # Draw the edges into the camera output
#                     cv2.line(img, (int(p1[0]),int(p1[1])), (int(p2[0]),int(p2[1])), (0,0,255, 255), 1)

#     # Now draw the image into the OpenCV display window
#     cv2.imshow('ImageWindowName',img)
#     # Break the loop if the user presses the Q key
#     if cv2.waitKey(1) == ord('q'):
#         break

# # Close the OpenCV display window when the game loop stops
# cv2.destroyAllWindows()



# #add some other vehicles to our simulation
# for i in range(50):
#     vehicle_bp = random.choice(bp_lib.filter('vehicle'))
#     npc = world.try_spawn_actor(vehicle_bp, random.choice(spawn_points))
#     if npc:
#         npc.set_autopilot(True)


# # Retrieve the first image
# world.tick()
# image = image_queue.get()

# # Reshape the raw data into an RGB array
# img = np.reshape(np.copy(image.raw_data), (image.height, image.width, 4)) 

# # Display the image in an OpenCV display window
# cv2.namedWindow('ImageWindowName', cv2.WINDOW_AUTOSIZE)
# cv2.imshow('ImageWindowName',img)
# cv2.waitKey(1)



# def point_in_canvas(pos, img_h, img_w):
#     """Return true if point is in canvas"""
#     if (pos[0] >= 0) and (pos[0] < img_w) and (pos[1] >= 0) and (pos[1] < img_h):
#         return True
#     return False

# while True:
#     # Retrieve and reshape the image
#     world.tick()
#     image = image_queue.get()

#     img = np.reshape(np.copy(image.raw_data), (image.height, image.width, 4))

#     # Get the camera matrix 
#     world_2_camera = np.array(camera.get_transform().get_inverse_matrix())


#     for npc in world.get_actors().filter('*vehicle*'):

#         # Filter out the ego vehicle
#         if npc.id != vehicle.id:

#             bb = npc.bounding_box
#             dist = npc.get_transform().location.distance(vehicle.get_transform().location)

#             # Filter for the vehicles within 50m
#             if dist < 50:

#             # Calculate the dot product between the forward vector
#             # of the vehicle and the vector between the vehicle
#             # and the other vehicle. We threshold this dot product
#             # to limit to drawing bounding boxes IN FRONT OF THE CAMERA
#                 forward_vec = vehicle.get_transform().get_forward_vector()
#                 ray = npc.get_transform().location - vehicle.get_transform().location

#                 if forward_vec.dot(ray) > 0:
#                     verts = [v for v in bb.get_world_vertices(npc.get_transform())]
#                     for edge in edges:
#                         p1 = get_image_point(verts[edge[0]], K, world_2_camera)
#                         p2 = get_image_point(verts[edge[1]],  K, world_2_camera)

#                         p1_in_canvas = point_in_canvas(p1, image_h, image_w)
#                         p2_in_canvas = point_in_canvas(p2, image_h, image_w)

#                         if not p1_in_canvas and not p2_in_canvas:
#                             continue

#                         ray0 = verts[edge[0]] - camera.get_transform().location
#                         ray1 = verts[edge[1]] - camera.get_transform().location
#                         cam_forward_vec = camera.get_transform().get_forward_vector()

#                         # One of the vertex is behind the camera
#                         if not (cam_forward_vec.dot(ray0) > 0):
#                             p1 = get_image_point(verts[edge[0]], K_b, world_2_camera)
#                         if not (cam_forward_vec.dot(ray1) > 0):
#                             p2 = get_image_point(verts[edge[1]], K_b, world_2_camera)

#                         cv2.line(img, (int(p1[0]),int(p1[1])), (int(p2[0]),int(p2[1])), (255,0,0, 255), 1)        

#     cv2.imshow('ImageWindowName',img)
#     if cv2.waitKey(1) == ord('q'):
#         break
# cv2.destroyAllWindows()



# while True:

#     # Retrieve and reshape the image
#     world.tick()
#     image = image_queue.get()

#     img = np.reshape(np.copy(image.raw_data), (image.height, image.width, 4))

#     # Get the camera matrix 
#     world_2_camera = np.array(camera.get_transform().get_inverse_matrix())

#     for npc in world.get_actors().filter('*vehicle*'):

#         # Filter out the ego vehicle
#         if npc.id != vehicle.id:

#             bb = npc.bounding_box
#             dist = npc.get_transform().location.distance(vehicle.get_transform().location)

#             # Filter for the vehicles within 50m
#             if dist < 50:

#             # Calculate the dot product between the forward vector
#             # of the vehicle and the vector between the vehicle
#             # and the other vehicle. We threshold this dot product
#             # to limit to drawing bounding boxes IN FRONT OF THE CAMERA
#                 forward_vec = vehicle.get_transform().get_forward_vector()
#                 ray = npc.get_transform().location - vehicle.get_transform().location

#                 if forward_vec.dot(ray) > 0:
#                     p1 = get_image_point(bb.location, K, world_2_camera) #http://host.robots.ox.ac.uk/pascal/VOC/
#                     verts = [v for v in bb.get_world_vertices(npc.get_transform())]
#                     x_max = -10000
#                     x_min = 10000
#                     y_max = -10000
#                     y_min = 10000

#                     for vert in verts:
#                         p = get_image_point(vert, K, world_2_camera)
#                         # Find the rightmost vertex
#                         if p[0] > x_max:
#                             x_max = p[0]
#                         # Find the leftmost vertex
#                         if p[0] < x_min:
#                             x_min = p[0]
#                         # Find the highest vertex
#                         if p[1] > y_max:
#                             y_max = p[1]
#                         # Find the lowest  vertex
#                         if p[1] < y_min:
#                             y_min = p[1]

#                     cv2.line(img, (int(x_min),int(y_min)), (int(x_max),int(y_min)), (0,0,255, 255), 1)
#                     cv2.line(img, (int(x_min),int(y_max)), (int(x_max),int(y_max)), (0,0,255, 255), 1)
#                     cv2.line(img, (int(x_min),int(y_min)), (int(x_min),int(y_max)), (0,0,255, 255), 1)
#                     cv2.line(img, (int(x_max),int(y_min)), (int(x_max),int(y_max)), (0,0,255, 255), 1)


#     cv2.imshow('ImageWindowName',img)
#     if cv2.waitKey(1) == ord('q'):
#         break
# cv2.destroyAllWindows()


# from pascal_voc_writer import Writer

# while True:
#     # Retrieve the image
#     world.tick()
#     image = image_queue.get()

#     # Get the camera matrix 
#     world_2_camera = np.array(camera.get_transform().get_inverse_matrix())

#     frame_path = 'output/%06d' % image.frame

#     # Save the image
#     image.save_to_disk(frame_path + '.png')

#     # Initialize the exporter
#     writer = Writer(frame_path + '.png', image_w, image_h)

#     for npc in world.get_actors().filter('*vehicle*'):
#         if npc.id != vehicle.id:
#             bb = npc.bounding_box
#             dist = npc.get_transform().location.distance(vehicle.get_transform().location)
#             if dist < 50:
#                 forward_vec = vehicle.get_transform().get_forward_vector()
#                 ray = npc.get_transform().location - vehicle.get_transform().location
#                 if forward_vec.dot(ray) > 0:
#                     p1 = get_image_point(bb.location, K, world_2_camera)
#                     verts = [v for v in bb.get_world_vertices(npc.get_transform())]
#                     x_max = -10000
#                     x_min = 10000
#                     y_max = -10000
#                     y_min = 10000
#                     for vert in verts:
#                         p = get_image_point(vert, K, world_2_camera)
#                         if p[0] > x_max:
#                             x_max = p[0]
#                         if p[0] < x_min:
#                             x_min = p[0]
#                         if p[1] > y_max:
#                             y_max = p[1]
#                         if p[1] < y_min:
#                             y_min = p[1]

#                     # Add the object to the frame (ensure it is inside the image)
#                     if x_min > 0 and x_max < image_w and y_min > 0 and y_max < image_h: 
#                         writer.addObject('vehicle', x_min, y_min, x_max, y_max)

#     # Save the bounding boxes in the scene
#     writer.save(frame_path + '.xml')
import carla
import os, math, random, time, queue, sys
import numpy as np
import cv2
from pascal_voc_writer import Writer

# ----------------------------- Helpers
def build_projection_matrix(w, h, fov_deg, is_behind_camera=False):
    focal = w / (2.0 * np.tan(fov_deg * np.pi / 360.0))
    K = np.eye(3, dtype=np.float32)
    K[0, 0] = K[1, 1] = (-focal if is_behind_camera else focal)
    K[0, 2] = w / 2.0
    K[1, 2] = h / 2.0
    return K

def world_to_camera_matrix(transform: carla.Transform):
    return np.array(transform.get_inverse_matrix(), dtype=np.float32)

def ue4_to_cv_axes(p_cam4):
    # UE4: X-forward, Y-right, Z-up
    # Conventional pinhole (cv): x-right, y-down, z-forward
    # After inverse transform we get camera-space; remap:
    # (x, y, z) -> (y, -z, x)
    return np.array([p_cam4[1], -p_cam4[2], p_cam4[0]], dtype=np.float32)

def project_point(loc: carla.Location, K, w2c):
    p_world = np.array([loc.x, loc.y, loc.z, 1.0], dtype=np.float32)
    p_cam = w2c @ p_world
    p_cam = ue4_to_cv_axes(p_cam)
    # In front of camera if z > 0 in our cv coords
    if p_cam[2] <= 0.0:
        return None
    uvw = K @ p_cam
    u = uvw[0] / uvw[2]
    v = uvw[1] / uvw[2]
    return np.array([u, v], dtype=np.float32)

def point_in_canvas(p, H, W):
    return (0 <= p[0] < W) and (0 <= p[1] < H)

def tight_2d_bbox_from_verts(verts_2d, H, W):
    # verts_2d is a list of projected points (some may be None)
    pts = [p for p in verts_2d if p is not None]
    if len(pts) < 2:
        return None
    pts = np.stack(pts, axis=0)
    x_min = float(np.min(pts[:, 0]))
    x_max = float(np.max(pts[:, 0]))
    y_min = float(np.min(pts[:, 1]))
    y_max = float(np.max(pts[:, 1]))

    # require a minimum size (avoid degenerate boxes)
    if (x_max - x_min) < 2 or (y_max - y_min) < 2:
        return None

    # clip to image bounds for rendering; VOC export later
    x_min_c = max(0, min(W - 1, int(x_min)))
    y_min_c = max(0, min(H - 1, int(y_min)))
    x_max_c = max(0, min(W - 1, int(x_max)))
    y_max_c = max(0, min(H - 1, int(y_max)))
    return (x_min_c, y_min_c, x_max_c, y_max_c), (x_min, y_min, x_max, y_max)

# Vehicle bbox wireframe connectivity (8-corner CARLA order)
EDGES = [(0,1),(1,3),(3,2),(2,0),(4,5),(5,7),(7,6),(6,4),(0,4),(1,5),(2,6),(3,7)]

def draw_wireframe(img, verts_2d):
    for a, b in EDGES:
        p1, p2 = verts_2d[a], verts_2d[b]
        if p1 is None or p2 is None:
            continue
        cv2.line(img, (int(p1[0]), int(p1[1])), (int(p2[0]), int(p2[1])), (0,0,255,255), 1)

# ----------------------------- Main
def main():
    client = carla.Client('localhost', 2000)
    client.set_timeout(10.0)
    world = client.get_world()
    original_settings = world.get_settings()

    tm = client.get_trafficmanager()
    tm.set_global_distance_to_leading_vehicle(2.5)
    tm.set_synchronous_mode(True)

    settings = world.get_settings()
    settings.synchronous_mode = True
    settings.fixed_delta_seconds = 0.05
    world.apply_settings(settings)

    bp_lib = world.get_blueprint_library()
    spawn_points = world.get_map().get_spawn_points()
    actors_to_destroy = []

    # Ego vehicle
    vehicle_bp = bp_lib.find('vehicle.lincoln.mkz_2020')
    ego = world.try_spawn_actor(vehicle_bp, random.choice(spawn_points))
    if ego is None:
        print("Failed to spawn ego; retrying at first spawn point.", file=sys.stderr)
        ego = world.try_spawn_actor(vehicle_bp, spawn_points[0])
        if ego is None:
            raise RuntimeError("Could not spawn ego vehicle.")
    actors_to_destroy.append(ego)

    # Camera
    cam_bp = bp_lib.find('sensor.camera.rgb')
    cam_bp.set_attribute('image_size_x', '1280')
    cam_bp.set_attribute('image_size_y', '720')
    cam_bp.set_attribute('fov', '90')
    cam_tf = carla.Transform(carla.Location(x=0.5, z=2.2))  # near windshield
    camera = world.spawn_actor(cam_bp, cam_tf, attach_to=ego)
    actors_to_destroy.append(camera)

    image_w = int(cam_bp.get_attribute("image_size_x").as_int())
    image_h = int(cam_bp.get_attribute("image_size_y").as_int())
    fov = float(cam_bp.get_attribute("fov").as_float())
    K = build_projection_matrix(image_w, image_h, fov)

    # NPC traffic
    npc_count = 50
    rng = random.Random(123)
    for _ in range(npc_count):
        bp = rng.choice(bp_lib.filter('vehicle.*'))
        # Avoid bikes/walkers accidentally
        if 'bike' in bp.id: 
            continue
        spawn = rng.choice(spawn_points)
        npc = world.try_spawn_actor(bp, spawn)
        if npc:
            npc.set_autopilot(True, tm.get_port())
            actors_to_destroy.append(npc)

    ego.set_autopilot(True, tm.get_port())

    # Sensor queue
    q_img = queue.Queue()
    camera.listen(q_img.put)

    # Output dir
    os.makedirs('output', exist_ok=True)

    cv2.namedWindow('CARLA', cv2.WINDOW_AUTOSIZE)

    # Prime a few ticks
    for _ in range(5):
        world.tick()

    frame_limit = None  # e.g., set to 500 to auto-stop
    frames_done = 0

    try:
        while True:
            world.tick()
            image = q_img.get(timeout=2.0)

            # Convert BGRA to BGR
            arr = np.frombuffer(image.raw_data, dtype=np.uint8)
            arr = arr.reshape((image.height, image.width, 4))
            frame_bgr = arr[:, :, :3].copy()

            # Update camera extrinsics
            w2c = world_to_camera_matrix(camera.get_transform())

            # Draw bboxes for vehicles in range and in FOV
            for v in world.get_actors().filter('vehicle.*'):
                if v.id == ego.id:
                    continue

                # Distance filter
                dist = v.get_transform().location.distance(ego.get_transform().location)
                if dist > 50.0:
                    continue

                # In front of ego (dot > 0)
                forward = ego.get_transform().get_forward_vector()
                ray = v.get_transform().location - ego.get_transform().location
                if forward.dot(ray) <= 0.0:
                    continue

                bb = v.bounding_box
                verts_world = bb.get_world_vertices(v.get_transform())

                # Project all 8 corners
                verts_2d = [project_point(p, K, w2c) for p in verts_world]

                # Require at least 2 visible points to draw wireframe
                visible_cnt = sum(p is not None for p in verts_2d)
                if visible_cnt < 2:
                    continue

                # 3D wireframe (red)
                draw_wireframe(frame_bgr, verts_2d)

                # Tight 2D rectangle (blue)
                bb2d_clip, bb2d_float = tight_2d_bbox_from_verts(verts_2d, image_h, image_w)
                if bb2d_clip:
                    x1, y1, x2, y2 = bb2d_clip
                    cv2.rectangle(frame_bgr, (x1, y1), (x2, y2), (255,0,0,255), 2)

            # Show
            cv2.imshow('CARLA', frame_bgr)
            key = cv2.waitKey(1) & 0xFF

            # Export VOC for this frame (image + bboxes fully inside)
            frame_path = os.path.join('output', f'{image.frame:06d}')
            png_path = frame_path + '.png'
            xml_path = frame_path + '.xml'
            cv2.imwrite(png_path, frame_bgr)

            writer = Writer(png_path, image_w, image_h)

            # Re-run bbox loop only to export (keeps labels consistent)
            # (You could also cache previous loop’s bb2d_float values)
            for v in world.get_actors().filter('vehicle.*'):
                if v.id == ego.id:
                    continue
                dist = v.get_transform().location.distance(ego.get_transform().location)
                if dist > 50.0:
                    continue
                forward = ego.get_transform().get_forward_vector()
                ray = v.get_transform().location - ego.get_transform().location
                if forward.dot(ray) <= 0.0:
                    continue

                bb = v.bounding_box
                verts_world = bb.get_world_vertices(v.get_transform())
                verts_2d = [project_point(p, K, w2c) for p in verts_world]
                out = tight_2d_bbox_from_verts(verts_2d, image_h, image_w)
                if not out:
                    continue
                bb2d_clip, bb2d_float = out

                # Only export if entirely inside image (strict VOC)
                x_min_f, y_min_f, x_max_f, y_max_f = bb2d_float
                if (0 <= x_min_f and x_max_f < image_w and
                    0 <= y_min_f and y_max_f < image_h):
                    writer.addObject('vehicle', int(x_min_f), int(y_min_f),
                                     int(x_max_f), int(y_max_f))

            writer.save(xml_path)

            frames_done += 1
            if frame_limit and frames_done >= frame_limit:
                break
            if key == ord('q'):
                break

    finally:
        cv2.destroyAllWindows()
        camera.stop()
        tm.set_synchronous_mode(False)
        world.apply_settings(original_settings)
        # Cleanup actors
        for a in actors_to_destroy:
            try:
                a.destroy()
            except:
                pass

if __name__ == "__main__":
    main()
