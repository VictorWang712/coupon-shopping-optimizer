# coupon-shopping-optimizer

This project contains a full implementation and evaluation harness for the "shopping with coupons" problem.

## How to Use

### Prepare Sample Inputs

Sample input is already provided in `data/input/sample/0.in`,.

### Generate Random Inputs

```bash
cd benchmark
python generator.py
```

This will generate 10 random input files in `data/input/random/`

### Evaluate All Inputs

```bash
cd benchmark
python evaluator.py
```

This will compile the C code (if not already compiled), run all sample and random inputs, save outputs to `data/output/sample/` and `data/output/random/`, and produce a log file in `benchmark/log/`.

### Compile the C Code Manually (Optional)

If you encounter issues when compiling C code, you may refer to and adopt the manual compilation methods provided below.

```bash
cd code/src
gcc main.c -o ../bin/main
```

## Results

Outputs are in `data/output/sample/` and `data/output/random/`.
Evaluation logs are in `benchmark/log/`, named with the evaluation timestamp.
