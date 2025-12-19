---
sidebar_position: 1
---

# Appendix A: Mathematical Foundations

## A.1 Linear Algebra

### Vectors and Matrices

**Vector Operations**:
- Addition, subtraction, scalar multiplication
- Dot product: **a · b** = Σaᵢbᵢ
- Cross product: **a × b** (3D only)
- Norm: ||**a**|| = √(Σaᵢ²)

**Matrix Operations**:
- Addition, subtraction, multiplication
- Transpose: **A**ᵀ
- Inverse: **A**⁻¹ (if exists)
- Determinant: det(**A**)

### Coordinate Transformations

**Rotation Matrices**:
- 2D: R(θ) = [cos θ  -sin θ]
            [sin θ   cos θ]
- 3D: Euler angles, axis-angle, quaternions

**Homogeneous Transformations**:
- Represent rotation and translation
- T = [R  t]
      [0  1]

### Eigenvalues and Eigenvectors

For matrix **A**, find **v** and λ such that:
**Av** = λ**v**

Applications: Principal Component Analysis, stability analysis

## A.2 Calculus

### Derivatives

**Basic Rules**:
- Sum: d(f+g)/dx = df/dx + dg/dx
- Product: d(fg)/dx = f·dg/dx + g·df/dx
- Chain: d(f(g))/dx = df/dg · dg/dx

**Partial Derivatives**:
- ∂f/∂x: derivative with respect to x
- Gradient: ∇f = [∂f/∂x, ∂f/∂y, ∂f/∂z]ᵀ

### Integrals

**Definite Integral**:
∫[a to b] f(x)dx

**Applications**:
- Area under curve
- Expected values
- Energy calculations

## A.3 Probability and Statistics

### Probability Basics

**Probability**: P(A) ∈ [0, 1]

**Conditional Probability**:
P(A|B) = P(A∩B) / P(B)

**Bayes' Rule**:
P(A|B) = P(B|A) · P(A) / P(B)

### Probability Distributions

**Gaussian (Normal)**:
p(x) = (1/√(2πσ²)) exp(-(x-μ)²/(2σ²))

**Properties**:
- Mean: μ
- Variance: σ²
- Central Limit Theorem

### Statistics

**Mean**: μ = (1/n)Σxᵢ
**Variance**: σ² = (1/n)Σ(xᵢ-μ)²
**Covariance**: Cov(X,Y) = E[(X-μₓ)(Y-μᵧ)]

## A.4 Optimization

### Optimization Problems

**General Form**:
minimize f(x)
subject to g(x) ≤ 0, h(x) = 0

### Gradient Descent

**Algorithm**:
x ← x - α∇f(x)

Where:
- **α**: Learning rate
- **∇f(x)**: Gradient

### Constrained Optimization

**Lagrange Multipliers**:
L(x,λ) = f(x) + λ·g(x)

**KKT Conditions**: Necessary conditions for optimum

## A.5 Differential Equations

### Ordinary Differential Equations (ODEs)

**First Order**:
dx/dt = f(x, t)

**Second Order**:
d²x/dt² = f(x, dx/dt, t)

**Applications**: Robot dynamics, control systems

### Numerical Integration

**Euler Method**:
x(t+Δt) = x(t) + Δt·f(x(t), t)

**Runge-Kutta Methods**: Higher accuracy

## A.6 Control Theory

### Laplace Transform

**Definition**:
F(s) = ∫[0 to ∞] f(t)e⁻ˢᵗ dt

**Applications**: Transfer functions, stability analysis

### Transfer Functions

**SISO System**:
Y(s) = G(s)U(s)

Where:
- **G(s)**: Transfer function
- **U(s)**: Input
- **Y(s)**: Output

### Stability

**BIBO Stability**: Bounded input → bounded output

**Routh-Hurwitz Criterion**: Check stability from characteristic equation

## A.7 Graph Theory

### Graphs

**Graph**: G = (V, E)
- **V**: Vertices (nodes)
- **E**: Edges (connections)

**Applications**: Path planning, multi-robot systems

### Graph Algorithms

- **Shortest Path**: Dijkstra, A*
- **Minimum Spanning Tree**: Kruskal, Prim
- **Graph Traversal**: BFS, DFS

## A.8 Further Resources

- Strang, G. (2016). *Introduction to Linear Algebra*. Wellesley-Cambridge Press.
- Stewart, J. (2020). *Calculus: Early Transcendentals*. Cengage Learning.
- DeGroot, M. H., & Schervish, M. J. (2012). *Probability and Statistics*. Pearson.

