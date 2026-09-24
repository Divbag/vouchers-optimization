# Voucher Optimization

An Integer Linear Programming (ILP) and Mixed-Integer Linear Programming
(MILP) project for allocating voucher values across customer, retailer,
and distributor transactions while enforcing category-level and
aggregate constraints.

The model uses **Python**, **PuLP**, and the **CBC solver** to assign
integer voucher values and optimize voucher-value diversity.

## Overview

This project generates voucher variables for:

-   Customer bottle transactions
-   Retailer bottle transactions
-   Distributor bottle transactions
-   Retailer carton transactions
-   Distributor carton transactions

The model separates each group by **entity type**, **packaging type**,
and **product**:

1.  Customer Bottle A
2.  Customer Bottle B
3.  Retailer Bottle A
4.  Retailer Bottle B
5.  Distributor Bottle A
6.  Distributor Bottle B
7.  Retailer Carton A
8.  Retailer Carton B
9.  Distributor Carton A
10. Distributor Carton B

Each voucher is represented as an integer decision variable with a
defined lower and upper bound.

## Key Features

-   Creates voucher variables from hardcoded customer, retailer, and
    distributor transaction data.
-   Supports bottle and carton voucher categories.
-   Converts transaction quantities into voucher-level variables.
-   Uses configurable individual voucher bounds.
-   Applies category-level sum constraints.
-   Applies overall bottle, carton, and total sum constraints.
-   Performs a feasibility-only solve using CBC.
-   Verifies the explicit PuLP constraints after solving.
-   Generates a two-dimensional projection of bottle and carton totals.
-   Plots the slack of all 26 explicit base-model constraints.
-   Optimizes voucher-value diversity using binary assignment and
    value-usage variables.
-   Reports exact voucher-value counts, distinct values, totals, and
    averages.

## Technologies Used

-   **Python 3**
-   **PuLP** --- linear and mixed-integer programming model construction
-   **CBC** --- optimization solver used through PuLP
-   **NumPy** --- numerical processing for constraint visualizations
-   **Matplotlib** --- feasibility and constraint-slack plots
-   **Python Standard Library**
    -   `math`
    -   `collections.Counter`
    -   `sys`

## Model Structure

### 1. Voucher Generation

The program first creates voucher records from transaction quantities.

#### Bottle vouchers

For customers, retailers, and distributors, one voucher variable is
created for each bottle quantity.

#### Retailer carton vouchers

Retailer carton quantities are calculated using:

``` python
carton_count = math.ceil(bottle_qty / carton_size)
```

The default carton size is:

``` python
CARTON_SIZE = 24
```

#### Distributor carton vouchers

Distributor carton vouchers use product-specific grouping rules:

-   Product A: one voucher for every 3 cartons
-   Product B: one voucher for every 4 cartons

## Voucher Bounds

The model uses different individual bounds for each category.

  Category                Product A   Product B
  --------------------- ----------- -----------
  Customer bottles           10--15      14--20
  Retailer bottles           10--15      14--20
  Distributor bottles        10--15      14--20
  Retailer cartons           20--27      30--40
  Distributor cartons        20--35      30--40

Generic parent ranges are also defined:

-   Bottle vouchers: 10--25
-   Carton vouchers: 20--40

The implementation validates that each category-specific bound remains
inside its corresponding generic range.

## Sum Constraints

The base model includes:

-   2 overall bottle sum constraints
-   2 overall carton sum constraints
-   20 category/product sum constraints
-   2 total sum constraints

This produces **26 explicit base-model sum constraints**.

### Overall constraints

  Constraint               Minimum   Maximum
  ---------------------- --------- ---------
  Bottle voucher sum           300   100,000
  Carton voucher sum           600   500,000
  Combined voucher sum         900   500,000

The category-specific sum limits are configurable through the constants
at the beginning of `vouchers.py`.

## Diversity Objective

The optimization objective is designed to encourage a wider range of
voucher values within each entity/product category.

### Primary objective

Maximize the number of distinct voucher values used in each category.

### Secondary objective

Maximize pairwise distance between the values used in each category.

The combined objective is:

``` text
Objective = Distinct Values + λ × Pairwise Distance
```

The current secondary-objective weight is:

``` python
LAMBDA_WEIGHT = 0.001
```

The implementation uses:

-   Binary `used[value]` variables to indicate whether a value is used.
-   Binary assignment variables to assign exactly one possible value to
    each voucher.
-   Linking constraints between assignments and actual integer voucher
    values.
-   Pairwise binary variables to model whether two possible values are
    both used.

The distinct-value component is prioritized, while pairwise distance
acts as a secondary optimization component.

## Execution Modes

The script supports two execution modes.

### 1. Feasibility and plotting mode

Run:

``` bash
python vouchers.py
```

This mode:

1.  Builds the complete base MILP.
2.  Does not add the diversity objective.
3.  Uses CBC to find one feasible solution.
4.  Verifies all explicit constraints.
5.  Creates a 2-D projection of bottle and carton totals.
6.  Displays the slack of all 26 explicit constraints.

The feasibility plots are diagnostic visualizations. The actual
feasibility decision is made by the complete model solved by CBC, not by
the two-dimensional projection.

### 2. Optimization mode

Run:

``` bash
python vouchers.py solve
```

This mode:

1.  Builds the complete base model.
2.  Runs the feasibility sanity check.
3.  Adds the diversity objective.
4.  Solves the integer optimization model using CBC.
5.  Prints the optimized bottle and carton summaries.
6.  Prints exact voucher-value counts.
7.  Prints the objective value and final voucher totals.

## Installation

### 1. Clone the repository

``` bash
git clone https://github.com/<your-username>/voucher-optimization.git
cd voucher-optimization
```

Replace `<your-username>` with your GitHub username.

### 2. Create a virtual environment

macOS/Linux:

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

``` bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

``` bash
pip install pulp matplotlib numpy
```

## Usage

Run the feasibility and plotting workflow:

``` bash
python vouchers.py
```

Run the optimization workflow:

``` bash
python vouchers.py solve
```

The input data is currently defined directly in the Python file through
the `customers`, `retailers`, and `distributors` dictionaries.

## Project Structure

``` text
voucher-optimization/
├── README.md
├── .gitignore
└── vouchers.py
```

## Important Implementation Notes

-   The current dataset is hardcoded for demonstration and
    model-development purposes.
-   Voucher bounds and sum constraints are defined as constants near the
    beginning of the script.
-   The model distinguishes between individual voucher bounds and
    category-level sum bounds.
-   Feasibility mode and optimization mode intentionally use different
    workflows.
-   The plotting mode does not optimize voucher diversity.
-   The optimization mode does not generate the feasibility plots.
-   The CBC solver must be available through the installed PuLP
    environment.

## Possible Future Improvements

-   Move hardcoded transaction data into CSV, Excel, or database inputs.
-   Add command-line arguments for configurable bounds and solver
    settings.
-   Export optimized voucher assignments to CSV or Excel.
-   Add automated unit tests for voucher generation and constraint
    construction.
-   Separate the model, data-loading, visualization, and reporting
    components into modules.
-   Add reproducible sample outputs and benchmark cases.
-   Add configuration files for product-specific and entity-specific
    constraints.

## Disclaimer

This repository contains a model-development implementation for voucher
allocation and value-diversity optimization. The hardcoded data and
constraint values should be reviewed and validated for the intended
business scenario before being used in a production workflow.
