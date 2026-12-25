# fenwick-tree-ranges

A Fenwick tree (Binary Indexed Tree) - built entirely from scratch -
supports point updates and prefix-sum queries over an array of
numbers in O(log n) each, by storing at each index a partial sum
over a cleverly chosen range determined by that index's lowest set
bit.

## Decisions worth knowing

- **Each index stores the sum over a range sized by its lowest set
  bit, not a fixed-size block**: `i & -i` determines how many
  elements an index's partial sum covers - this specific, size-
  varying scheme is what makes both `update` and `prefix_sum` take
  only O(log n) steps, since moving to the next relevant index
  changes the covered range size by at least a factor of 2.
- **`update` moves to larger indices while `prefix_sum` moves to
  smaller ones**: an update must propagate to every stored sum
  whose range includes that position (indices at or above it), while
  a prefix query assembles `1..i` from the largest non-overlapping
  blocks available, found by repeatedly jumping to smaller indices.
- **Indices are 1-based internally, not 0-based**: the `i & -i`
  trick depends on index 0 never appearing, since `0 & -0` is 0 and
  would loop forever - 1-based internal indexing sidesteps that
  degenerate case while still exposing a clean 0-based public API.

## Usage

```python
from fenwick_tree_ranges import FenwickTree

tree = FenwickTree.from_list([1, 2, 3, 4, 5])
tree.update(2, 10)       # add 10 at index 2
tree.prefix_sum(4)       # sum of indices 0..4
tree.range_sum(1, 3)     # sum of indices 1..3
```

## Tests

`pytest` (4 tests, including 3000 randomized operations) plus an
end-to-end demo: a year of daily sales data with range-sum queries
interleaved with a correction update.

- `test_matches_a_plain_list_reference_over_many_random_operations`
  is the strongest available correctness check - thousands of
  random updates and queries are mirrored against a plain Python
  list that recomputes sums directly with no shared logic, and the
  results must match exactly at every step.

## Known limitations

- Supports only point updates and range-sum queries; it does not
  support range updates (adding a delta to an entire range at
  once) without the usual difference-array extension, which isn't
  implemented here.
- The tree's size is fixed at construction; growing it requires
  building a new, larger tree.
