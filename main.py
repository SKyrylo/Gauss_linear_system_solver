import argparse
import importlib.util
from pathlib import Path
from config_schema import ConfigSchema
from utils import *


def main(config):
    print(f"Starting program execution with config:")
    out_config(config)

    out1, matrix = check_convert_ndarray(config.coefficient_matrix, "coefficient matrix")
    out2, vector = check_convert_ndarray(config.constant_vector, "constant vector")
    print('\n', out1, '\n', out2)
    
    print(f"\nSolved linear system results:")
    for el in solve_linear_system_Gauss(matrix, vector):
        print('\t', el)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--config",
        help="Path to config file",
        default="config.py"
    )
    args = parser.parse_args()

    file_path = Path(args.config)
    spec = importlib.util.spec_from_file_location("dynamic_config", file_path)
    config_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config_module)

    if not hasattr(config_module, "get_config"):
        raise AttributeError(f"File '{file_path}' is missing the 'get_config' function!")
    
    config_dict = config_module.get_config()
    config = ConfigSchema(**config_dict)

    main(config)
