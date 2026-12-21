# Knowledge Map

All pages arranged by theme, knowledge block, and knowledge point.

## [Linear Systems and Matrices](systems/index.md)

> Start from linear systems and build the language of matrices: elimination and solution sets, matrix operations, inverses, equivalent characterizations of invertibility, permutation matrices, and LU decomposition.

### Linear Systems and Gaussian Elimination

- [Linear Systems and Matrix Representation](systems/linear-systems.md) —— Terminology for linear systems, equivalent systems, coefficient and augmented matrices, and the matrix-vector product.
- [Gaussian Elimination, REF and RREF](systems/gaussian-elimination.md) —— Leading entries, row echelon form, reduced row echelon form, and simplifying augmented matrices with elementary row operations.
- [Solution Sets and Homogeneous Systems](systems/solution-structure.md) —— Basic and free variables, consistency criteria, and the structure of solution sets of homogeneous systems.

### Matrix Operations and Inverses

- [Matrix Addition, Scalar Multiplication, and Multiplication](systems/matrix-operations.md) —— Matrix linear operations, matrix-vector products, and the rules of matrix multiplication.
- [Special Matrices and Transpose](systems/special-matrices-transpose.md) —— Triangular and identity matrices, matrix powers, transpose rules, and symmetric matrices.
- [Inverse Matrices and Elementary Matrices](systems/inverse-and-elementary.md) —— Definition and uniqueness of inverses, and the link between elementary matrices and elementary row operations.

### Invertibility and LU Decomposition

- [Equivalent Characterizations of Invertibility](systems/nonsingular-equivalences.md) —— Equivalent conditions for nonsingularity, including row equivalence to $I$, products of elementary matrices, and $AB=BA=I$.
- [Permutation, Triangular Matrices, and LU Decomposition](systems/lu-decomposition.md) —— Permutation matrices, closure of triangular matrices under multiplication, and the LU decomposition $A=LU$.

## [Vector Spaces](spaces/index.md)

> Move from $\mathbb{R}^n$ and linear combinations to abstract vector spaces, subspaces, bases and dimension, then describe systems and matrices through null, column and row spaces and rank.

### Vectors, Linear Combinations, and Solution Structure

- [Vectors, Linear Combinations, and Span](spaces/vectors-and-span.md) —— Vector operations in $\mathbb{R}^n$, linear combinations, span, and removing vectors from a spanning set.
- [Linear Independence and Dependence](spaces/linear-independence.md) —— Definitions of linear independence and dependence, with criteria using homogeneous systems and the number of vectors.
- [Parametric Vector Form](spaces/parametric-vector-form.md) —— Parametric vector form of solution sets, particular solutions, and the homogeneous solution space.

### Abstract Vector Spaces and Subspaces

- [Vector Space Axioms and Function Spaces](spaces/vector-space-axioms.md) —— Closure, the vector space axioms, polynomial spaces, and spaces of continuous functions.
- [Subspace Criteria](spaces/subspaces.md) —— Basic consequences of the axioms, the subspace test, and why every span is a subspace.

### Bases, Dimension, and Coordinates

- [Basis and Dimension](spaces/basis-and-dimension.md) —— Equivalent descriptions of a basis, definition of dimension, and the relation between size and linear independence.
- [Coordinate Vectors and Transition Matrices](spaces/coordinates-and-transition.md) —— Coordinate vectors relative to a basis, their uniqueness, and the transition matrix between bases.

### Fundamental Subspaces and Rank

- [Null Space, Column Space, and Finding Bases](spaces/nullspace-and-columnspace.md) —— Subspace properties of null and column spaces, and finding bases from the RREF.
- [Row Space and Rank](spaces/rowspace-and-rank.md) —— Row space, its relation to column space and transpose, invariance under row operations, and equality of row and column rank.
- [Rank-Nullity Theorem](spaces/rank-nullity.md) —— Nullity, rank, and the rank-nullity theorem for matrices.

## [Determinants](determinant/index.md)

> The axiomatic definition of the determinant, cofactor expansion, core properties, the adjugate matrix, and the Leibniz formula.

### Definition and Cofactor Expansion

- [Axiomatic Definition of the Determinant](determinant/determinant-axioms.md) —— Basic definition of the determinant, with the triangular-product and multiplicativity axioms.
- [Minors, Cofactors, and Cofactor Expansion](determinant/cofactor-expansion.md) —— Submatrices, minors, cofactors, and cofactor expansion along rows or columns.

### Properties and the Leibniz Formula

- [Determinant Properties and the Adjugate Matrix](determinant/determinant-properties-adjugate.md) —— Linearity in rows and columns, vanishing for repeated rows or columns, and the adjugate inverse formula.
- [Permutations, Inversions, and the Leibniz Formula](determinant/leibniz-formula.md) —— Signs of permutations, inversion numbers, and the Leibniz formula for determinants.

## [Linear Transformations](lt/index.md)

> View matrices as linear maps: kernel, image, injectivity and surjectivity, matrix representation, and similar matrices under change of basis.

### Linear Maps, Kernel, and Image

- [Linear Transformations: Definition and Properties](lt/linear-transformations.md) —— Definition and equivalent form of a linear transformation, standard examples, and basic properties.
- [Kernel, Image, Injectivity, and Surjectivity](lt/kernel-and-image.md) —— Kernel, image of a subspace, range, and testing injectivity through the kernel.

### Matrix Representation and Similarity

- [Matrix Representation of Linear Transformations](lt/matrix-representation.md) —— Matrix representation of a linear map in standard and general bases, including how to read its columns.
- [Similar Matrices and Change of Basis](lt/similarity.md) —— Change-of-basis matrices and the similarity relation $B=SAS^{-1}$.

## [Orthogonality and Inner Product Spaces](inner/index.md)

> Dot products, projections, orthogonal complements, least squares, general inner product spaces, orthonormal bases, Gram-Schmidt, and QR decomposition.

### Dot Product, Orthogonality, and Projection

- [Dot Product, Norms, and Orthogonal Projection](inner/dot-product-and-orthogonality.md) —— Dot product, Euclidean length and distance, orthogonal vectors, and projection onto a direction.
- [Orthogonal Subspaces and Orthogonal Complements](inner/orthogonal-subspaces.md) —— Orthogonality of subspaces, orthogonal complements, and the fundamental subspace theorem.
- [Direct Sums and Double Orthogonal Complements](inner/direct-sum-and-orthogonal-complement.md) —— Direct sums, the decomposition $\mathbb{R}^n=V\oplus V^{\perp}$, and $(V^{\perp})^{\perp}=V$.

### Least Squares

- [Least Squares and Normal Equations](inner/least-squares.md) —— Residuals, least-squares solutions, orthogonality conditions, and the normal equations $A^{T}Ax=A^{T}b$.
- [Least-Squares Linear Fitting](inner/least-squares-fitting.md) —— Finding the best-fitting line for data points by least squares.

### Inner Product Spaces and Orthonormal Bases

- [Inner Product Axioms, Norms, and Cauchy–Schwarz](inner/inner-product-spaces.md) —— General inner product axioms, induced norms, orthogonality, and the Cauchy–Schwarz inequality.
- [Orthogonal Sets, Orthonormal Sets, and Bases](inner/orthonormal-sets-and-bases.md) —— Orthogonal and orthonormal sets, linear independence, and coordinate formulas in an orthonormal basis.
- [Orthogonal Matrices](inner/orthogonal-matrices.md) —— Orthogonal matrices, $Q^{-1}=Q^{T}$, and preservation of inner products and norms.

### Gram-Schmidt and QR Decomposition

- [Gram–Schmidt Process](inner/gram-schmidt.md) —— Constructing an orthonormal basis from any basis by successively subtracting projections.
- [QR and Narrow QR Decomposition](inner/qr-decomposition.md) —— QR decomposition for square matrices and narrow QR decomposition for fat matrices.

## [Eigenvalues and Quadratic Forms](eigen/index.md)

> Eigenvalues and eigenvectors, diagonalization, Schur decomposition, the spectral theorem for symmetric matrices, and positive definite quadratic forms.

### Eigenvalues and Eigenvectors

- [Eigenvalues, Eigenvectors, and the Characteristic Equation](eigen/eigenvalues-and-characteristic-equation.md) —— Eigenvalues, eigenvectors, the characteristic polynomial, and non-uniqueness of eigenvectors.
- [Eigenvalue Properties, Trace, and Determinant](eigen/eigenvalue-properties.md) —— Eigenvalues under powers, inverses, transpose and similarity, plus trace and determinant as sums and products of eigenvalues.

### Diagonalization and the Spectral Theorem

- [Diagonalizability and Eigenvector Bases](eigen/diagonalization.md) —— Definition of diagonalizability, the eigenvector-basis criterion, and distinct eigenvalues as a sufficient condition.
- [Schur Decomposition and the Symmetric Spectral Theorem](eigen/schur-and-spectral-theorem.md) —— Schur decomposition of real matrices, and orthogonal diagonalization of symmetric matrices.

### Quadratic Forms and Positive Definite Matrices

- [Quadratic Forms and Their Symmetric Matrices](eigen/quadratic-forms.md) —— Quadratic forms and their symmetric matrix representation.
- [Positive Definite Matrices and Principal Minors](eigen/positive-definite-matrices.md) —— Positive definite, semidefinite and indefinite matrices via eigenvalue signs, and the principal-minor test.
