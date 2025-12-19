---
sidebar_position: 2
---

# Chapter 2: Robotics Fundamentals

## Learning Objectives

By the end of this chapter, you will be able to:
- Understand robot kinematics (forward and inverse)
- Work with coordinate frames and transformations
- Calculate robot dynamics
- Analyze robot workspace and manipulability
- Apply mathematical foundations to robot control

## 2.1 Introduction to Robot Kinematics

**Kinematics** is the study of motion without considering forces. In robotics, kinematics describes the relationship between joint positions and the position/orientation of the end-effector.

### Key Concepts

- **Degrees of Freedom (DOF)**: Number of independent ways a robot can move
- **Joint Space**: Space of all possible joint configurations
- **Task Space**: Space of all possible end-effector positions/orientations
- **Forward Kinematics**: Given joint angles, find end-effector pose
- **Inverse Kinematics**: Given desired end-effector pose, find joint angles

## 2.2 Coordinate Frames and Transformations

### Coordinate Frames

Robots use multiple coordinate frames:
- **Base Frame**: Fixed to the robot base
- **Joint Frames**: At each joint
- **End-Effector Frame**: At the tool/end-effector
- **World Frame**: Fixed in the environment

### Homogeneous Transformations

A **homogeneous transformation** represents both rotation and translation:

```
T = [R  t]
    [0  1]
```

Where:
- **R**: 3×3 rotation matrix
- **t**: 3×1 translation vector

### Rotation Representations

1. **Rotation Matrices**: 3×3 orthogonal matrices
2. **Euler Angles**: Roll, Pitch, Yaw (RPY)
3. **Axis-Angle**: Rotation about an axis
4. **Quaternions**: 4D representation (q = w + xi + yj + zk)

### Transformation Chains

To transform from frame A to frame C via frame B:

```
T_A^C = T_A^B × T_B^C
```

## 2.3 Forward Kinematics

**Forward Kinematics** computes the end-effector pose from joint angles.

### Denavit-Hartenberg (D-H) Convention

The D-H convention provides a systematic way to describe robot links and joints:

**D-H Parameters**:
- **a**: Link length
- **α**: Link twist
- **d**: Link offset
- **θ**: Joint angle

### Example: 2D Planar Robot

For a simple 2-link planar robot:

```
x = l1*cos(θ1) + l2*cos(θ1 + θ2)
y = l1*sin(θ1) + l2*sin(θ1 + θ2)
φ = θ1 + θ2
```

Where:
- **l1, l2**: Link lengths
- **θ1, θ2**: Joint angles
- **(x, y, φ)**: End-effector pose

### Forward Kinematics Algorithm

1. Define D-H parameters for each link
2. Compute transformation matrix for each link
3. Multiply transformations along the chain
4. Extract position and orientation from final matrix

## 2.4 Inverse Kinematics

**Inverse Kinematics** finds joint angles to achieve a desired end-effector pose.

### Challenges

- **Multiple Solutions**: Often multiple joint configurations achieve the same pose
- **No Solution**: Some poses may be unreachable
- **Singularities**: Configurations where the robot loses a degree of freedom

### Solution Methods

1. **Analytical (Closed-Form)**
   - Geometric or algebraic solutions
   - Fast and exact
   - Only possible for simple robots

2. **Numerical (Iterative)**
   - Gradient descent methods
   - Jacobian-based approaches
   - Works for complex robots
   - May get stuck in local minima

3. **Optimization-Based**
   - Formulate as optimization problem
   - Handle constraints and objectives
   - More computationally expensive

### Jacobian Matrix

The **Jacobian** relates joint velocities to end-effector velocities:

```
ẋ = J(q) × q̇
```

Where:
- **ẋ**: End-effector velocity (6D: 3 linear + 3 angular)
- **J(q)**: 6×n Jacobian matrix
- **q̇**: Joint velocities (n×1)

### Inverse Kinematics Using Jacobian

Iterative approach:

```
Δq = J⁻¹(q) × Δx
q_new = q_old + Δq
```

## 2.5 Robot Dynamics

**Dynamics** describes the relationship between forces/torques and motion.

### Lagrangian Dynamics

The **Lagrangian** is defined as:

```
L = K - P
```

Where:
- **K**: Kinetic energy
- **P**: Potential energy

### Equations of Motion

From the Lagrangian, we derive:

```
τ = M(q)q̈ + C(q, q̇)q̇ + G(q)
```

Where:
- **τ**: Joint torques
- **M(q)**: Mass/inertia matrix
- **C(q, q̇)**: Coriolis and centrifugal terms
- **G(q)**: Gravitational terms

### Forward Dynamics

Given torques, compute accelerations:

```
q̈ = M⁻¹(q)[τ - C(q, q̇)q̇ - G(q)]
```

### Inverse Dynamics

Given desired motion, compute required torques:

```
τ = M(q)q̈_desired + C(q, q̇)q̇ + G(q)
```

## 2.6 Workspace Analysis

### Reachable Workspace

The **reachable workspace** is the set of all points the end-effector can reach.

### Dexterous Workspace

The **dexterous workspace** is the set of points reachable with all orientations.

### Workspace Factors

- **Link lengths**: Longer links = larger workspace
- **Joint limits**: Restrict workspace
- **Obstacles**: Further restrict workspace
- **Singularities**: Create workspace boundaries

### Manipulability

**Manipulability** measures how easily the robot can move in different directions:

```
μ = √det(J × Jᵀ)
```

High manipulability = easy to move in all directions
Low manipulability = approaching singularity

## 2.7 Trajectory Planning

### Point-to-Point Motion

Move from one configuration to another:
- **Linear interpolation**: Straight line in joint space
- **Polynomial trajectories**: Smooth motion
- **Spline trajectories**: Complex paths

### Trajectory Generation

Common approaches:

1. **Cubic Polynomials**
   - Smooth acceleration
   - Specified start/end positions and velocities

2. **Quintic Polynomials**
   - Smooth jerk (rate of acceleration change)
   - Specified start/end positions, velocities, accelerations

3. **Trapezoidal Velocity Profile**
   - Constant acceleration phase
   - Constant velocity phase
   - Constant deceleration phase

### Time-Optimal Planning

Find the fastest trajectory that satisfies:
- Joint velocity limits
- Joint acceleration limits
- Joint jerk limits

## 2.8 Chapter Summary

Key concepts covered:

- **Kinematics**: Forward (joints → pose) and inverse (pose → joints)
- **Coordinate Frames**: Multiple frames and transformations
- **Dynamics**: Relationship between forces and motion
- **Workspace**: Reachable and dexterous workspaces
- **Trajectory Planning**: Generating smooth robot motions

## 2.9 Exercises

### Exercise 1: Forward Kinematics
For a 2-link planar robot with l1=1m, l2=0.5m:
- Compute end-effector position for θ1=30°, θ2=45°
- Plot the robot configuration
- Verify with geometric construction

### Exercise 2: Inverse Kinematics
For the same 2-link robot:
- Find joint angles to reach (x=1.2, y=0.8)
- Identify all possible solutions
- Determine which solution is preferred and why

### Exercise 3: Jacobian
Compute the Jacobian matrix for the 2-link robot:
- Derive analytically
- Evaluate at θ1=45°, θ2=30°
- Compute manipulability

### Exercise 4: Trajectory Planning
Design a trajectory for a 1-DOF robot:
- Start: q=0, q̇=0
- End: q=π/2, q̇=0
- Duration: 2 seconds
- Use cubic polynomial

## 2.10 Further Reading

- Siciliano, B., et al. (2009). *Robotics: Modelling, Planning and Control*. Springer.
- Spong, M. W., et al. (2020). *Robot Modeling and Control*. Wiley.
- Lynch, K. M., & Park, F. C. (2017). *Modern Robotics: Mechanics, Planning, and Control*. Cambridge University Press.

## Next Chapter

In the next chapter, we'll explore [Sensors and Perception](./chapter3-sensors-and-perception), covering how robots sense and understand their environment.

