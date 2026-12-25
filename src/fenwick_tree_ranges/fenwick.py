"""A Fenwick tree (Binary Indexed Tree) - built from scratch -
supports point updates and prefix-sum queries over an array of
numbers in O(log n) each, by storing at each index a partial sum
over a cleverly chosen range determined by that index's lowest set
bit, rather than either the raw array (O(n) prefix sums) or a full
segment tree (more nodes than necessary for sums specifically).

## Why each index stores the sum over a range sized by its lowest
set bit, not a fixed-size block

Index `i`'s lowest set bit (computed as `i & -i`) determines how
many elements its stored partial sum covers: an index like 8 (whose
lowest set bit is 8) covers a block of 8 elements, while an index
like 6 (lowest set bit 2) covers just 2. This specific, size-varying
scheme is what makes both `update` and `prefix_sum` take only
O(log n) steps - moving to the next relevant index means adding or
subtracting that same lowest-set-bit value, which changes the
range size by (at least) a factor of 2 each step, so at most
O(log n) indices are ever touched for either operation.

## Why `update` moves to larger indices (`i += i & -i`) while
`prefix_sum` moves to smaller ones (`i -= i & -i`)

An update at position `i` must propagate to every stored partial
sum whose covered range includes position `i` - those are
necessarily at indices *at or above* `i` in the tree's internal
numbering, so `update` walks upward. A prefix-sum query at position
`i`, by contrast, needs to add up a sequence of non-overlapping
blocks that together exactly cover `1..i` - greedily taking the
largest such block each time (by jumping to `i -= i & -i`) is what
assembles the full prefix from the fewest possible stored sums.

## Why indices are 1-based internally, not 0-based

The `i & -i` trick that this structure depends on relies on index
0 never appearing as a real position, since `0 & -0` is 0 and would
create an infinite loop in both `update` and `prefix_sum`. Using
1-based internal indexing (while still exposing a clean 0-based
public interface) sidesteps that degenerate case entirely rather
than special-casing it.
"""

from __future__ import annotations

__all__ = ["FenwickTree"]


class FenwickTree:
    """A Fenwick tree over `size` zero-initialized positions
    (0-indexed from the caller's perspective)."""

    def __init__(self, size):
        self.size = size
        self._tree = [0] * (size + 1)

    def update(self, index, delta):
        """Adds `delta` to the value at `index` (0-based)."""
        i = index + 1
        while i <= self.size:
            self._tree[i] += delta
            i += i & -i

    def prefix_sum(self, index):
        """Returns the sum of elements at positions `0..index`
        inclusive (0-based)."""
        i = index + 1
        total = 0
        while i > 0:
            total += self._tree[i]
            i -= i & -i
        return total

    def range_sum(self, start, end):
        """Returns the sum of elements at positions `start..end`
        inclusive (0-based)."""
        if start == 0:
            return self.prefix_sum(end)
        return self.prefix_sum(end) - self.prefix_sum(start - 1)

    @classmethod
    def from_list(cls, values):
        """Builds a Fenwick tree initialized with `values`."""
        tree = cls(len(values))
        for i, value in enumerate(values):
            tree.update(i, value)
        return tree
