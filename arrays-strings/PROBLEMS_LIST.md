# 20 Array/String Problems That Cover 99% of Patterns

Do these **in order** — each builds on previous concepts.

---

## Pattern 1: Basic Traversal & Hash Maps

| # | Problem | Difficulty | Pattern | Why It Matters |
|---|---------|------------|---------|----------------|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | HashMap lookup | Most asked interview question ever |
| 2 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | HashSet | O(1) lookup pattern |
| 3 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Frequency count | Character counting pattern |
| 4 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Sorted key + HashMap | Grouping by signature |

---

## Pattern 2: Two Pointers

| # | Problem | Difficulty | Pattern | Why It Matters |
|---|---------|------------|---------|----------------|
| 5 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers (inward) | Basic two pointer |
| 6 | [Two Sum II (Sorted)](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | Two pointers (inward) | Sorted array optimization |
| 7 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | Sort + two pointers | Asked constantly at FAANG |
| 8 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Greedy two pointers | Non-obvious pointer movement |

---

## Pattern 3: Sliding Window

| # | Problem | Difficulty | Pattern | Why It Matters |
|---|---------|------------|---------|----------------|
| 9 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Track min so far | Foundation for sliding window |
| 10 | [Longest Substring Without Repeating](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Variable window + set | Classic sliding window |
| 11 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | Shrinking window + count | Master problem for windows |
| 12 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | Monotonic deque | Advanced window technique |

---

## Pattern 4: Prefix Sum & Subarray

| # | Problem | Difficulty | Pattern | Why It Matters |
|---|---------|------------|---------|----------------|
| 13 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | Kadane's algorithm | DP foundation, asked everywhere |
| 14 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Prefix/Suffix products | No division trick |
| 15 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Prefix sum + HashMap | Counting subarrays pattern |

---

## Pattern 5: In-Place & Array Manipulation

| # | Problem | Difficulty | Pattern | Why It Matters |
|---|---------|------------|---------|----------------|
| 16 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | Two pointer swap | In-place modification |
| 17 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | Medium | Reverse trick | O(1) space rotation |
| 18 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | Find pattern + swap | Tricky but common |

---

## Pattern 6: Intervals & Sorting

| # | Problem | Difficulty | Pattern | Why It Matters |
|---|---------|------------|---------|----------------|
| 19 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | Sort + merge | Interval problems foundation |
| 20 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | HashSet + expand | O(n) without sorting |

---

## Pattern Cheat Sheet

```
┌─────────────────────────────────────────────────────┐
│           WHICH PATTERN TO USE?                     │
├─────────────────────────────────────────────────────┤
│ "Find pair/triplet"        → Two Pointers / HashMap │
│ "Subarray/Substring"       → Sliding Window         │
│ "Contiguous sum"           → Prefix Sum / Kadane's  │
│ "In-place, O(1) space"     → Two Pointers / Swap    │
│ "Sorted array"             → Two Pointers / Binary  │
│ "Frequency/Count"          → HashMap                │
│ "Overlapping ranges"       → Sort + Merge           │
└─────────────────────────────────────────────────────┘
```

---

## Study Plan (2 Weeks)

| Day | Problems | Focus |
|-----|----------|-------|
| 1 | 1, 2 | HashMap basics |
| 2 | 3, 4 | Frequency counting |
| 3 | 5, 6 | Two pointers intro |
| 4 | 7, 8 | Two pointers advanced |
| 5 | 9, 10 | Sliding window intro |
| 6 | 11 | Hard sliding window (take your time) |
| 7 | 12 | Monotonic deque |
| 8 | 13, 14 | Kadane's + prefix/suffix |
| 9 | 15 | Prefix sum with HashMap |
| 10 | 16, 17 | In-place tricks |
| 11 | 18 | Next permutation |
| 12 | 19, 20 | Intervals + sequences |
| 13-14 | Redo failed ones | Solidify weak spots |

---

## Rules While Solving

1. **25 minutes max** before looking at hints
2. **Code without IDE help** — use plain text editor
3. **Explain out loud** while coding (interview practice)
4. **After solving**, always ask: *"Can I do better?"*
5. **Redo every problem** after 3-4 days
