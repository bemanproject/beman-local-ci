# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Tests for job execution."""

from beman_local_ci.lib.matrix import CIJob
from beman_local_ci.lib.runner import run_jobs


def test_invalid_job_does_not_stop_others(tmp_path, capsys):
    """Test that an invalid matrix entry only fails its own job."""
    jobs = [
        CIJob("gcc", "15", "c++26", "libstdc++-13", "Release.Default"),
        CIJob("clang", "17", "c++26", "libstdc++-13", "Release.Default"),
    ]

    assert run_jobs(jobs, tmp_path, build_jobs=1, dry_run=True) == 1

    output = capsys.readouterr().out
    assert "libstdc++-13 is not available for gcc" in output
    assert "Summary: 1 passed, 1 failed, 2 total" in output
