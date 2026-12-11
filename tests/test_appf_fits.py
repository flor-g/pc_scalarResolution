"""Appendix F's batched fits against the per-item ones (refactoring.md §8, phase 4).

`class_profiles` computes `profile_of` for every item of a class at once. It is required to
give the same profiles bit for bit, so that every R^2, every located fit and every band of
Appendix F is unchanged: the golden-section search and the bands compare R^2 values, and a
last-bit change could move a comparison.

Run: python -m pytest tests/test_appf_fits.py, or python tests/test_appf_fits.py.
"""

import math
import os
import sys

import pytest

from pcsr.network import default_network
from pcsr.reports import appf_xiang as F


@pytest.fixture(scope="module", autouse=True)
def network():
    F.evaluation_network = default_network()


@pytest.mark.parametrize("level", ["q_lit", "tempered", "model"])
@pytest.mark.parametrize("prior", F.PRIORS_F)
def test_class_profiles_equal_profile_of(level, prior):
    lams = [4.0, 37.3, 512.0, 1024.0, math.exp(3.0 + 2.0 * (math.sqrt(5.0) - 1.0) / 2.0)]
    for cls in F.CLASSES_F:
        for img_type in (None, "shape", "artifact"):
            for n in (4, 7, 16, 43, 128):
                for lam in lams:
                    batch = F.class_profiles(cls, n, lam, level, img_type, prior)
                    keys = F.by_class(cls, img_type)
                    assert list(batch) == keys
                    for k in keys:
                        single = F.profile_of(k, n, lam, level, prior)
                        assert batch[k] == single, (cls, img_type, n, lam, level, prior, k)


if __name__ == "__main__":
    sys.exit(pytest.main([os.path.abspath(__file__), "-q"]))
