# Worked examples (gemma-4-31b-it, fair bugs, Search+Read right at rank 1, baseline not)

22 candidate bugs found.


## psf__black-5536  (psf/black, 49 source files, reported 2026-10-13)

**Issue title:** Lambda becomes a tuple when its default has a standalone comment

**Issue body (first 600 chars):** **Describe the bug** black can turn a lambda into a tuple. if a lambda default has a comment on its own line and the lambda sits inside parentheses that have a comment after the opening paren then black adds a comma after the lambda body **To Reproduce** For example, take this code: ```python handler = ( # comment lambda x=( # comment 1, ): x ) ``` And run it with these arguments: ```sh $ black file.py ``` The resulting error is: > cannot format file.py: INTERNAL ERROR: Black 26.10.1 on Python (CPython) 3.12.14 produced code that is not equivalent to the source with `--fast` the file gets writ

**Real fix:** files ['src/black/linegen.py', 'src/black/lines.py', 'src/black/nodes.py']; functions ['src/black/linegen.py::delimiter_split', 'src/black/lines.py::Line.append']

| Technique | Top file | Right? | Top function | Right? | Error |
|---|---|---|---|---|---|
| Baseline | `src/black/brackets.py` | no | `src/black/brackets.py::delimiter_split` | no |  |
| Search (A) | `src/black/linegen.py` | yes | `src/black/linegen.py::_ensure_trailing_comma` | no |  |
| Read (A/D) | `src/black/formatter.py` | no | `src/black/formatter.py::delimiter_split` | no |  |
| Search + Read (composed) | `src/black/linegen.py` | yes | `src/black/linegen.py::delimiter_split` | yes |  |

Search+Read step 1 picked files ['src/black/linegen.py'], step-1 top function `src/black/linegen.py::_ensure_trailing_comma`


## sympy__sympy-30330  (sympy/sympy, 857 source files, reported 2026-08-24)

**Issue title:** subresultants_pg / modified_subresultants_pg crash with TypeError: Invalid NaN comparison when q | p

**Issue body (first 600 chars):** Reading the subresultant implementations in \`sympy.polys.subresultants_qq_zz\` while auditing them against \`polytools.subresultants\`, I found that the Pell-Gordon (pg) variants crash whenever a pseudo-remainder is identically zero. \`\`\`python >>> from sympy import symbols, Rational >>> from sympy.polys.subresultants_qq_zz import ( ... subresultants_pg, modified_subresultants_pg) >>> x = symbols('x') >>> p = 4*x**3 + 3*x**2 + x + 2 >>> q = x + 1 >>> p.subs(x, -1) 0 # q | p >>> subresultants_pg(p, q, x) Traceback (most recent call call): ... TypeError: Invalid NaN comparison >>> modified_su

**Real fix:** files ['sympy/polys/subresultants_qq_zz.py']; functions ['sympy/polys/subresultants_qq_zz.py::modified_subresultants_pg']

| Technique | Top file | Right? | Top function | Right? | Error |
|---|---|---|---|---|---|
| Baseline | `-` | no | `-` | no | over_cap |
| Search (A) | `sympy/polys/subresultants_qq_zz.py` | yes | `sympy/polys/subresultants_qq_zz.py::subresultants_pg` | no |  |
| Read (A/D) | `-` | no | `-` | no | over_cap |
| Search + Read (composed) | `sympy/polys/subresultants_qq_zz.py` | yes | `sympy/polys/subresultants_qq_zz.py::modified_subresultants_pg` | yes |  |

Search+Read step 1 picked files ['sympy/polys/subresultants_qq_zz.py'], step-1 top function `sympy/polys/subresultants_qq_zz.py::subresultants_pg`


## sympy__sympy-30588  (sympy/sympy, 860 source files, reported 2026-09-25)

**Issue title:** acot(-x) and acoth(-x) evaluate to -acot(x) and -acoth(x), which is wrong at x = 0

**Issue body (first 600 chars):** `acot(-x).subs(x, 0)` should be equal to `acot(0)`. Same with `acoth(-x).subs(x, 0)` and `acoth(0)`. ```python >>> from sympy import symbols, acot, acoth >>> x = symbols('x') >>> acot(-x) -acot(x) >>> acot(-x).subs(x, 0), acot(0) (-pi/2, pi/2) >>> acoth(-x) -acoth(x) >>> acoth(-x).subs(x, 0), acoth(0) (-I*pi/2, I*pi/2) ```

**Real fix:** files ['sympy/functions/elementary/hyperbolic.py', 'sympy/functions/elementary/trigonometric.py']; functions ['sympy/functions/elementary/hyperbolic.py::acoth.eval', 'sympy/functions/elementary/trigonometric.py::acot.eval']

| Technique | Top file | Right? | Top function | Right? | Error |
|---|---|---|---|---|---|
| Baseline | `-` | no | `-` | no | over_cap |
| Search (A) | `sympy/functions/elementary/trigonometric.py` | yes | `sympy/functions/elementary/trigonometric.py::acot.eval` | yes |  |
| Read (A/D) | `-` | no | `-` | no | over_cap |
| Search + Read (composed) | `sympy/functions/elementary/trigonometric.py` | yes | `sympy/functions/elementary/trigonometric.py::acot.eval` | yes |  |

Search+Read step 1 picked files ['sympy/functions/elementary/trigonometric.py', 'sympy/functions/elementary/hyperbolic.py'], step-1 top function `sympy/functions/elementary/trigonometric.py::acot.eval`


## pydantic__pydantic-12543  (pydantic/pydantic, 114 source files, reported 2025-11-18)

**Issue title:** Make a shallow copy of the root type when using `model_copy()` on `RootModel`

**Issue body (first 600 chars):** ### Initial Checks - [x] I confirm that I'm using Pydantic V2 ### Description When attempting to copy a RootModel type the root is not copied but rather the same instance as the original. I would expect the new root to be a shallow copy of the original root. ### Example Code ```Python from pydantic import RootModel list_1 = RootModel[list[int]]([1, 2, 3]) list_2 = list_1.model_copy() assert list_1.root is not list_2.root ``` ### Python, Pydantic & OS Version ```Text pydantic version: 2.11.7 pydantic-core version: 2.33.2 pydantic-core build: profile=release pgo=false python version: 3.10.18 (ma

**Real fix:** files ['pydantic/root_model.py']; functions ['pydantic/root_model.py::RootModel.__copy__']

| Technique | Top file | Right? | Top function | Right? | Error |
|---|---|---|---|---|---|
| Baseline | `pydantic/root_model.py` | yes | `pydantic/root_model.py::RootModel.model_copy` | no |  |
| Search (A) | `pydantic/root_model.py` | yes | `pydantic/main.py::BaseModel.model_copy` | no |  |
| Read (A/D) | `pydantic/root_model.py` | yes | `pydantic/root_model.py::RootModel.__copy__` | yes |  |
| Search + Read (composed) | `pydantic/root_model.py` | yes | `pydantic/root_model.py::RootModel.__copy__` | yes |  |

Search+Read step 1 picked files ['pydantic/root_model.py', 'pydantic/main.py'], step-1 top function `pydantic/main.py::BaseModel.model_copy`


## matplotlib__matplotlib-32143  (matplotlib/matplotlib, 258 source files, reported 2026-07-30)

**Issue title:** [Bug]: tiny plot window opens with wxPython 4.3

**Issue body (first 600 chars):** ### Bug summary This simple example demonstrates the problem with the plotting window being tiny (and requiring resizing to see anything) with wxPython 4.3 (and 4.3.1). Rolling back to wxPython 4.2.5 makes the problem go away. I tried to reproduce this with a simple wxPython app, but was not able to. ### Code for reproduction ```Python x = [1, 2, 3, 4, 5] y = [1, 4, 9, 16, 25] plt.plot(x, y) plt.show() ``` ### Actual outcome <img width="132" height="131" alt="Image" src="https://github.com/user-attachments/assets/71f265dc-dfb0-4dff-b9f2-3817eae51429" /> ### Expected outcome <img width="512" he

**Real fix:** files ['lib/matplotlib/backends/backend_wx.py']; functions ['lib/matplotlib/backends/backend_wx.py::FigureFrameWx.__init__']

| Technique | Top file | Right? | Top function | Right? | Error |
|---|---|---|---|---|---|
| Baseline | `lib/matplotlib/backends/backend_wx.py` | yes | `lib/matplotlib/backends/backend_wx.py::FigureManagerWx.__init__` | no |  |
| Search (A) | `lib/matplotlib/backends/backend_wx.py` | yes | `lib/matplotlib/backends/backend_wx.py::RendererWx.get_canvas_width_height` | no |  |
| Read (A/D) | `lib/matplotlib/backends/backend_wx.py` | yes | `lib/matplotlib/backends/backend_wx.py::FigureFrameWx.__init__` | yes |  |
| Search + Read (composed) | `lib/matplotlib/backends/backend_wx.py` | yes | `lib/matplotlib/backends/backend_wx.py::FigureFrameWx.__init__` | yes |  |

Search+Read step 1 picked files ['lib/matplotlib/backends/backend_wx.py'], step-1 top function `lib/matplotlib/backends/backend_wx.py::RendererWx.get_canvas_width_height`

