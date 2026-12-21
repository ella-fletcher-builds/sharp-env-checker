from env_checker.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_4d136a():
    raw = [" prism ", "delta\n", "  ", "vertex"]
    assert process_data(raw) == ["prism", "delta", "vertex"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
