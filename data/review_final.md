# Manual review sheet (new and old bugs)

Is it a real bug, and do the ground-truth files look like where it was fixed? If NOT, add `instance_id<TAB>reason` to data/excluded.tsv and re-run this script.

## Textualize__rich-3871  (2025+)
- Issue: [[BUG] Table padding is miscalculated in first column](https://github.com/Textualize/rich/issues/3871)
- Fix PR: https://github.com/Textualize/rich/pull/3935
- Ground-truth files: rich/table.py
- Ground-truth functions: rich/table.py::Table.__rich_console__, rich/table.py::Table._calculate_column_widths, rich/table.py::Table._get_padding_width, rich/table.py::Table._measure_column, rich/table.py::Table._render

## Textualize__rich-3740  (2025+)
- Issue: [[BUG] test_assemble_meta fails with Python 3.14.0b1](https://github.com/Textualize/rich/issues/3740)
- Fix PR: https://github.com/Textualize/rich/pull/4075
- Ground-truth files: rich/console.py
- Ground-truth functions: rich/console.py::Console.print, rich/console.py::Console.save_text

## Textualize__rich-3796  (2025+)
- Issue: [[BUG] Live with empty render leaves behind a spurious newline](https://github.com/Textualize/rich/issues/3796)
- Fix PR: https://github.com/Textualize/rich/pull/3934
- Ground-truth files: rich/live.py, rich/live_render.py
- Ground-truth functions: rich/live.py::Live.stop

## Textualize__rich-4038  (2025+)
- Issue: [[BUG] `TableDataElement.on_text` clobbers syntax-highlight spans for inline code](https://github.com/Textualize/rich/issues/4038)
- Fix PR: https://github.com/Textualize/rich/pull/4079
- Ground-truth files: rich/markdown.py
- Ground-truth functions: rich/markdown.py::TableDataElement.on_text

## pydantic__pydantic-13991  (2025+)
- Issue: [Parametrized generic models no longer resolvable by `__module__`/`__qualname__` (pickle fails) since 2.14.0](https://github.com/pydantic/pydantic/issues/13991)
- Fix PR: https://github.com/pydantic/pydantic/pull/13994
- Ground-truth files: pydantic/_internal/_generics.py
- Ground-truth functions: pydantic/_internal/_generics.py::create_generic_submodel

## pydantic__pydantic-12812  (2025+)
- Issue: [Stdlib dataclass custom docstrings suppressed from JSON schema description](https://github.com/pydantic/pydantic/issues/12812)
- Fix PR: https://github.com/pydantic/pydantic/pull/12815
- Ground-truth files: pydantic/json_schema.py
- Ground-truth functions: pydantic/json_schema.py::GenerateJsonSchema._update_class_schema, pydantic/json_schema.py::GenerateJsonSchema.dataclass_schema

## pydantic__pydantic-13115  (2025+)
- Issue: [Mypy plugin: create_model fails to resolve inheritance when __base__=cls is used in a @classmethod](https://github.com/pydantic/pydantic/issues/13115)
- Fix PR: https://github.com/pydantic/pydantic/pull/13146
- Ground-truth files: pydantic/mypy.py
- Ground-truth functions: pydantic/mypy.py::PydanticPlugin._pydantic_create_model_callback

## pytest-dev__pytest-13974  (2025+)
- Issue: ["duplicate parametrization" errors with pytest dev](https://github.com/pytest-dev/pytest/issues/13974)
- Fix PR: https://github.com/pytest-dev/pytest/pull/13976
- Ground-truth files: src/_pytest/fixtures.py, src/_pytest/python.py
- Ground-truth functions: src/_pytest/fixtures.py::_get_direct_parametrize_args, src/_pytest/python.py::IdMaker._make_error_prefix, src/_pytest/python.py::Metafunc._resolve_args_directness, src/_pytest/python.py::Metafunc._resolve_parameter_set_ids, src/_pytest/python.py::Metafunc._validate_ids, src/_pytest/python.py::Metafunc._validate_if_using_arg_names, src/_pytest/python.py::Metafunc.parametrize

## pytest-dev__pytest-14637  (2025+)
- Issue: [assertion diff: trailing character skip fails when first characters differ (off-by-one in `left[-i]` when `i=0`)](https://github.com/pytest-dev/pytest/issues/14637)
- Fix PR: https://github.com/pytest-dev/pytest/pull/14639
- Ground-truth files: src/_pytest/assertion/compare_text.py
- Ground-truth functions: src/_pytest/assertion/compare_text.py::_diff_text

## matplotlib__matplotlib-31971  (2025+)
- Issue: [[Bug]: Changing GridSpec column/row ratios after axes creation does not update the figure layout](https://github.com/matplotlib/matplotlib/issues/31971)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32415
- Ground-truth files: lib/matplotlib/gridspec.py
- Ground-truth functions: lib/matplotlib/gridspec.py::GridSpecBase.set_height_ratios, lib/matplotlib/gridspec.py::GridSpecBase.set_width_ratios

## matplotlib__matplotlib-32222  (2025+)
- Issue: [[Bug]: TextBox widget raises AttributeError on ResizeEvent](https://github.com/matplotlib/matplotlib/issues/32222)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32225
- Ground-truth files: lib/matplotlib/widgets.py
- Ground-truth functions: (module-level)

## matplotlib__matplotlib-32510  (2025+)
- Issue: [[Bug]: broken_barh produces longer bars with smaller durations](https://github.com/matplotlib/matplotlib/issues/32510)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32519
- Ground-truth files: lib/matplotlib/axes/_axes.py
- Ground-truth functions: lib/matplotlib/axes/_axes.py::Axes.broken_barh

## matplotlib__matplotlib-32327  (2025+)
- Issue: [[Bug]: exception raised in SpanSelector callback puts the selector in an invalid state for later interactions](https://github.com/matplotlib/matplotlib/issues/32327)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32349
- Ground-truth files: lib/matplotlib/widgets.py
- Ground-truth functions: lib/matplotlib/widgets.py::_SelectorWidget.release

## matplotlib__matplotlib-31962  (2025+)
- Issue: [[Bug]: Type1Font allocates /Subrs array from declared count before validating the body](https://github.com/matplotlib/matplotlib/issues/31962)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32062
- Ground-truth files: lib/matplotlib/_type1font.py
- Ground-truth functions: lib/matplotlib/_type1font.py::Type1Font._parse_subrs

## matplotlib__matplotlib-31730  (2025+)
- Issue: [[Bug]: Figure.add_artist() fails to re-render an image previously added via Figure.figimage() after .remove()](https://github.com/matplotlib/matplotlib/issues/31730)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32380
- Ground-truth files: lib/matplotlib/image.py
- Ground-truth functions: lib/matplotlib/image.py::FigureImage.__init__

## matplotlib__matplotlib-32454  (2025+)
- Issue: [[Bug]: Enum value 'Qt::ApplicationAttribute.AA_UseHighDpiPixmaps' is marked as deprecated](https://github.com/matplotlib/matplotlib/issues/32454)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32455
- Ground-truth files: lib/matplotlib/backends/backend_qt.py
- Ground-truth functions: lib/matplotlib/backends/backend_qt.py::_IconEngine._devicePixelRatio, lib/matplotlib/backends/backend_qt.py::_create_qApp

## matplotlib__matplotlib-32143  (2025+)
- Issue: [[Bug]: tiny plot window opens with wxPython 4.3](https://github.com/matplotlib/matplotlib/issues/32143)
- Fix PR: https://github.com/matplotlib/matplotlib/pull/32158
- Ground-truth files: lib/matplotlib/backends/backend_wx.py
- Ground-truth functions: lib/matplotlib/backends/backend_wx.py::FigureFrameWx.__init__

## pallets__flask-5729  (2025+)
- Issue: [The `template_filter` decorator doesn't work if you don't pass an argument](https://github.com/pallets/flask/issues/5729)
- Fix PR: https://github.com/pallets/flask/pull/5736
- Ground-truth files: src/flask/sansio/app.py, src/flask/sansio/blueprints.py
- Ground-truth functions: src/flask/sansio/app.py::App.add_template_filter, src/flask/sansio/app.py::App.add_template_global, src/flask/sansio/app.py::App.add_template_test, src/flask/sansio/app.py::App.template_filter, src/flask/sansio/app.py::App.template_global, src/flask/sansio/app.py::App.template_test, src/flask/sansio/blueprints.py::Blueprint.add_app_template_filter, src/flask/sansio/blueprints.py::Blueprint.add_app_template_filter.register_template, src/flask/sansio/blueprints.py::Blueprint.add_app_template_global, src/flask/sansio/blueprints.py::Blueprint.add_app_template_global.register_template, src/flask/sansio/blueprints.py::Blueprint.add_app_template_test, src/flask/sansio/blueprints.py::Blueprint.add_app_template_test.register_template, src/flask/sansio/blueprints.py::Blueprint.app_template_filter, src/flask/sansio/blueprints.py::Blueprint.app_template_global, src/flask/sansio/blueprints.py::Blueprint.app_template_test

## pallets__flask-6093  (2025+)
- Issue: [IPv6 addresses parsed incorrectly because of `.partition(":")`?](https://github.com/pallets/flask/issues/6093)
- Fix PR: https://github.com/pallets/flask/pull/6096
- Ground-truth files: src/flask/app.py, src/flask/testing.py
- Ground-truth functions: src/flask/app.py::Flask.run, src/flask/testing.py::FlaskClient.session_transaction

## pallets__flask-5786  (2025+)
- Issue: [Session is not updated on redirect target endpoint in tests](https://github.com/pallets/flask/issues/5786)
- Fix PR: https://github.com/pallets/flask/pull/5797
- Ground-truth files: src/flask/testing.py
- Ground-truth functions: src/flask/testing.py::FlaskClient.open

## pallets__flask-5774  (2025+)
- Issue: [`stream_with_context` does not work with async routes](https://github.com/pallets/flask/issues/5774)
- Fix PR: https://github.com/pallets/flask/pull/5799
- Ground-truth files: src/flask/helpers.py
- Ground-truth functions: src/flask/helpers.py::stream_with_context, src/flask/helpers.py::stream_with_context.generator

## pandas-dev__pandas-71158  (2025+)
- Issue: [BUG: read_csv silently misparses Unicode thousands and decimal markers](https://github.com/pandas-dev/pandas/issues/71158)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71179
- Ground-truth files: pandas/io/parsers/readers.py
- Ground-truth functions: pandas/io/parsers/readers.py::TextFileReader._clean_options, pandas/io/parsers/readers.py::_can_parallelize_csv

## pandas-dev__pandas-71189  (2025+)
- Issue: [`pd.api.interchange.from_dataframe(pyarrow_table, allow_copy=False)` now raises RuntimeError](https://github.com/pandas-dev/pandas/issues/71189)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71222
- Ground-truth files: pandas/core/interchange/from_dataframe.py
- Ground-truth functions: pandas/core/interchange/from_dataframe.py::from_dataframe

## pandas-dev__pandas-62051  (2025+)
- Issue: [BUG: ArrowEA.astype to categorical returning all-NaT](https://github.com/pandas-dev/pandas/issues/62051)
- Fix PR: https://github.com/pandas-dev/pandas/pull/70961
- Ground-truth files: pandas/core/dtypes/common.py
- Ground-truth functions: pandas/core/dtypes/common.py::is_all_strings

## pandas-dev__pandas-71159  (2025+)
- Issue: [BUG: `bfill`/`ffill` with `axis=1` ignore `inplace=True` and leave the original DataFrame unchanged](https://github.com/pandas-dev/pandas/issues/71159)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71232
- Ground-truth files: pandas/core/generic.py
- Ground-truth functions: pandas/core/generic.py::NDFrame._pad_or_backfill

## pandas-dev__pandas-71275  (2025+)
- Issue: [BUG: read_xml iterparse with repeated names loses values on large files](https://github.com/pandas-dev/pandas/issues/71275)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71493
- Ground-truth files: pandas/io/xml.py
- Ground-truth functions: pandas/io/xml.py::_XMLFrameParser._iterparse_nodes

## pandas-dev__pandas-71288  (2025+)
- Issue: [BUG: interval_range silently produces empty intervals and incorrect interval counts for large int64 values](https://github.com/pandas-dev/pandas/issues/71288)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71457
- Ground-truth files: pandas/core/indexes/interval.py
- Ground-truth functions: pandas/core/indexes/interval.py::interval_range

## pandas-dev__pandas-71276  (2025+)
- Issue: [BUG: HDFStore.remove with an unsorted coordinate list deletes the wrong rows](https://github.com/pandas-dev/pandas/issues/71276)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71488
- Ground-truth files: pandas/io/pytables.py
- Ground-truth functions: pandas/io/pytables.py::AppendableTable.delete

## pandas-dev__pandas-62682  (2025+)
- Issue: [BUG: self,_box_pa throws unique error when passed categorical or interval dtype](https://github.com/pandas-dev/pandas/issues/62682)
- Fix PR: https://github.com/pandas-dev/pandas/pull/71135
- Ground-truth files: pandas/core/arrays/arrow/array.py
- Ground-truth functions: pandas/core/arrays/arrow/array.py::ArrowExtensionArray._arith_method, pandas/core/arrays/arrow/array.py::ArrowExtensionArray._evaluate_op_method

## python-poetry__poetry-10814  (2025+)
- Issue: [Calculating SHA256 of large wheels from HTTP sources causes "memoryview is too large"](https://github.com/python-poetry/poetry/issues/10814)
- Fix PR: https://github.com/python-poetry/poetry/pull/10816
- Ground-truth files: src/poetry/utils/authenticator.py
- Ground-truth functions: src/poetry/utils/authenticator.py::Authenticator.__init__

## python-poetry__poetry-10590  (2025+)
- Issue: [Dangling include-group references after removing empty dependency groups causes poetry command failures](https://github.com/python-poetry/poetry/issues/10590)
- Fix PR: https://github.com/python-poetry/poetry/pull/10653
- Ground-truth files: src/poetry/console/commands/remove.py
- Ground-truth functions: src/poetry/console/commands/remove.py::RemoveCommand._remove_packages, src/poetry/console/commands/remove.py::RemoveCommand.handle

## python-poetry__poetry-10179  (2025+)
- Issue: [Error message from poetry self add referencing pyproject.toml](https://github.com/python-poetry/poetry/issues/10179)
- Fix PR: https://github.com/python-poetry/poetry/pull/10908
- Ground-truth files: src/poetry/console/commands/add.py
- Ground-truth functions: src/poetry/console/commands/add.py::AddCommand.notify_about_existing_packages

## python-poetry__poetry-10698  (2025+)
- Issue: [Poetry 2.3 breaks caching with private repositories](https://github.com/python-poetry/poetry/issues/10698)
- Fix PR: https://github.com/python-poetry/poetry/pull/10699
- Ground-truth files: src/poetry/puzzle/provider.py
- Ground-truth functions: src/poetry/puzzle/provider.py::Provider.complete_package

## python-poetry__poetry-10702  (2025+)
- Issue: [Non-deterministic markers order](https://github.com/python-poetry/poetry/issues/10702)
- Fix PR: https://github.com/python-poetry/poetry/pull/10720
- Ground-truth files: src/poetry/packages/locker.py
- Ground-truth functions: src/poetry/packages/locker.py::Locker._dump_package

## python-poetry__poetry-10423  (2025+)
- Issue: [Discovered shell 'bash' doesn't have an activator in virtual environment](https://github.com/python-poetry/poetry/issues/10423)
- Fix PR: https://github.com/python-poetry/poetry/pull/10916
- Ground-truth files: src/poetry/console/commands/env/activate.py
- Ground-truth functions: src/poetry/console/commands/env/activate.py::EnvActivateCommand.handle

## python-poetry__poetry-10658  (2025+)
- Issue: [AssertionError in get_parents when updating package from private repo](https://github.com/python-poetry/poetry/issues/10658)
- Fix PR: https://github.com/python-poetry/poetry/pull/10719
- Ground-truth files: src/poetry/vcs/git/backend.py
- Ground-truth functions: src/poetry/vcs/git/backend.py::GitRefSpec._set_head, src/poetry/vcs/git/backend.py::GitRefSpec.resolve

## python-poetry__poetry-10602  (2025+)
- Issue: [Poetry crashes when using poetry publish --skip-existing with Nexus OSS](https://github.com/python-poetry/poetry/issues/10602)
- Fix PR: https://github.com/python-poetry/poetry/pull/10603
- Ground-truth files: src/poetry/publishing/uploader.py
- Ground-truth functions: src/poetry/publishing/uploader.py::Uploader._is_file_exists_error

## scikit-learn__scikit-learn-34307  (2025+)
- Issue: [Using `move_to` on a numpy array with negative stride crashes the Python process](https://github.com/scikit-learn/scikit-learn/issues/34307)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/34380
- Ground-truth files: sklearn/utils/_array_api.py
- Ground-truth functions: sklearn/utils/_array_api.py::move_to

## scikit-learn__scikit-learn-34312  (2025+)
- Issue: [`CalibratedClassifierCV(method="sigmoid")` should always take the raw logits as inputs instead of the predicted probabilities](https://github.com/scikit-learn/scikit-learn/issues/34312)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/34313
- Ground-truth files: sklearn/_loss/link.py, sklearn/calibration.py
- Ground-truth functions: sklearn/_loss/link.py::MultinomialLogit.symmetrize_raw_prediction, sklearn/calibration.py::CalibratedClassifierCV.fit, sklearn/calibration.py::_CalibratedClassifier.predict_proba, sklearn/calibration.py::_fit_calibrator, sklearn/calibration.py::_fit_classifier_calibrator_pair

## scikit-learn__scikit-learn-35038  (2025+)
- Issue: [`from sklearn.model_selection import *` raises ImportError since 1.8.0](https://github.com/scikit-learn/scikit-learn/issues/35038)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/35042
- Ground-truth files: sklearn/model_selection/__init__.py
- Ground-truth functions: (module-level)

## scikit-learn__scikit-learn-33822  (2025+)
- Issue: [`.score()` with array API does not follow same 'everything follows X' logic as `.fit()`](https://github.com/scikit-learn/scikit-learn/issues/33822)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/34779
- Ground-truth files: sklearn/utils/_array_api.py
- Ground-truth functions: sklearn/utils/_array_api.py::move_to

## scikit-learn__scikit-learn-35139  (2025+)
- Issue: [`TargetEncoder.fit_transform` raises `KeyError: 'groups'` when metadata routing is enabled and no `groups` are passed](https://github.com/scikit-learn/scikit-learn/issues/35139)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/35185
- Ground-truth files: sklearn/preprocessing/_target_encoder.py
- Ground-truth functions: sklearn/preprocessing/_target_encoder.py::TargetEncoder.fit_transform

## scikit-learn__scikit-learn-31030  (2025+)
- Issue: [DBSCAN always triggers and EfficiencyWarning](https://github.com/scikit-learn/scikit-learn/issues/31030)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/34399
- Ground-truth files: sklearn/cluster/_dbscan.py
- Ground-truth functions: sklearn/cluster/_dbscan.py::DBSCAN.fit

## scikit-learn__scikit-learn-34816  (2025+)
- Issue: [`ScoringMonitor` is mutated by its listener thread while joblib pickles the estimator](https://github.com/scikit-learn/scikit-learn/issues/34816)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/34821
- Ground-truth files: sklearn/callback/_scoring_monitor.py
- Ground-truth functions: (module-level)

## scikit-learn__scikit-learn-34483  (2025+)
- Issue: [PCA does not follow same namespace checking logic as others](https://github.com/scikit-learn/scikit-learn/issues/34483)
- Fix PR: https://github.com/scikit-learn/scikit-learn/pull/34493
- Ground-truth files: sklearn/decomposition/_base.py, sklearn/utils/_test_common/instance_generator.py
- Ground-truth functions: sklearn/decomposition/_base.py::_BasePCA.inverse_transform, sklearn/decomposition/_base.py::_BasePCA.transform

## sympy__sympy-30652  (2025+)
- Issue: [Convergence condition of `Sum(k * binomial(n, k) * p**k * (1-p)**(n-k), (k, 0, n))` is unnecessary and complicated](https://github.com/sympy/sympy/issues/30652)
- Fix PR: https://github.com/sympy/sympy/pull/30716
- Ground-truth files: sympy/functions/special/hyper.py
- Ground-truth functions: sympy/functions/special/hyper.py::hyper.radius_of_convergence

## sympy__sympy-30071  (2025+)
- Issue: [integrate `exp(x)*sin(x**2 + x)*cos(x)` hangs indefinitely](https://github.com/sympy/sympy/issues/30071)
- Fix PR: https://github.com/sympy/sympy/pull/30079
- Ground-truth files: sympy/integrals/manualintegrate.py
- Ground-truth functions: sympy/integrals/manualintegrate.py::parts_rule.make_second_step, sympy/integrals/manualintegrate.py::trig_rule

## sympy__sympy-30617  (2025+)
- Issue: [ask(Q.eq(x, y), Q.negative_infinite(x) & Q.extended_nonpositive(y)) returns True instead of None](https://github.com/sympy/sympy/issues/30617)
- Fix PR: https://github.com/sympy/sympy/pull/30642
- Ground-truth files: sympy/core/relational.py
- Ground-truth functions: sympy/core/relational.py::is_eq

## sympy__sympy-30778  (2025+)
- Issue: [Plane.distance() raises ValueError for parallel Segment3D and Ray3D](https://github.com/sympy/sympy/issues/30778)
- Fix PR: https://github.com/sympy/sympy/pull/30779
- Ground-truth files: sympy/geometry/plane.py
- Ground-truth functions: sympy/geometry/plane.py::Plane.distance

## sympy__sympy-29758  (2025+)
- Issue: [Exponentiating a matrix times scalar should distribute the exponent to the scalar.](https://github.com/sympy/sympy/issues/29758)
- Fix PR: https://github.com/sympy/sympy/pull/29774
- Ground-truth files: sympy/matrices/expressions/matmul.py
- Ground-truth functions: sympy/matrices/expressions/matmul.py::MatMul.expand

## sympy__sympy-30644  (2025+)
- Issue: [infinitesimals(): heuristics raise TypeError/KeyError/UnboundLocalError, and hint='default' and hint='all' abort instead of trying the next heuristic](https://github.com/sympy/sympy/issues/30644)
- Fix PR: https://github.com/sympy/sympy/pull/30646
- Ground-truth files: sympy/solvers/ode/lie_group.py
- Ground-truth functions: sympy/solvers/ode/lie_group.py::lie_heuristic_abaco2_similar, sympy/solvers/ode/lie_group.py::lie_heuristic_abaco2_unique_general, sympy/solvers/ode/lie_group.py::lie_heuristic_bivariate

## sympy__sympy-30349  (2025+)
- Issue: [airyaiprime(z).rewrite(besseli) uses the wrong Bessel order for generic z (-1/3 instead of -2/3)](https://github.com/sympy/sympy/issues/30349)
- Fix PR: https://github.com/sympy/sympy/pull/30350
- Ground-truth files: sympy/functions/special/bessel.py
- Ground-truth functions: sympy/functions/special/bessel.py::airyaiprime._eval_rewrite_as_besseli

## sympy__sympy-30665  (2025+)
- Issue: [wrong result: `Pow(Pow(0, -1, evaluate=False) , -1, evaluate=False).is_algebraic` returns `False`; Expected = `True`](https://github.com/sympy/sympy/issues/30665)
- Fix PR: https://github.com/sympy/sympy/pull/30667
- Ground-truth files: sympy/core/power.py
- Ground-truth functions: sympy/core/power.py::Pow._eval_is_algebraic

## Textualize__rich-2171  (2022-23)
- Issue: [[BUG] SVG gets surrounded in a black box](https://github.com/Textualize/rich/issues/2171)
- Fix PR: https://github.com/Textualize/rich/pull/2201
- Ground-truth files: rich/_export_format.py
- Ground-truth functions: (module-level)

## Textualize__rich-2400  (2022-23)
- Issue: [[BUG] `AttributeError` using `Console.capture` when run with `pythonw`](https://github.com/Textualize/rich/issues/2400)
- Fix PR: https://github.com/Textualize/rich/pull/2513
- Ground-truth files: rich/color.py, rich/console.py, rich/logging.py
- Ground-truth functions: rich/color.py::Color.__rich__, rich/console.py::Console.__init__, rich/console.py::Console.file, rich/logging.py::RichHandler.emit

## Textualize__rich-2333  (2022-23)
- Issue: [[BUG] Console.show_cursor() (and displaying Rich progress bars) clobbers cursor style on Windows](https://github.com/Textualize/rich/issues/2333)
- Fix PR: https://github.com/Textualize/rich/pull/2339
- Ground-truth files: rich/_win32_console.py
- Ground-truth functions: rich/_win32_console.py::LegacyWindowsTerm.hide_cursor, rich/_win32_console.py::LegacyWindowsTerm.show_cursor

## Textualize__rich-2269  (2022-23)
- Issue: [[BUG] Plain code block unreadable with light profile](https://github.com/Textualize/rich/issues/2269)
- Fix PR: https://github.com/Textualize/rich/pull/2533
- Ground-truth files: rich/markdown.py
- Ground-truth functions: rich/markdown.py::CodeBlock.create

## Textualize__rich-2215  (2022-23)
- Issue: [Missing `f` prefix on f-strings](https://github.com/Textualize/rich/issues/2215)
- Fix PR: https://github.com/Textualize/rich/pull/2216
- Ground-truth files: rich/pretty.py
- Ground-truth functions: rich/pretty.py::_get_braces_for_array

## Textualize__rich-3115  (2022-23)
- Issue: [[BUG] Rich markdown printed to console only shows a single link in a column/ table cell](https://github.com/Textualize/rich/issues/3115)
- Fix PR: https://github.com/Textualize/rich/pull/3130
- Ground-truth files: rich/markdown.py
- Ground-truth functions: rich/markdown.py::TableDataElement.__init__, rich/markdown.py::TableDataElement.create, rich/markdown.py::TableDataElement.on_text

## Textualize__rich-2821  (2022-23)
- Issue: [[BUG] rich crashes ipython when printing a traceback after due to `StopIteration` error](https://github.com/Textualize/rich/issues/2821)
- Fix PR: https://github.com/Textualize/rich/pull/2850
- Ground-truth files: rich/syntax.py, rich/text.py, rich/traceback.py
- Ground-truth functions: rich/syntax.py::Syntax._get_syntax, rich/syntax.py::Syntax.highlight.tokens_to_spans, rich/text.py::Span.__repr__, rich/traceback.py::Traceback._render_stack, rich/traceback.py::Traceback.from_exception

## Textualize__rich-3057  (2022-23)
- Issue: [[BUG] Tilde not included in link regex](https://github.com/Textualize/rich/issues/3057)
- Fix PR: https://github.com/Textualize/rich/pull/3067
- Ground-truth files: rich/highlighter.py
- Ground-truth functions: (module-level)

## psf__black-4018  (2022-23)
- Issue: [Internal error on a specific file](https://github.com/psf/black/issues/4018)
- Fix PR: https://github.com/psf/black/pull/4019
- Ground-truth files: src/black/nodes.py
- Ground-truth functions: src/black/nodes.py::is_docstring

## psf__black-3638  (2022-23)
- Issue: [Black adds unexpected trailing comma in return type wrapped in parenthesis](https://github.com/psf/black/issues/3638)
- Fix PR: https://github.com/psf/black/pull/3735
- Ground-truth files: src/black/linegen.py
- Ground-truth functions: src/black/linegen.py::bracket_split_build_line

## psf__black-4027  (2022-23)
- Issue: [Conflict in blank lines after module docstring and before function](https://github.com/psf/black/issues/4027)
- Fix PR: https://github.com/psf/black/pull/4028
- Ground-truth files: src/black/lines.py
- Ground-truth functions: src/black/lines.py::EmptyLineTracker.maybe_empty_lines

## psf__black-3496  (2022-23)
- Issue: [Internal error on type hinted comment with trailing space](https://github.com/psf/black/issues/3496)
- Fix PR: https://github.com/psf/black/pull/3773
- Ground-truth files: src/black/parsing.py
- Ground-truth functions: src/black/parsing.py::stringify_ast

## psf__black-3018  (2022-23)
- Issue: [Black collapses lists in return type annotations onto one line, regardless of the "magic" trailing comma.](https://github.com/psf/black/issues/3018)
- Fix PR: https://github.com/psf/black/pull/3916
- Ground-truth files: src/black/linegen.py, src/black/mode.py
- Ground-truth functions: src/black/linegen.py::transform_line

## psf__black-4116  (2022-23)
- Issue: [Changes to files happing quickly after running `black` are not detected](https://github.com/psf/black/issues/4116)
- Fix PR: https://github.com/psf/black/pull/4128
- Ground-truth files: src/black/cache.py
- Ground-truth functions: src/black/cache.py::Cache.is_changed

## psf__black-3826  (2022-23)
- Issue: [Force Exclude does not work with symlinks](https://github.com/psf/black/issues/3826)
- Fix PR: https://github.com/psf/black/pull/4015
- Ground-truth files: src/black/__init__.py
- Ground-truth functions: src/black/__init__.py::get_sources

## psf__black-3676  (2022-23)
- Issue: [bug formatting await (a**b)](https://github.com/psf/black/issues/3676)
- Fix PR: https://github.com/psf/black/pull/3994
- Ground-truth files: src/black/linegen.py
- Ground-truth functions: src/black/linegen.py::remove_await_parens

## pydantic__pydantic-7781  (2022-23)
- Issue: [Alias Generator not working with Validation Alias ](https://github.com/pydantic/pydantic/issues/7781)
- Fix PR: https://github.com/pydantic/pydantic/pull/7802
- Ground-truth files: pydantic/_internal/_generate_schema.py
- Ground-truth functions: pydantic/_internal/_generate_schema.py::GenerateSchema._common_field_schema

## pydantic__pydantic-7784  (2022-23)
- Issue: [Attributes can be deleted from frozen models](https://github.com/pydantic/pydantic/issues/7784)
- Fix PR: https://github.com/pydantic/pydantic/pull/7800
- Ground-truth files: pydantic/main.py
- Ground-truth functions: pydantic/main.py::BaseModel.__delattr__, pydantic/main.py::BaseModel.__setattr__

## pydantic__pydantic-8175  (2022-23)
- Issue: [`JsonValue` union validation chooses wrong member type](https://github.com/pydantic/pydantic/issues/8175)
- Fix PR: https://github.com/pydantic/pydantic/pull/8190
- Ground-truth files: pydantic/types.py
- Ground-truth functions: (module-level)

## pydantic__pydantic-7091  (2022-23)
- Issue: [Inheritance of Models with private attributes causes unexpected behavior via model_post_init](https://github.com/pydantic/pydantic/issues/7091)
- Fix PR: https://github.com/pydantic/pydantic/pull/7775
- Ground-truth files: pydantic/_internal/_model_construction.py
- Ground-truth functions: pydantic/_internal/_model_construction.py::init_private_attributes

## pydantic__pydantic-7770  (2022-23)
- Issue: [`kw_only=True` does not work in inheritance for `pydantic.Field`](https://github.com/pydantic/pydantic/issues/7770)
- Fix PR: https://github.com/pydantic/pydantic/pull/7827
- Ground-truth files: pydantic/dataclasses.py
- Ground-truth functions: pydantic/dataclasses.py::dataclass, pydantic/dataclasses.py::dataclass.create_dataclass

## pydantic__pydantic-7895  (2022-23)
- Issue: [Inconsistent `model_dump` behavior with dataclasses and `field(init=False)`](https://github.com/pydantic/pydantic/issues/7895)
- Fix PR: https://github.com/pydantic/pydantic/pull/7898
- Ground-truth files: pydantic/_internal/_fields.py
- Ground-truth functions: pydantic/_internal/_fields.py::collect_dataclass_fields

## pydantic__pydantic-8153  (2022-23)
- Issue: [unittest.mock deprecation warnings](https://github.com/pydantic/pydantic/issues/8153)
- Fix PR: https://github.com/pydantic/pydantic/pull/8262
- Ground-truth files: pydantic/_internal/_model_construction.py
- Ground-truth functions: (module-level)

## pydantic__pydantic-8245  (2022-23)
- Issue: [Methods dynamically decorated with `validate_call` raises `TypeError` when accessed ](https://github.com/pydantic/pydantic/issues/8245)
- Fix PR: https://github.com/pydantic/pydantic/pull/8249
- Ground-truth files: pydantic/_internal/_validate_call.py
- Ground-truth functions: pydantic/_internal/_validate_call.py::ValidateCallWrapper.__get__

## pytest-dev__pytest-11282  (2022-23)
- Issue: [config.getini returns an empty list for an option of type string absent in INI file](https://github.com/pytest-dev/pytest/issues/11282)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11594
- Ground-truth files: src/_pytest/config/__init__.py, src/_pytest/config/argparsing.py
- Ground-truth functions: src/_pytest/config/__init__.py::Config._getini, src/_pytest/config/__init__.py::Config.getini, src/_pytest/config/argparsing.py::Parser.addini

## pytest-dev__pytest-11417  (2022-23)
- Issue: [ValueError: PurePosixPath('.') has an empty name](https://github.com/pytest-dev/pytest/issues/11417)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11420
- Ground-truth files: src/_pytest/pathlib.py
- Ground-truth functions: src/_pytest/pathlib.py::module_name_from_path

## pytest-dev__pytest-11306  (2022-23)
- Issue: [Module code is executed twice when collecting doctests](https://github.com/pytest-dev/pytest/issues/11306)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11390
- Ground-truth files: src/_pytest/pathlib.py
- Ground-truth functions: src/_pytest/pathlib.py::module_name_from_path

## pytest-dev__pytest-11572  (2022-23)
- Issue: [ValueError: I/O operation on closed file](https://github.com/pytest-dev/pytest/issues/11572)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11584
- Ground-truth files: src/_pytest/faulthandler.py
- Ground-truth functions: src/_pytest/faulthandler.py::pytest_configure, src/_pytest/faulthandler.py::pytest_unconfigure

## pytest-dev__pytest-11239  (2022-23)
- Issue: [Assignment expression changes value of variable in unrelated test case](https://github.com/pytest-dev/pytest/issues/11239)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11419
- Ground-truth files: src/_pytest/assertion/rewrite.py
- Ground-truth functions: src/_pytest/assertion/rewrite.py::AssertionRewriter.__init__, src/_pytest/assertion/rewrite.py::AssertionRewriter.run, src/_pytest/assertion/rewrite.py::AssertionRewriter.visit_BoolOp, src/_pytest/assertion/rewrite.py::AssertionRewriter.visit_Call, src/_pytest/assertion/rewrite.py::AssertionRewriter.visit_Compare

## pytest-dev__pytest-11710  (2022-23)
- Issue: [Tracebacks from collection errors are not pruned](https://github.com/pytest-dev/pytest/issues/11710)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11711
- Ground-truth files: src/_pytest/nodes.py
- Ground-truth functions: src/_pytest/nodes.py::Collector._traceback_filter

## pytest-dev__pytest-11237  (2022-23)
- Issue: [@cached_property is not checked for doctests](https://github.com/pytest-dev/pytest/issues/11237)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11317
- Ground-truth files: src/_pytest/doctest.py
- Ground-truth functions: src/_pytest/doctest.py::DoctestModule.collect

## pytest-dev__pytest-11394  (2022-23)
- Issue: [Pytest Fails to Run When Passing Long Command Line Arguments](https://github.com/pytest-dev/pytest/issues/11394)
- Fix PR: https://github.com/pytest-dev/pytest/pull/11404
- Ground-truth files: src/_pytest/main.py, src/_pytest/pathlib.py
- Ground-truth functions: src/_pytest/main.py::resolve_collection_argument, src/_pytest/pathlib.py::bestrelpath
