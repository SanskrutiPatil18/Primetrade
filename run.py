import argparse
import yaml
import numpy
import os
import pandas as pd

project_root_dir = 'project'

def main():
    parser = argparse.ArgumentParser(description='MLOps-style batch job.')
    parser.add_argument('-i', '--input', type=str, default='data.csv', help='Path to the input data file (e.g., data.csv).')
    parser.add_argument('-c', '--config', type=str, default='config.yaml', help='Path to the configuration file (e.g., config.yaml).')
    parser.add_argument('-o', '--output', type=str, default='output_metrics.json', help='Path where the output JSON metrics will be saved.')
    parser.add_argument('-l', '--log-file', type=str, default='app.log', help='Path where logs will be written.')

    args = parser.parse_args()

    print(f"Parsed Arguments:")
    print(f"  Input File: {args.input}")
    print(f"  Config File: {args.config}")
    print(f"  Output Metrics File: {args.output}")
    print(f"  Log File: {args.log_file}")

    # --- Configuration Loading and Validation ---
    config_path = os.path.join(project_root_dir, args.config)
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"Configuration file not found at {config_path}")
    except yaml.YAMLError as e:
        raise ValueError(f"Error parsing YAML configuration file: {e}")

    required_keys = ['seed', 'window', 'version']
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required key '{key}' in config.yaml")

    seed = config['seed']
    window = config['window']
    version = config['version']

    numpy.random.seed(seed)

    print()
    print(f"Configuration Loaded:")
    print(f"  Seed: {seed}")
    print(f"  Window: {window}")
    print(f"  Version: {version}")
    print(f"  Numpy random seed set to {seed}")
    # --- End Configuration Loading and Validation ---

    # --- Data Loading and Validation ---
    input_data_path = os.path.join(project_root_dir, args.input)
    df = None
    try:
        df = pd.read_csv(input_data_path)
        if df.empty:
            print()
            print(f"Input data file '{input_data_path}' is empty. Generating dummy data.")
            raise pd.errors.EmptyDataError
    except FileNotFoundError:
        print()
        print(f"Input data file '{input_data_path}' not found. Generating dummy data.")
    except pd.errors.EmptyDataError:
        pass
    except Exception as e:
        raise ValueError(f"Error reading input data file '{input_data_path}': {e}")

    if df is None or df.empty:
        num_rows = max(100, window + 10)
        timestamps = pd.to_datetime(pd.date_range(start='2023-01-01', periods=num_rows, freq='D'))
        open_prices = numpy.random.rand(num_rows) * 100 + 100
        high_prices = open_prices + numpy.random.rand(num_rows) * 10
        low_prices = open_prices - numpy.random.rand(num_rows) * 10
        close_prices = open_prices + (numpy.random.rand(num_rows) - 0.5) * 5

        df = pd.DataFrame({
            'timestamp': timestamps,
            'open': open_prices,
            'high': high_prices,
            'low': low_prices,
            'close': close_prices
        })
        df.to_csv(input_data_path, index=False)
        print(f"Dummy data generated and saved to '{input_data_path}'.")

    # Validate required columns
    required_data_cols = ['timestamp', 'open', 'high', 'low', 'close']
    missing_cols = [col for col in required_data_cols if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns in input data: {', '.join(missing_cols)}")

    print()
    print(f"Data loaded successfully with shape: {df.shape}")
    # --- End Data Loading and Validation ---

if __name__ == '__main__':
    main()
