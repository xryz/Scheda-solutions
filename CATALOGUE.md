# Catalogue

| solution | signature | source | tests |
|---|---|---|---|
| add | `int add(int a, int b)` | examples/add.c | 5 |
| add_to | `int add_to(int* p, int v)` | examples/pointerparam2.c | 3 |
| arr_sum | `int arr_sum(int a, int b)` | examples/arrays.c | 4 |
| both | `int both(int a, int b)` | examples/logic.c | 4 |
| bump | `void bump(int* p)` | examples/pointerparam.c | 3 |
| check_null | `int check_null(int a)` | examples/nullptr.c | 3 |
| clamp | `int clamp(int a)` | examples/ifelse.c | 6 |
| clamp3 | `int clamp3(int a)` | examples/ternary.c | 5 |
| countdown | `int countdown(int n)` | examples/dowhile.c | 4 |
| f | `int f(int a)` | examples/initdesig.c | 3 |
| fact | `int fact(int n)` | examples/fact.c | 4 |
| first_over | `int first_over(int n)` | examples/break.c | 5 |
| fnv_checksum | `fnv checksum(text: string) -> integer` | core showcase (byte/bitwise/wrap) | 4 |
| idiv | `int idiv(int a, int b)` | examples/div.c | 4 |
| imod | `int imod(int a, int b)` | examples/mod.c | 4 |
| kind | `int kind(int x)` | examples/switch.c | 4 |
| make_point | `struct Point make_point(int a)` | examples/structret.c | 3 |
| mix | `uint mix(uint a, uint b)` | examples/bits.c | 4 |
| mix_compound | `unsigned int mix(unsigned int a, unsigned int b)` | examples/compound.c | 4 |
| narrow | `int narrow(uint a)` | examples/cast.c | 4 |
| pick | `int pick(int x)` | examples/switchbreak.c | 4 |
| point_sum | `int point_sum(struct Point p)` | examples/structparam.c | 3 |
| ptr_swap_sum | `int ptr_swap_sum(int a, int b)` | examples/pointer.c | 3 |
| skip_three | `int skip_three(int n)` | examples/continue.c | 4 |
| sum | `int sum(int n)` | examples/forloop.c | 5 |
| sum_fields | `int sum_fields(int a, int b)` | examples/struct.c | 3 |
| sum_pt | `int sum_pt(int a)` | examples/initlist.c | 3 |
| toi | `int toi(double x)` | examples/castfloat.c | 4 |
| via_param_addr | `int via_param_addr(int a)` | examples/pointeraddr.c | 3 |
| wrapu | `uint wrapu(uint a)` | examples/wrapu.c | 3 |

Each entry lives in `solutions/<name>/`: `<name>.ct`, `PROVENANCE.md`, `tests.json`.
`entry.txt` (optional) names the ClearText function when the directory slug differs (e.g. `mix_compound` -> `mix`).

Showcase: `site/index.html` (run `python3 showcase.py` to rebuild).
