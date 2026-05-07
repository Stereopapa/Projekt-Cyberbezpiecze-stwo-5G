# Supervised Algorithms

## Data Used

### 1. Camara Orange API

-

## Gradient Boosting Training

### 1. Pre-processing and Initialization

- **Feature Indexing:** Generate sorted indices for each feature column to enable $O(N)$ split-point searching.
- **Baseline Initialization:** Calculate the global average (mean) of the target labels. This constant value serves as
  the initial prediction ($F_0$).
- **Residual Buffer Allocation:** Initialize a memory-resident buffer to store the residuals. For the first iteration,
  the residual $r$ is defined as $y_i - F_0$.

---

### 2. Sequential Tree Construction

- **Target Mapping:** The current tree is trained exclusively on the residuals stored in the buffer, rather than the
  original labels.
- **Split Point Optimization:**
    - The algorithm performs an exhaustive search across features and their sorted values.
    - Candidate thresholds are evaluated by calculating the variance within the resulting child partitions:

  $$\text{Error}_{\text{leaf}} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \bar{y})^2$$

    - The optimal split is defined by the feature and threshold tuple that yields the minimum aggregate variance across
      the
      two sets.
- **Internal Node Creation:** Based on the feature and threshold that minimize the total error, an internal node is
  created to partition the dataset into two distinct subsets for further recursive splitting.
- **Recursive Partitioning:** This process repeats until the `max_depth` hyperparameter is reached or no further gain is
  possible.

---

### 3. Leaf Weight Assignment and Shrinkage

- **Weight Calculation:** Once the tree structure is finalized, each leaf node is assigned a value equal to the average
  of the residuals contained within that leaf.
- **Shrinkage Application:** To prevent overfitting, the leaf values are multiplied by a learning rate ($\eta$). This
  value represents the "step size" of the update.

---

### 4. Residual Buffer Update

- **Additive Update:** For every row in the training set, the current prediction is updated by adding the product of the
  assigned leaf value and the learning rate.
- **Target Recalculation:** The residual buffer is updated for the next iteration:

$$r_{\text{new}} = r_{\text{old}} - (\eta \times \text{Leaf Value})$$

---

### 5. Iteration Control

The cycle repeats, building successive trees that target the increasingly smaller residuals until the `max_trees`
hyperparameter is satisfied.

---

## Evaluation

- The final model performs prediction by starting with the baseline average.
- The input features are passed through every tree in the sequence.
- Each tree identifies a leaf and contributes its specific adjustment (positive or negative).
- The model returns the final accumulated sum after all $N$ trees have been evaluated.