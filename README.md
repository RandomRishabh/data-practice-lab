# PySpark login streak exercise

This repository contains one PySpark exercise.

## Run in Databricks Free Edition

1. Create or sign in to your Databricks Free Edition workspace.
2. Create a Git folder and clone this repository.
3. Open `login_streak.ipynb` and run its cells from top to bottom.
4. Run the setup cell, implement `solve(input_df)`, then run the sample checker.

The setup cell uses Databricks' existing `spark` session.

## Run locally in VS Code

1. Install Python, VS Code's Python and Jupyter extensions, and a Java runtime supported by PySpark.
2. Open the repository folder in VS Code and run:

   ```powershell
   .\setup_local.ps1
   ```

3. Open `login_streak.ipynb`, select the `.venv` Python kernel, and run the cells from top to bottom.

The setup cell starts local Spark when no `spark` session exists.

## Scope

The checker validates only the displayed sample. Consider duplicate logins and date boundaries when reviewing the result.
