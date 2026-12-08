import random
from bb84 import measure, simulate

def test_matching_basis_recovers_bit():
    rng = random.Random(7)
    assert all(measure(bit, 0, 0, rng) == bit for bit in (0, 1))
    assert all(measure(bit, 1, 1, rng) == bit for bit in (0, 1))

def test_simulation_is_reproducible():
    assert simulate(2048, 0.0, random.Random(42)) == simulate(2048, 0.0, random.Random(42))

def test_sifted_rounds_are_bounded():
    sifted, sampled, qber = simulate(4096, 0.0, random.Random(42))
    assert 0 <= sampled <= sifted <= 4096
    assert qber == 0.0

def test_full_noise_flips_all_bits():
    sifted, sampled, qber = simulate(4096, 1.0, random.Random(42))
    assert sampled > 0
    assert qber == 1.0
