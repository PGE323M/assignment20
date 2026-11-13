# Homework Assignment 20: two-phase flow

[![Assignment 20 tests](https://github.com/PGE323M/assignment20/actions/workflows/main.yml/badge.svg)](https://github.com/PGE323M/assignment20/actions/workflows/main.yml)

Consider the two-phase reservoir system below

![img](images/grid.png)

The reservoir has Corey-Brooks parameters for relative permeabilities

$$
k_{o,max} = 1 \quad k_{w,max} = 0.2 \\
k_{wc} = 0.2, \quad k_{ro} = 0.2 \\
n_w = 3, \quad n_o = 3
$$

The reservoir has an initial water saturation everywhere of $S_i = 0.2$.  Water is injected at the left side and reservoir fluids are produced at the right side (in general, you can assume that any "rate" well with a positive value  is water injector and any "rate" well with negative values produces reservoir fluids).

While this reservoir appears to be one dimensional, you should treat it as if it is two-dimensional with only 1 grid block in the vertical direction.  With this, all of the old tests from [Assignment 17](https://github.com/PGE323M/assignment17) should still pass with the parameters set correctly for single-phase flow (i.e. any multi-phase flow reservoir simulator should be able to replicate a single-phase flow simulator under the correct input parameters).

In `assignment20.py`, implement the class functions `update_pressure()` and `update_saturation()` using the IMPES method.  You may wish to inherit from both `TwoDimReservoir` class from [Assignment 17](https://github.com/PGE323M/assignment17) where your `fill_matrices()` function should already be correctly defined and the `BuckleyLeverett` class from [Assignment 19](https://github.com/PGE323M/assignment19) where you already implemented functions to compute the relative permeabilities via the Corey-Brooks relations; this is call *multiple inheritance* and can be useful in object oriented programming.

If you are clever, you may be able to complete the functions below without any changes to `fill_matrices()` from [Assignment 17](https://github.com/PGE323M/assignment17) or even `solve_one_step()` from [Assignment 13](https://github.com/PGE323M/assignment13) (You may reuse those methods).

**HINTS**

 * You will need to use "upwinding" on the relative permeabilities in computing the transmissibilities

 * You will need to modify `compute_accumulation()` to account for the saturation dependant total compressibility.

 * You can ignore the water saturation change to accumulation term in the explicit saturation equation.

 * If you use inheritance from other assignments, be sure to add the files to your repository upon submission.

## Files and testing

Implement `TwoPhaseFlow.update_pressure()` and `TwoPhaseFlow.update_saturation()`
in `assignment20.py`. Other methods are supplied. Bring your own completed
`assignment13.py`, `assignment17.py`, and `assignment19.py`; include all three
with your submission. Keep the existing single-phase behavior working.

```bash
python -m unittest -v test.py
```

The public tests cover single-phase limits and IMPES well cases. Inspect the
pressure and saturation profiles from `inputs.yml` as an additional check.


## Optional plots

Open `assignment20.ipynb` and click **Run All** after completing the modules.
Drag the time slider or press Play to compare numerical IMPES and analytical
Buckley–Leverett saturation at the same time. Agents may edit this notebook
for plotting and diagnostics; keep solver implementations in the Python modules.

## Submission

Ask the agent to **“submit assignment 20”** using the supplied submission
skill. Review its plan and approve execution. Include only the listed deliverables;
do not change protected inputs, tests, property data, or submission infrastructure.
