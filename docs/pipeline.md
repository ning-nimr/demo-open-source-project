# Data Processing Pipeline

## Overview

The `pipeline.py` module provides a flexible ETL (Extract-Transform-Load) data processing pipeline.

## Features

- **Pipeline Builder**: Chain multiple processing steps
- **Execution Tracking**: Record execution history with timestamps
- **Flexible Transformations**: Apply custom filter and transform functions
- **JSON Support**: Built-in JSON file loading utilities

## Usage

```python
from pipeline import DataPipeline, filter_records, transform_records

pipeline = DataPipeline()
pipeline.add_step("filter_positive", lambda d: [x for x in d if x > 0])
pipeline.add_step("double", lambda d: [x * 2 for x in d])
result = pipeline.execute([1, -2, 3, -4, 5])
print(result)  # [2, 6, 10]
```

## Helper Functions

### filter_records(data, predicate)
Filter records using a predicate function.

### transform_records(data, transformer)
Apply a transformation function to all records.

### load_json(filepath)
Load data from a JSON file.
