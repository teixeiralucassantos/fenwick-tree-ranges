import random

from fenwick_tree_ranges import FenwickTree


class TestFenwickTree:
    def test_prefix_sums_match_a_hand_computed_cumulative_total(self):
        values = [1, 2, 3, 4, 5]
        tree = FenwickTree.from_list(values)
        for i, expected in enumerate([1, 3, 6, 10, 15]):
            assert tree.prefix_sum(i) == expected

    def test_range_sum_matches_a_hand_computed_slice_total(self):
        tree = FenwickTree.from_list([1, 2, 3, 4, 5])
        assert tree.range_sum(1, 3) == 9

    def test_update_changes_subsequent_prefix_sums_correctly(self):
        values = [1, 2, 3, 4, 5]
        tree = FenwickTree.from_list(values)
        tree.update(2, 10)
        values[2] += 10
        total = 0
        for i, v in enumerate(values):
            total += v
            assert tree.prefix_sum(i) == total

    def test_matches_a_plain_list_reference_over_many_random_operations(self):
        """The strongest available correctness check: thousands of
        random updates, prefix-sum queries, and range-sum queries
        are mirrored against a plain Python list that recomputes
        sums directly with no shared logic, and the Fenwick tree's
        results must match exactly at every step."""
        rng = random.Random(11)
        n = 100
        arr = [0] * n
        tree = FenwickTree(n)

        for _ in range(3000):
            op = rng.choice(["update", "prefix", "range"])
            if op == "update":
                idx = rng.randint(0, n - 1)
                delta = rng.randint(-50, 50)
                arr[idx] += delta
                tree.update(idx, delta)
            elif op == "prefix":
                idx = rng.randint(0, n - 1)
                assert tree.prefix_sum(idx) == sum(arr[: idx + 1])
            else:
                a = rng.randint(0, n - 1)
                b = rng.randint(a, n - 1)
                assert tree.range_sum(a, b) == sum(arr[a : b + 1])
