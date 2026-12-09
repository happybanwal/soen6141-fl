# Manual review sheet

For each instance: is it a real bug, and do the ground-truth files look like where the bug was fixed? If NOT, add a line to data/excluded.tsv (instance_id<TAB>reason) and re-run sample_benchmark.py.

## Textualize__rich-3727
- Issue: [[BUG] `Syntax` wrapping doesn't account for padding](https://github.com/Textualize/rich/issues/3727)
- Fix PR: https://github.com/Textualize/rich/pull/3782
- Ground-truth files: rich/syntax.py
- Ground-truth functions: rich/syntax.py::Syntax.__init__, rich/syntax.py::Syntax.__rich_console__, rich/syntax.py::Syntax.__rich_measure__, rich/syntax.py::Syntax._get_syntax, rich/syntax.py::Syntax.guess_lexer
- File named in issue: no

## Textualize__rich-3609
- Issue: [[BUG] Panel docstring says the "box" parameter is optional, when it is not](https://github.com/Textualize/rich/issues/3609)
- Fix PR: https://github.com/Textualize/rich/pull/3610
- Ground-truth files: rich/panel.py
- Ground-truth functions: (module-level change)
- File named in issue: no

## Textualize__rich-3881
- Issue: [[BUG] PromptBase.on_validate_error should explicitly enable markup](https://github.com/Textualize/rich/issues/3881)
- Fix PR: https://github.com/Textualize/rich/pull/3882
- Ground-truth files: rich/prompt.py
- Ground-truth functions: rich/prompt.py::PromptBase.on_validate_error
- File named in issue: no

## Textualize__rich-3729
- Issue: [[BUG] Incorrect type hint for `RichHandler.tracebacks_code_width`](https://github.com/Textualize/rich/issues/3729)
- Fix PR: https://github.com/Textualize/rich/pull/3731
- Ground-truth files: rich/logging.py
- Ground-truth functions: rich/logging.py::RichHandler.__init__
- File named in issue: YES

## Textualize__rich-4041
- Issue: [`FileProxy.isatty()` always returns `False` instead of delegating to the proxied file](https://github.com/Textualize/rich/issues/4041)
- Fix PR: https://github.com/Textualize/rich/pull/4077
- Ground-truth files: rich/file_proxy.py
- Ground-truth functions: rich/file_proxy.py::FileProxy.fileno
- File named in issue: no

## Textualize__rich-3888
- Issue: [[BUG] Typing of highlighter needs improvement](https://github.com/Textualize/rich/issues/3888)
- Fix PR: https://github.com/Textualize/rich/pull/3939
- Ground-truth files: rich/highlighter.py
- Ground-truth functions: (module-level change)
- File named in issue: no

## Textualize__rich-3706
- Issue: [[DOC BUG] `rich.progress.track()` documentation uses "sequence" instead of "iterable"](https://github.com/Textualize/rich/issues/3706)
- Fix PR: https://github.com/Textualize/rich/pull/3775
- Ground-truth files: rich/progress.py
- Ground-truth functions: rich/progress.py::Progress.track, rich/progress.py::track
- File named in issue: no

## Textualize__rich-3644
- Issue: [[BUG] [TYPING] Live class __enter__ method return type improperly annotated as "Live" instead of typing.Self](https://github.com/Textualize/rich/issues/3644)
- Fix PR: https://github.com/Textualize/rich/pull/3783
- Ground-truth files: rich/live.py
- Ground-truth functions: rich/live.py::Live.__enter__
- File named in issue: no

## Textualize__rich-3838
- Issue: [[BUG] Background color carries over onto the following line when soft wrapping is enabled.](https://github.com/Textualize/rich/issues/3838)
- Fix PR: https://github.com/Textualize/rich/pull/3938
- Ground-truth files: rich/console.py, rich/segment.py
- Ground-truth functions: rich/console.py::Console.print
- File named in issue: no

## Textualize__rich-3841
- Issue: [[BUG] Trailing background color is trimmed when soft wrapping is enabled](https://github.com/Textualize/rich/issues/3841)
- Fix PR: https://github.com/Textualize/rich/pull/3937
- Ground-truth files: rich/text.py
- Ground-truth functions: rich/text.py::Text.__rich_console__, rich/text.py::Text.wrap
- File named in issue: no

## Textualize__rich-3897
- Issue: [[BUG] Variation Selector U+FE0F not accounted for in cell width calculation](https://github.com/Textualize/rich/issues/3897)
- Fix PR: https://github.com/Textualize/rich/pull/3930
- Ground-truth files: rich/__main__.py, rich/cells.py
- Ground-truth functions: rich/cells.py::cached_cell_len, rich/cells.py::cell_len, rich/cells.py::chop_cells, rich/cells.py::get_character_cell_size, rich/cells.py::set_cell_size
- File named in issue: no

## Textualize__rich-3943
- Issue: [[BUG] Certain Nerd Fonts are considered as double characters (they are not)](https://github.com/Textualize/rich/issues/3943)
- Fix PR: https://github.com/Textualize/rich/pull/3944
- Ground-truth files: rich/cells.py
- Ground-truth functions: rich/cells.py::get_character_cell_size
- File named in issue: no

## psf__black-4629
- Issue: [failed to format a file with a with-statement and a named-expression](https://github.com/psf/black/issues/4629)
- Fix PR: https://github.com/psf/black/pull/4630
- Ground-truth files: src/black/linegen.py
- Ground-truth functions: src/black/linegen.py::maybe_make_parens_invisible_in_atom
- File named in issue: no

## psf__black-4625
- Issue: [crash while formatting a delete statement with given line length](https://github.com/psf/black/issues/4625)
- Fix PR: https://github.com/psf/black/pull/4628
- Ground-truth files: src/black/parsing.py
- Ground-truth functions: src/black/parsing.py::_stringify_ast
- File named in issue: no

## psf__black-4642
- Issue: [internal error while formatting with-statement with tuple and none tuple argument](https://github.com/psf/black/issues/4642)
- Fix PR: https://github.com/psf/black/pull/4646
- Ground-truth files: src/black/linegen.py, src/black/nodes.py
- Ground-truth functions: src/black/linegen.py::maybe_make_parens_invisible_in_atom, src/black/nodes.py::furthest_ancestor_with_last_leaf
- File named in issue: no

## psf__black-4733
- Issue: [Internal error: producing different code on second pass of the formatter](https://github.com/psf/black/issues/4733)
- Fix PR: https://github.com/psf/black/pull/5130
- Ground-truth files: src/black/linegen.py
- Ground-truth functions: src/black/linegen.py::run_transformer, src/black/linegen.py::transform_line._rhs
- File named in issue: no

## psf__black-4740
- Issue: [Bug: fails to properly format constrained generics with new 3.12 syntax](https://github.com/psf/black/issues/4740)
- Fix PR: https://github.com/psf/black/pull/4777
- Ground-truth files: src/black/linegen.py, src/black/mode.py
- Ground-truth functions: src/black/linegen.py::left_hand_split
- File named in issue: no

## psf__black-5328
- Issue: [Formatting a dictionary with a long string and type ignore fails on --unstable](https://github.com/psf/black/issues/5328)
- Fix PR: https://github.com/psf/black/pull/5329
- Ground-truth files: src/black/trans.py
- Ground-truth functions: src/black/trans.py::StringParenWrapper.do_transform
- File named in issue: no

## psf__black-5474
- Issue: [Check passes on unformatted file after running with line ranges](https://github.com/psf/black/issues/5474)
- Fix PR: https://github.com/psf/black/pull/5476
- Ground-truth files: src/black/__init__.py
- Ground-truth functions: src/black/__init__.py::reformat_one
- File named in issue: YES

## psf__black-5541
- Issue: [black --check exits 0 and prints All done when a multi file run is interrupted](https://github.com/psf/black/issues/5541)
- Fix PR: https://github.com/psf/black/pull/5542
- Ground-truth files: src/black/concurrency.py
- Ground-truth functions: src/black/concurrency.py::cancel, src/black/concurrency.py::schedule_formatting
- File named in issue: YES

## psf__black-5460
- Issue: [Black changes the value of a docstring containing a form feed](https://github.com/psf/black/issues/5460)
- Fix PR: https://github.com/psf/black/pull/5461
- Ground-truth files: src/black/strings.py
- Ground-truth functions: src/black/strings.py::lines_with_leading_tabs_expanded
- File named in issue: no

## psf__black-4730
- Issue: [`# fmt: skip` ignored inside multi-part if-clause](https://github.com/psf/black/issues/4730)
- Fix PR: https://github.com/psf/black/pull/4903
- Ground-truth files: src/black/comments.py
- Ground-truth functions: src/black/comments.py::_generate_ignored_nodes_from_fmt_skip, src/black/comments.py::_handle_regular_fmt_block
- File named in issue: no

## psf__black-5397
- Issue: [Paired `fmt: skip` directives make a valid parenthesized if header fail to format](https://github.com/psf/black/issues/5397)
- Fix PR: https://github.com/psf/black/pull/5401
- Ground-truth files: src/black/comments.py
- Ground-truth functions: src/black/comments.py::_handle_regular_fmt_block, src/black/comments.py::_handle_regular_fmt_block.stringify_node
- File named in issue: no

## psf__black-5187
- Issue: [INTERNAL ERROR crash; syntax error in log](https://github.com/psf/black/issues/5187)
- Fix PR: https://github.com/psf/black/pull/5189
- Ground-truth files: src/black/comments.py, src/black/linegen.py
- Ground-truth functions: src/black/comments.py::_handle_comment_only_fmt_block, src/black/linegen.py::LineGenerator.visit_STANDALONE_COMMENT
- File named in issue: no

## pydantic__pydantic-12543
- Issue: [Make a shallow copy of the root type when using `model_copy()` on `RootModel`](https://github.com/pydantic/pydantic/issues/12543)
- Fix PR: https://github.com/pydantic/pydantic/pull/12679
- Ground-truth files: pydantic/root_model.py
- Ground-truth functions: pydantic/root_model.py::RootModel.__copy__
- File named in issue: no

## pydantic__pydantic-13077
- Issue: [`model_copy(deep=True, update=...)` unnecessarily deepcopies fields that will be replaced by `update`](https://github.com/pydantic/pydantic/issues/13077)
- Fix PR: https://github.com/pydantic/pydantic/pull/13087
- Ground-truth files: pydantic/main.py
- Ground-truth functions: pydantic/main.py::BaseModel.model_copy
- File named in issue: YES

## pydantic__pydantic-13450
- Issue: [Experimental pipeline: `Interval` bounds of zero are silently dropped](https://github.com/pydantic/pydantic/issues/13450)
- Fix PR: https://github.com/pydantic/pydantic/pull/13452
- Ground-truth files: pydantic/experimental/pipeline.py
- Ground-truth functions: pydantic/experimental/pipeline.py::_apply_constraint
- File named in issue: YES

## pydantic__pydantic-12576
- Issue: [Do not make `PydanticUserError` a `TypeError` subclass](https://github.com/pydantic/pydantic/issues/12576)
- Fix PR: https://github.com/pydantic/pydantic/pull/12579
- Ground-truth files: pydantic/errors.py
- Ground-truth functions: (module-level change)
- File named in issue: no

## pydantic__pydantic-11454
- Issue: [AssertionError for the mypy plugin if type variables are defined before their bound](https://github.com/pydantic/pydantic/issues/11454)
- Fix PR: https://github.com/pydantic/pydantic/pull/14027
- Ground-truth files: pydantic/mypy.py
- Ground-truth functions: pydantic/mypy.py::PydanticModelTransformer.transform
- File named in issue: no

## pydantic__pydantic-12492
- Issue: [Duplicated models in JSON schema generation](https://github.com/pydantic/pydantic/issues/12492)
- Fix PR: https://github.com/pydantic/pydantic/pull/12494
- Ground-truth files: pydantic/json_schema.py
- Ground-truth functions: pydantic/json_schema.py::_DefinitionsRemapping.from_prioritized_choices
- File named in issue: no

## pydantic__pydantic-12845
- Issue: [`validate_as` doesn't accept Pydantic's own `Annotated` types (`NewPath`, `FilePath`, etc.)](https://github.com/pydantic/pydantic/issues/12845)
- Fix PR: https://github.com/pydantic/pydantic/pull/12846
- Ground-truth files: pydantic/experimental/pipeline.py
- Ground-truth functions: pydantic/experimental/pipeline.py::_Pipeline.validate_as
- File named in issue: YES

## pydantic__pydantic-12754
- Issue: [generated json schema is non-deterministic when field default is a non empty set](https://github.com/pydantic/pydantic/issues/12754)
- Fix PR: https://github.com/pydantic/pydantic/pull/12760
- Ground-truth files: pydantic/json_schema.py
- Ground-truth functions: pydantic/json_schema.py::GenerateJsonSchema.default_schema
- File named in issue: no

## pydantic__pydantic-13716
- Issue: [validate_by_alias=False still produces a validation JSON schema keyed by the alias](https://github.com/pydantic/pydantic/issues/13716)
- Fix PR: https://github.com/pydantic/pydantic/pull/13717
- Ground-truth files: pydantic/json_schema.py
- Ground-truth functions: pydantic/json_schema.py::GenerateJsonSchema._get_alias_name
- File named in issue: no

## pydantic__pydantic-12446
- Issue: [Memory leak in model_rebuild(force=True)](https://github.com/pydantic/pydantic/issues/12446)
- Fix PR: https://github.com/pydantic/pydantic/pull/12689
- Ground-truth files: pydantic/_internal/_model_construction.py, pydantic/main.py, pydantic/plugin/_schema_validator.py
- Ground-truth functions: pydantic/_internal/_model_construction.py::complete_model_class, pydantic/main.py::BaseModel.model_rebuild, pydantic/plugin/_schema_validator.py::PluggableSchemaValidator.__init__, pydantic/plugin/_schema_validator.py::create_schema_validator
- File named in issue: no

## pydantic__pydantic-12521
- Issue: [deep-copying `MISSING` crashes in `BaseModel.model_construct()` and `BaseModel.__deepcopy__()` (TypeError: Cannot pickle 'Sentinel' object)](https://github.com/pydantic/pydantic/issues/12521)
- Fix PR: https://github.com/pydantic/pydantic/pull/12522
- Ground-truth files: pydantic/_internal/_utils.py
- Ground-truth functions: pydantic/_internal/_utils.py::smart_deepcopy
- File named in issue: YES

## pydantic__pydantic-12813
- Issue: [model_construct() can leave __pydantic_private__ unset when model_post_init is user-defined, causing pickle.dumps() to crash in BaseModel.__getstate__](https://github.com/pydantic/pydantic/issues/12813)
- Fix PR: https://github.com/pydantic/pydantic/pull/12816
- Ground-truth files: pydantic/main.py
- Ground-truth functions: pydantic/main.py::BaseModel.model_construct
- File named in issue: no

## pytest-dev__pytest-14492
- Issue: [Code.getargs: CO_VARARGS/CO_VARKEYWORDS bit flags treated as counts, local vars leak into argument list](https://github.com/pytest-dev/pytest/issues/14492)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14535
- Ground-truth files: src/_pytest/_code/code.py
- Ground-truth functions: src/_pytest/_code/code.py::Code.getargs
- File named in issue: YES

## pytest-dev__pytest-13895
- Issue: [pytest 9.0 errors instead of skipping when `unittest.SkipTest` is raised](https://github.com/pytest-dev/pytest/issues/13895)
- Fix PR: https://github.com/pytest-dev/pytest/pull/13912
- Ground-truth files: src/_pytest/unittest.py
- Ground-truth functions: (module-level change)
- File named in issue: no

## pytest-dev__pytest-13885
- Issue: [Fixture executed even if all tests are skipped](https://github.com/pytest-dev/pytest/issues/13885)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14210
- Ground-truth files: src/_pytest/unittest.py
- Ground-truth functions: src/_pytest/unittest.py::UnitTestCase.collect
- File named in issue: no

## pytest-dev__pytest-14619
- Issue: [Spurious comma in `parametrize` causes obfuscated crash](https://github.com/pytest-dev/pytest/issues/14619)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14978
- Ground-truth files: src/_pytest/mark/structures.py
- Ground-truth functions: src/_pytest/mark/structures.py::ParameterSet._for_parametrize
- File named in issue: YES

## pytest-dev__pytest-13893
- Issue: [Final removal of pytest 9 removed features](https://github.com/pytest-dev/pytest/issues/13893)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14299
- Ground-truth files: src/_pytest/warning_types.py, src/_pytest/warnings.py, src/pytest/__init__.py
- Ground-truth functions: src/_pytest/warnings.py::catch_warnings_for_item
- File named in issue: no

## pytest-dev__pytest-14161
- Issue: [Monkeypatch raising having no effect at tear down](https://github.com/pytest-dev/pytest/issues/14161)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14209
- Ground-truth files: src/_pytest/monkeypatch.py
- Ground-truth functions: src/_pytest/monkeypatch.py::MonkeyPatch.setattr
- File named in issue: YES

## pytest-dev__pytest-14700
- Issue: [`line is not None` assertion in reports.py failing in `jaraco.test`, since pytest 8.4, on Python 3.12](https://github.com/pytest-dev/pytest/issues/14700)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14702
- Ground-truth files: src/_pytest/doctest.py
- Ground-truth functions: src/_pytest/doctest.py::DoctestModule.collect.MockAwareDocTestFinder._find_lineno
- File named in issue: no

## pytest-dev__pytest-15005
- Issue: [pytest.approx returns False for in-tolerance finite Decimal values above the float range](https://github.com/pytest-dev/pytest/issues/15005)
- Fix PR: https://github.com/pytest-dev/pytest/pull/15006
- Ground-truth files: src/_pytest/approx.py, src/_pytest/warning_types.py, src/pytest/__init__.py
- Ground-truth functions: src/_pytest/approx.py::ApproxDecimal.__repr__, src/_pytest/approx.py::ApproxMapping._repr_compare, src/_pytest/approx.py::ApproxNumpy._repr_compare, src/_pytest/approx.py::ApproxNumpy._yield_comparisons, src/_pytest/approx.py::ApproxScalar.__eq__, src/_pytest/approx.py::ApproxScalar.__repr__, src/_pytest/approx.py::ApproxScalar.tolerance, src/_pytest/approx.py::ApproxSequenceLike._repr_compare, src/_pytest/approx.py::_is_bool, src/_pytest/approx.py::approx
- File named in issue: YES

## pytest-dev__pytest-14456
- Issue: [_as_numpy_array: hasattr uses string literal 'obj' instead of variable](https://github.com/pytest-dev/pytest/issues/14456)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14480
- Ground-truth files: src/_pytest/python_api.py
- Ground-truth functions: src/_pytest/python_api.py::_as_numpy_array
- File named in issue: YES

## pytest-dev__pytest-13910
- Issue: [argparse UserWarning after updating to pytest 9.0.0](https://github.com/pytest-dev/pytest/issues/13910)
- Fix PR: https://github.com/pytest-dev/pytest/pull/13927
- Ground-truth files: src/_pytest/config/argparsing.py
- Ground-truth functions: src/_pytest/config/argparsing.py::Parser.parse_known_and_unknown_args
- File named in issue: YES

## pytest-dev__pytest-14638
- Issue: [pytest.toml without section header leads to silently ignored options](https://github.com/pytest-dev/pytest/issues/14638)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14646
- Ground-truth files: src/_pytest/config/findpaths.py
- Ground-truth functions: src/_pytest/config/findpaths.py::load_config_dict_from_file
- File named in issue: no

## pytest-dev__pytest-13431
- Issue: [ParameterSet is private](https://github.com/pytest-dev/pytest/issues/13431)
- Fix PR: https://github.com/pytest-dev/pytest/pull/15193
- Ground-truth files: src/_pytest/mark/structures.py, src/pytest/__init__.py
- Ground-truth functions: src/_pytest/mark/structures.py::ParameterSet.extract_from, src/_pytest/mark/structures.py::ParameterSet.param
- File named in issue: no
