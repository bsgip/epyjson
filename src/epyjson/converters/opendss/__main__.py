"""The command line tool: `python -m epyjson.converters.opendss <in.dss> <out.json>`."""

from .convert import from_dss_file


def main():
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Convert an OpenDSS circuit to e-JSON, after solving it in OpenDSS")
    parser.add_argument("infile")
    parser.add_argument("outfile")
    args = parser.parse_args()
    with open(args.outfile, "w") as f:
        json.dump(from_dss_file(args.infile), f, indent=2)


if __name__ == "__main__":
    main()
