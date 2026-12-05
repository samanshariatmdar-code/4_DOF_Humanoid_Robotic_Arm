# 4-DOF Humanoid Robotic Arm: Modeling, Simulation & Pose-Following

This repository contains the CAD design, analytical dynamic modeling, multi-body simulation, and vision-based motion-tracking pipeline for a **4-DOF humanoid robotic arm**. The system models human upper- and forearm kinematics using 4 active degrees of freedom—**Shoulder Yaw**, **Shoulder Pitch**, **Shoulder Roll**, and **Elbow Pitch** (with the wrist joint locked)—to perform human-like manipulation and pose-following tasks.

---

## Project Overview & Methodology

### Part I: Forward Dynamics Simulation
1. **3D CAD Modeling & Inertial Parameter Extraction:**
   - Designed a two-link anthropomorphic arm (**L₂** upper arm and **L₃** forearm) in CAD (e.g., SolidWorks) with defined material density and geometric assumptions.
   - Extracted link lengths, masses, centers of mass (CoM), and mass moment of inertia matrices for dynamic formulation.
2. **Analytical Dynamic Modeling (MATLAB):**
   - Derived the closed-form equations of motion using the **Euler-Lagrange formulation** in MATLAB.
3. **Passive System Simulation & Validation:**
   - Simulated the unactuated (passive) arm response over **t_f = 10 s** starting from initial joint angles (**θ₁ = 10°**, **θ₂ = 5°**, **θ₃ = 10°**, **θ₄ = 10°**) with joint viscous friction **ν = 0.2 N·m·s/rad**.
   - Cross-validated joint position, velocity, and acceleration trajectories between the analytical **MATLAB ODE solver** and a **MATLAB Simscape Multibody** model.

### Part II: Inverse Dynamics & Vision-Based Pose-Following
1. **3D Human Motion Capture (MediaPipe Pose):**
   - Captured synchronized frontal and lateral video streams of human arm motion carrying a **4 kg payload**.
   - Used **MediaPipe Pose** to extract 3D **(X, Y, Z)** landmark coordinates for the shoulder, elbow, and wrist joints across frames.
2. **4-DOF Pseudo-Inverse Kinematics:**
   - Mapped the extracted 3D human arm trajectories into the corresponding 4 joint angles (shoulder yaw, shoulder pitch, shoulder roll, and elbow pitch).
3. **Actuator Torque Estimation & Error Analysis:**
   - Updated both the **Simscape Multibody** model and the **Lagrange analytical model** with a **4 kg end-effector payload**.
   - Computed required joint torques (**τ₁** to **τ₄**), identified peak torque and angular velocity requirements for motor selection, and quantified the percentage error between the analytical model and Simscape results.

---

## Tech Stack & Tools
- **Modeling & Simulation:** MATLAB, Simulink, Simscape Multibody
- **Computer Vision:** Python, MediaPipe Pose, OpenCV
- **Mechanical Design:** SolidWorks
