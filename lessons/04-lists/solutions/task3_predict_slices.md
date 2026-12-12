# Task 3 solution
| Slice            | Result                           | Why                                                           |
|------------------|----------------------------------|---------------------------------------------------------------|
| `letters[2:5]`   | `['c', 'd', 'e']`                | Starts at index 2 and stops just before index 5               |
| `letters[:-2]`   | `['a', 'b', 'c', 'd', 'e', 'f']` | Everything except the last two items                          |
| `letters[-3:-1]` | `['f', 'g']`                     | Starts three from the end and stops just before the last item |
| `letters[1::3]`  | `['b', 'e', 'h']`                | Every third item, starting at index 1                         |
| `letters[4:5]`   | `['e']`                          | A list containing one item                                    |
| `letters[6:100]` | `['g', 'h']`                     | The slice just stops when it reaches the end of the list      |
| `letters[5:2]`   | `[]`                             | An empty list, because `start` is after `stop`                |
| `letters[::-3]`  | `['h', 'e', 'b']`                | Every third item, working backwards from the end              |

Note that:
- `letters[4:5]` gives the _list_ `['e']`, whereas `letters[4]` gives the _string_ `'e'`. A slice always gives you a list, even if it only contains one item (or none at all).
- `letters[6:100]` doesn't cause an `IndexError`, even though `letters[100]` would. Slices are much more forgiving than indexes: if you ask for more items than there are, Python gives you as many as it can.
- `letters[5:2]` doesn't count backwards. To go backwards, you need a negative step: `letters[5:2:-1]` gives `['f', 'e', 'd']`.
