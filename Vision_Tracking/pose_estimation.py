import cv2
import mediapipe as mp
import numpy as np
import pandas as pd

# Initialize MediaPipe Pose model
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False, min_detection_confidence=0.5, min_tracking_confidence=0.5)

# Define video file paths (Windows-compatible)
video_path_front = r"D:\University\Bachelor\term 7\Robotics\project\front_view.mp4"
video_path_side = r"D:\University\Bachelor\term 7\Robotics\project\side_view.mp4"

# Open video files
cap_front = cv2.VideoCapture(video_path_front)
cap_side = cv2.VideoCapture(video_path_side)

# Get total frame count for both videos
total_frames_front = int(cap_front.get(cv2.CAP_PROP_FRAME_COUNT))
total_frames_side = int(cap_side.get(cv2.CAP_PROP_FRAME_COUNT))

# Determine the minimum frame count to sync videos
num_frames = min(total_frames_front, total_frames_side)

# Check if videos have valid frames
if num_frames <= 0:
    print("❌ Error: One or both videos have 0 frames. Check your video files.")
    cap_front.release()
    cap_side.release()
    exit()

print(f"🔹 Processing {num_frames} frames from both videos...")

# Store extracted landmark data
left_arm_data = []

# Process video frame-by-frame
for frame_idx in range(num_frames):
    ret1, frame_front = cap_front.read()
    ret2, frame_side = cap_side.read()

    if not ret1 or not ret2:
        print(f"⚠️ Warning: Could not read frame {frame_idx}. Stopping processing.")
        break  # Stop if a video ends early

    # Convert frames to RGB (required for MediaPipe)
    frame_front_rgb = cv2.cvtColor(frame_front, cv2.COLOR_BGR2RGB)
    frame_side_rgb = cv2.cvtColor(frame_side, cv2.COLOR_BGR2RGB)

    # Process frames with MediaPipe Pose
    results_front = pose.process(frame_front_rgb)
    results_side = pose.process(frame_side_rgb)

    if results_front.pose_landmarks and results_side.pose_landmarks:
        # Get detected landmarks
        front_landmarks = results_front.pose_landmarks.landmark
        side_landmarks = results_side.pose_landmarks.landmark

        # Define left arm joints only
        left_arm_joints = {
            "Shoulder_Left": (mp_pose.PoseLandmark.LEFT_SHOULDER, front_landmarks, side_landmarks),
            "Elbow_Left": (mp_pose.PoseLandmark.LEFT_ELBOW, front_landmarks, side_landmarks),
            "Wrist_Left": (mp_pose.PoseLandmark.LEFT_WRIST, front_landmarks, side_landmarks),
        }

        # Store frame index and landmark positions
        frame_data = {"Frame": frame_idx}
        for joint_name, (index, front_lm, side_lm) in left_arm_joints.items():
            frame_data[f"{joint_name}_X"] = front_lm[index].x
            frame_data[f"{joint_name}_Y"] = front_lm[index].y
            frame_data[f"{joint_name}_Z"] = side_lm[index].x  # Using side view for depth estimation

        left_arm_data.append(frame_data)

# Convert data into a Pandas DataFrame
df = pd.DataFrame(left_arm_data)

# Save to CSV file
df.to_csv("left_arm_landmarks.csv", index=False)

# Release video resources
cap_front.release()
cap_side.release()

print("✅ Left arm joint positions (X, Y, Z) successfully extracted and saved!")
