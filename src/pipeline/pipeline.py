"""Data Processing Pipeline Module"""

import json
from datetime import datetime


class DataPipeline:
    """ETL pipeline for data processing."""
    
    def __init__(self, config=None):
        self.config = config or {}
        self.steps = []
        self.results = []
    
    def add_step(self, name, func):
        """Add a processing step to the pipeline."""
        self.steps.append({"name": name, "func": func})
        return self
    
    def execute(self, data):
        """Execute the pipeline on input data."""
        current = data
        for step in self.steps:
            current = step["func"](current)
            self.results.append({
                "step": step["name"],
                "timestamp": datetime.now().isoformat(),
                "input_count": len(current) if isinstance(current, list) else 1
            })
        return current
    
    def get_results(self):
        """Return execution history."""
        return self.results


def load_json(filepath):
    """Load data from JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


def filter_records(data, predicate):
    """Filter records by predicate function."""
    return [r for r in data if predicate(r)]


def transform_records(data, transformer):
    """Apply transformation to all records."""
    return [transformer(r) for r in data]


if __name__ == "__main__":
    pipeline = DataPipeline()
    pipeline.add_step("filter", lambda d: [x for x in d if x > 0])
    pipeline.add_step("transform", lambda d: [x * 2 for x in d])
    result = pipeline.execute([1, -2, 3, -4, 5])
    print(f"Result: {result}")
    print(f"Steps: {pipeline.get_results()}")
