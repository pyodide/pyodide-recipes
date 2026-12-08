from pytest_pyodide import run_in_pyodide


@run_in_pyodide(packages=["pizzlies"])
def test_pizzlies_standalone(selenium):
    import pizzlies as pz

    df = pz.from_dict({"a": [1, 2, 3], "b": [4.0, None, 6.0]})
    result = df.with_columns(c=pz.col("a") * 2).select(
        pz.col("c").sum(), pz.col("b").mean()
    )
    assert result.to_native() == {"c": [12], "b": [5.0]}
    repr(df)


@run_in_pyodide(packages=["pizzlies"])
def test_pizzlies_narwhals_plugin(selenium):
    import narwhals as nw

    df = nw.from_native({"a": [1, 2, 3]}, eager_only=True)
    assert df.select(nw.col("a").sum()).to_native() == {"a": [6]}
