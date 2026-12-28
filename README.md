# Checking a simulated gene expression dataset
SWYNEX Bioinformatics • Task 1

## Source and decision
The Task 1 brief specifies the SWYNEX practice-data.csv file. This analysis uses the dashboard copy downloaded on 27 December 2026 and its accompanying data dictionary. The file contains fictional counts supplied for this exercise. The source files remain private because the materials do not specify public redistribution rights. No outside data was added to the analysis.

## Results
The file contained 160 records, 160 distinct sample IDs and eight gene IDs. Of these records, 85 were labelled control and 75 comparison. All 160 met the checks below. Each sample appears once, so the file does not provide a complete profile of all eight genes for each sample. These checks establish consistency with the stated rules. They cannot establish a biological effect.

## Reproduce the work
Use Python 3.8 or later. No additional packages are needed. Run these commands from the repository folder.

- Run `python validate.py` for a standalone two-row fictional demonstration. It writes demo-results.csv.
- With the authorized file, run `python validate.py /path/to/practice-data.csv`. On Windows use `py validate.py "C:\path\practice-data.csv"`. This replaces validation.csv. Compare the console output with run.txt.
- The script checks the header and reads the rows into memory, leaving the original file unchanged. The source run and demo use separate output files. The final eight tests use deliberately constructed examples.

## Assumptions and limitations
The five required fields follow the supplied column order. sample_id and gene_id stay as text. condition must be control or comparison. raw_count represents a whole number of counts for a gene. library_size is assumed to be a positive total count for the sample. Under this interpretation, a zero raw count is valid and a count above the total is impossible. Missing fields are rejected without replacement. No normalization was performed.

The validation table records expected and observed outcomes. A negative test passes when the program correctly flags invalid input. For example, a count of 101 against a total of 100 must be rejected.

## Assistance
ChatGPT prepared the Python implementation and documentation and ran the checks on the supplied synthetic file.
