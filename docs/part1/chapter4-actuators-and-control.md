---
sidebar_position: 4
---

# Chapter 4: Actuators and Control

## Learning Objectives

By the end of this chapter, you will be able to:
- Understand different types of actuators
- Design control systems for robots
- Implement PID and advanced control methods
- Handle real-time control constraints
- Apply control theory to robotics problems

## 4.1 Introduction to Actuators

**Actuators** convert control signals into physical motion or force. They are the "muscles" of robots.

### Actuator Requirements

- **Torque/Force**: Sufficient to move robot and payload
- **Speed**: Fast enough for desired motions
- **Precision**: Accurate positioning
- **Efficiency**: Energy consumption
- **Reliability**: Long lifetime, low maintenance

## 4.2 Types of Actuators

### Electric Actuators

**DC Motors**:
- **Brushed**: Simple, low cost, limited lifetime
- **Brushless**: Higher efficiency, longer lifetime
- **Applications**: Joints, wheels, propellers

**Servo Motors**:
- Built-in feedback and control
- Precise positioning
- Common in hobby robotics

**Stepper Motors**:
- Precise open-loop positioning
- High holding torque
- Applications: 3D printers, CNC machines

### Hydraulic Actuators

- **High Power**: Very high force/torque
- **Applications**: Heavy-duty robots, construction equipment
- **Challenges**: Complex, requires pumps, potential leaks

### Pneumatic Actuators

- **Fast**: Quick response
- **Compliant**: Natural compliance
- **Applications**: Soft robotics, grippers
- **Challenges**: Compressed air required, less precise

### Emerging Actuator Technologies

- **Shape Memory Alloys**: Change shape with temperature
- **Electroactive Polymers**: Soft, compliant actuators
- **Muscle-like Actuators**: Bio-inspired designs

## 4.3 Control System Fundamentals

### Control Loop

A basic control loop:

```
Reference → Controller → Actuator → Plant → Output
                ↑                              ↓
                └────────── Feedback ──────────┘
```

### Control Objectives

1. **Tracking**: Follow desired trajectory
2. **Regulation**: Maintain desired setpoint
3. **Disturbance Rejection**: Compensate for external forces
4. **Stability**: System remains bounded

### Control Performance Metrics

- **Rise Time**: Time to reach setpoint
- **Settling Time**: Time to reach steady state
- **Overshoot**: Maximum deviation from setpoint
- **Steady-State Error**: Final error
- **Robustness**: Performance under uncertainty

## 4.4 PID Control

**PID (Proportional-Integral-Derivative)** is the most common control algorithm.

### PID Components

**Proportional (P)**:
```
u(t) = Kp × e(t)
```
- Responds to current error
- Faster response, but may overshoot

**Integral (I)**:
```
u(t) = Ki × ∫e(τ)dτ
```
- Eliminates steady-state error
- Can cause overshoot and oscillations

**Derivative (D)**:
```
u(t) = Kd × de(t)/dt
```
- Damping, reduces overshoot
- Sensitive to noise

### PID Controller

Combined PID:
```
u(t) = Kp×e(t) + Ki×∫e(τ)dτ + Kd×de(t)/dt
```

### Tuning PID

**Manual Tuning**:
1. Start with P only
2. Add I to eliminate steady-state error
3. Add D to reduce overshoot

**Ziegler-Nichols Method**:
- Systematic tuning procedure
- Based on system response

**Auto-Tuning**:
- Automatic parameter optimization
- Adaptive tuning

## 4.5 Advanced Control Methods

### Computed Torque Control

For robot manipulators:
```
τ = M(q)q̈_desired + C(q, q̇)q̇ + G(q) + Kp×e + Kd×ė
```

Uses inverse dynamics to cancel nonlinearities.

### Adaptive Control

**Adaptive Control** adjusts parameters online:
- Handles unknown or changing parameters
- More robust to uncertainties
- More complex implementation

### Robust Control

**Robust Control** handles uncertainties:
- **H∞ Control**: Minimizes worst-case error
- **Sliding Mode Control**: Robust to disturbances
- **LQR/LQG**: Optimal control

### Model Predictive Control (MPC)

**MPC**:
- Predicts future behavior
- Optimizes over prediction horizon
- Handles constraints
- Computationally intensive

## 4.6 Real-Time Control

### Timing Requirements

- **Control Frequency**: Typically 1-10 kHz
- **Latency**: Must be minimal (< 1 ms)
- **Jitter**: Timing variation must be small

### Real-Time Systems

- **Hard Real-Time**: Missing deadline is catastrophic
- **Soft Real-Time**: Missing deadline degrades performance
- **Scheduling**: Priority-based task scheduling

### Implementation

- **Real-Time Operating Systems**: RTOS (e.g., ROS 2)
- **Interrupts**: Hardware-triggered control
- **Dedicated Hardware**: FPGAs, microcontrollers

## 4.7 Compliant Control

### Why Compliance?

- **Safety**: Reduces impact forces
- **Robustness**: Handles uncertainties
- **Natural Interaction**: Better human-robot interaction

### Impedance Control

**Impedance Control** regulates relationship between force and motion:
```
F = K×(x - x_desired) + D×ẋ
```

Where:
- **K**: Stiffness
- **D**: Damping

### Force Control

**Force Control** directly controls contact forces:
- **Hybrid Control**: Force in some directions, position in others
- **Admittance Control**: Position responds to forces

## 4.8 Control Architecture

### Hierarchical Control

1. **High-Level**: Task planning, decision making
2. **Mid-Level**: Trajectory generation
3. **Low-Level**: Joint/actuator control

### Distributed Control

- **Local Controllers**: At each joint/actuator
- **Central Coordinator**: Coordinates multiple controllers
- **Networked Control**: Communication between controllers

## 4.9 Chapter Summary

Key concepts:

- **Actuator Types**: Electric, hydraulic, pneumatic, emerging technologies
- **Control Fundamentals**: Control loops, objectives, performance metrics
- **PID Control**: Most common control method
- **Advanced Control**: Computed torque, adaptive, robust, MPC
- **Real-Time Control**: Timing requirements and implementation
- **Compliant Control**: Impedance and force control

## 4.10 Exercises

### Exercise 1: PID Tuning
Tune a PID controller for a simple 1-DOF robot:
- Simulate the system
- Manually tune PID parameters
- Evaluate performance (rise time, overshoot, steady-state error)

### Exercise 2: Computed Torque Control
Implement computed torque control for a 2-link robot:
- Use inverse dynamics
- Add PD feedback
- Simulate and compare with PID

### Exercise 3: Impedance Control
Design an impedance controller for a robot arm:
- Specify desired stiffness and damping
- Implement force/position hybrid control
- Test with contact tasks

### Exercise 4: Real-Time Implementation
Design a real-time control system:
- Specify timing requirements
- Choose hardware/software platform
- Implement control loop with timing guarantees

## 4.11 Further Reading

- Franklin, G. F., et al. (2019). *Feedback Control of Dynamic Systems*. Pearson.
- Siciliano, B., et al. (2009). *Robotics: Modelling, Planning and Control*. Springer.
- Spong, M. W., et al. (2020). *Robot Modeling and Control*. Wiley.

## Next Chapter

We've completed Part I: Foundations of Physical AI. Next, we'll move to [Part II: Humanoid Robotics](./../part2/chapter5-humanoid-robot-architecture), starting with Humanoid Robot Architecture.

