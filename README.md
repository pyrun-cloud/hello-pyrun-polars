# PyRun Polars Example

Welcome to the PyRun Polars example pipeline! This repository contains a simple example demonstrating how to use [Polars](https://pola.rs/), a fast data manipulation library.

## Files in this Workspace

- `example.py`: The main Python script that showcases core Polars features including:
  - Creating DataFrames
  - Lazy evaluation and column arithmetic
  - Grouping and aggregation (`group_by`, `agg`)
  - Filtering and sorting
- `.pyrun/environment.yml`: The environment configuration file. If you need to install more packages (via conda-forge or pip), you can edit this file.

## Running the Example

To run the pipeline and see Polars in action, only execute the following command in your terminal:

```bash
python example.py
```
